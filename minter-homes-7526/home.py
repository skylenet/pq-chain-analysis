"""The other end of every open route of each minter: does it mint and burn, or lock originals that a message from
Ethereum releases? EVM peers: code, token(), approvalRequired(), what it holds of its token, its native balance, and
its peer for Ethereum (eid 30101). Solana peers: the OFT store's type (0 mints, 1 locks) and its escrow's balance.
Reads are at each chain's latest block. Node URLs come from rpcs.json ({"<eid>": "<url>"}), which is not published.

Run: uv run -q --with eth-abi --with eth-utils --with pycryptodome --with base58 python -I home.py routes.json rpcs.json
"""
import json, sys, time, urllib.request
import base58
from eth_abi import encode
from eth_utils import keccak

R = json.load(open(sys.argv[1]))
U = json.load(open(sys.argv[2]))
NAME = {30102: 'BNB Chain', 30106: 'Avalanche', 30109: 'Polygon', 30110: 'Arbitrum', 30111: 'Optimism', 30112: 'Fantom',
        30116: 'Harmony', 30125: 'Celo', 30145: 'Gnosis', 30168: 'Solana', 30181: 'Mantle', 30183: 'Linea', 30184: 'Base',
        30283: 'Cyber', 30332: 'Sonic', 30367: 'HyperEVM', 30390: 'Monad'}


def rpc(u, m, p):
    for i in range(3):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(
                u, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode(),
                {'content-type': 'application/json', 'user-agent': 'Mozilla/5.0'}), timeout=30))
            return r
        except Exception as e:
            er = str(e); time.sleep(2)
    return {'error': er}


def sel(s, *v):
    t = s[s.index('(') + 1:-1]
    return '0x' + (keccak(text=s)[:4] + encode(t.split(',') if t else [], list(v))).hex()


def res(r):
    return r.get('result') if isinstance(r, dict) else None


for c in R:
    if c['id'].startswith('#'):
        continue
    print('==', c['id'], c['a'], flush=True)
    for e, peer in sorted(c['peers'].items(), key=lambda x: int(x[0])):
        e = int(e)
        if not any(x['eid'] == e and not x.get('dead') and not x.get('odd') for x in c['routes']):
            print('  ', e, NAME.get(e, e), 'route blocked, not read'); continue
        u = U.get(str(e))
        if not u:
            print('  ', e, NAME.get(e, e), 'no node'); continue
        if e == 30168:
            pk = base58.b58encode(bytes.fromhex(peer[2:])).decode()
            a = res(rpc(u, 'getAccountInfo', [pk, {'encoding': 'base64'}]))
            if not a or not a.get('value'):
                print('  ', e, 'Solana', pk, 'no account'); continue
            import base64
            d = base64.b64decode(a['value']['data'][0])
            typ = d[8]; mint = base58.b58encode(d[17:49]).decode(); esc = base58.b58encode(d[49:81]).decode()
            tvl = int.from_bytes(d[114:122], 'little')
            b = res(rpc(u, 'getTokenAccountBalance', [esc]))
            print('  ', e, 'Solana store', pk, 'owner program', a['value']['owner'], 'type', typ, '(0 mints, 1 locks)',
                  'mint', mint, 'escrow', esc, 'escrow balance', b and b['value']['uiAmountString'], 'tvl_ld', tvl, flush=True)
            continue
        a = '0x' + peer[-40:]
        call = lambda d, to=a: res(rpc(u, 'eth_call', [{'to': to, 'data': d}, 'latest']))
        code = res(rpc(u, 'eth_getCode', [a, 'latest']))
        t = call(sel('token()')); tok = '0x' + t[-40:] if t and len(t) == 66 else None
        ap = call(sel('approvalRequired()'))
        held = sup = dec = None
        if tok and tok != a:
            held = call(sel('balanceOf(address)', a), tok); sup = call(sel('totalSupply()'), tok); dec = call(sel('decimals()'), tok)
        D = int(dec, 16) if dec and len(dec) > 2 else 18
        f = lambda x: int(x, 16) / 10 ** D if x and len(x) > 2 else x
        nat = res(rpc(u, 'eth_getBalance', [a, 'latest']))
        back = call(sel('peers(uint32)', 30101))
        print('  ', e, NAME.get(e, e), a, 'code', (len(code) // 2 - 1) if code else code,
              'token', 'self' if tok == a else tok, 'approvalRequired', int(ap, 16) if ap and len(ap) == 66 else ap,
              'holds', f(held), 'of supply', f(sup), 'native', int(nat, 16) / 1e18 if nat else nat,
              'peer back to Ethereum', back and back[-40:] == c['a'][2:], flush=True)
