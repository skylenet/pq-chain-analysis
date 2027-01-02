"""On Ethereum at the card's block: with the token's whole supply written into a stranger's balance (a state
override), is its send to the chain that locks the originals quoted and accepted? eth_call only, nothing is sent.

Run: ETH_RPC_URL=<node> uv run -q --with eth-abi --with eth-utils --with pycryptodome python -I sendout.py
"""
import json, os, urllib.request
from eth_abi import encode
from eth_utils import keccak

U = os.environ['ETH_RPC_URL']; B = hex(26740000)
X = '0x9999999999999999999999999999999999999999'
TO = bytes.fromhex('00' * 12 + '9999999999999999999999999999999999999999')
HOME = [('agatech-5824d908', '0x5824d908411fb531ffb47e05950eb194f41e7da1', 30102),
        ('chillhouse-cc72a244', '0xcc72a24452cdae7889c90f654db47f66b646931d', 30168),
        ('hodloft-ca72d38a', '0xca72d38a497883f29c0fa1e3b2704e0a27d5c38a', 30168),
        ('myoft-425beab2', '0x425beab215ad7620d053e47e59802dd6bc6d65cf', 30168),
        ('puffoft-31b6100f', '0x31b6100f5f4466e6daeb1edb2f2ce6e548cf8938', 30181)]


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


for w, a, e in HOME:
    sup = int(call(a, cd('totalSupply()'), {})[0], 16); d = int(call(a, cd('decimals()'), {})[0], 16)
    slot = None
    for base in range(12):
        k = '0x' + keccak(encode(['address', 'uint256'], [X, base])).hex()
        r, _ = call(a, cd('balanceOf(address)', X), {a: {'stateDiff': {k: '0x' + f'{sup:064x}'}}})
        if r and int(r, 16) == sup:
            slot = k; break
    ov = {a: {'stateDiff': {slot: '0x' + f'{sup:064x}'}}, X: {'balance': hex(10 ** 21)}}
    sh = 10 ** (d - 6) if d > 6 else 1; am = sup // sh * sh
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
