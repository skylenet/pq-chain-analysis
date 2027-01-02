"""On Ethereum at the card's block: with the token's whole supply written into a stranger's balance (a state
override), is its send to the chain that locks the originals quoted and accepted? eth_call only, nothing is sent.

Run: ETH_RPC_URL=<node> uv run -q --with eth-abi --with eth-utils --with pycryptodome python -I sendout.py
"""
import json, os, sys, urllib.request
from eth_abi import encode
from eth_utils import keccak

U = os.environ['ETH_RPC_URL']; B = hex(26740000)
X = '0x9999999999999999999999999999999999999999'
TO = bytes.fromhex('00' * 12 + '9999999999999999999999999999999999999999')
HOME = [('listaoftv2-11632069', '0x11632069f202b06d5ff56aeb4aabd0662dd1933b', 30102),
        ('glvtoken-oft-3c218941', '0x3c21894169d669c5f0767c1289e71ec8d6132c0f', 30110),
        ('gblueshareoft-afd518bf', '0xafd518bfe1d7e48e6dfc2eb0f967eba396a83711', 30324),
        ('mellowoft-e42215bd', '0xe42215bd71e190b3864267569c2f66077260eae4', 30388),
        ('yieldxyzshareoft-4213afaa', '0x4213afaacfb40ede65cf40cf87d22f7a9a6c8ebd', 30184),
        ('yieldxyzshareoft-774cb773', '0x774cb77327debf573dc06c312bd1faa4cf1e3496', 30184),
        ('ainti-686c5961', '0x686c5961370db7f14f57f5a430e05deae64df504', 30168),
        ('honk-6612c68a', '0x6612c68a32ce2b5f38f0729a4f0f0521dee84675', 30168)]


def split(t):
    out, d, c = [], 0, ''
    for ch in t:
        if ch == ',' and d == 0:
            out.append(c); c = ''; continue
        d += (ch == '(') - (ch == ')'); c += ch
    if c: out.append(c)
    return out


def cd(s, *v):
    return '0x' + (keccak(text=s)[:4] + encode(split(s[s.index('(') + 1:-1]), list(v))).hex()


def call(to, data, ov, fr=X, val=0):
    r = json.load(urllib.request.urlopen(urllib.request.Request(U, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': 'eth_call', 'params': [
        {'to': to, 'from': fr, 'data': data, 'value': hex(val)}, B, ov]}).encode(), {'content-type': 'application/json'}), timeout=120))
    return r.get('result'), r.get('error')


for w, a, e in [h for h in HOME if len(sys.argv) < 2 or h[0] in sys.argv[1:]]:
    sup = int(call(a, cd('totalSupply()'), {})[0], 16); d = int(call(a, cd('decimals()'), {})[0], 16)
    slot = None
    for base in list(range(12)) + [0x52c63247e1f47db19d5ce0460030c497f067ca4cebf71ba98eeadabe20bace00]:  # plain layouts, then OpenZeppelin's ERC-7201 ERC20 namespace
        k = '0x' + keccak(encode(['address', 'uint256'], [X, base])).hex()
        r, _ = call(a, cd('balanceOf(address)', X), {a: {'stateDiff': {k: '0x' + f'{sup:064x}'}}})
        if r and len(r) > 2 and int(r, 16) == sup:
            slot = k; break
    if slot is None:  # another layout: take the slots balanceOf reads (eth_createAccessList) and keep the one that moves it
        al = json.load(urllib.request.urlopen(urllib.request.Request(U, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': 'eth_createAccessList', 'params': [
            {'to': a, 'data': cd('balanceOf(address)', X)}, B]}).encode(), {'content-type': 'application/json'}), timeout=120))['result']['accessList']
        for k in [k for x in al if x['address'] == a for k in x['storageKeys']]:
            r, _ = call(a, cd('balanceOf(address)', X), {a: {'stateDiff': {k: '0x' + f'{sup:064x}'}}})
            if r and len(r) > 2 and int(r, 16) == sup:
                slot = k; break
    ov = {a: {'stateDiff': {slot: '0x' + f'{sup:064x}'}}, X: {'balance': hex(10 ** 21)}}
    sh = 10 ** (d - 6) if d > 6 else 1; am = sup // sh * sh
    if os.environ.get('AMOUNT'): am = int(os.environ['AMOUNT']) * 10 ** d  # a capped route: send the largest single transfer it allows
    sp = (e, TO, am, 0, b'', b'', b'')
    q, er = call(a, cd('quoteSend((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),bool)', sp, False), ov)
    if not q:
        # no enforced options on this route: a sender adds its own (type 3, executor lzReceive with 200,000 gas)
        print(w, e, 'quote without options refused', er)
        sp = (e, TO, am, 0, bytes.fromhex('0003' + '01' + '0011' + '01' + f'{200000:032x}'), b'', b'')
        q, er = call(a, cd('quoteSend((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),bool)', sp, False), ov)
    if not q:
        print(w, e, 'quote refused', er); continue
    fee = int(q[2:66], 16)
    r, er = call(a, cd('send((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),(uint256,uint256),address)', sp, (fee, 0), X), ov, val=fee)
    print(w, e, 'balance slot', slot, 'amount', am / 10 ** d, 'fee ETH', fee / 1e18, 'SENT' if r else ('refused', er), flush=True)
