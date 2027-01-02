# For each EVM peer in routes.json (read at the block on Ethereum): token(), that token's balance of the peer and its
# code size, on the peer's chain through the public RPCs of LayerZero's metadata, state now. A peer whose token() is
# itself with no balance burns and mints; another token with a balance is a lockbox. Usage: peerscan2.py > peers.md
import json, os, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
meta = json.load(open(os.path.join(HERE, 'lzmeta.json')))
ch = {}
for k, v in meta.items():
    for d in v.get('deployments', []) or []:
        if str(d.get('version')) == '2' and d.get('eid'):
            ch[int(d['eid'])] = (k, v.get('chainDetails', {}).get('chainType'),
                                 [r['url'] for r in v.get('rpcs', []) if r.get('url', '').startswith('https')])


def rpc(url, calls):
    body = json.dumps([{'jsonrpc': '2.0', 'id': i, 'method': m, 'params': p} for i, (m, p) in enumerate(calls)]).encode()
    out = json.load(urllib.request.urlopen(urllib.request.Request(url, body, {'content-type': 'application/json', 'user-agent': 'curl/8'}), timeout=20))
    out = out if isinstance(out, list) else [out]
    return [r.get('result') for r in sorted(out, key=lambda r: r.get('id', 0))]


call = lambda to, d: ('eth_call', [{'to': to, 'data': d}, 'latest'])
R = json.load(open(os.path.join(HERE, 'routes.json')))
print('| App on Ethereum | Peer chain (eid) | Peer | token() | Token balance of the peer | Reading |')
print('|---|---|---|---|---|---|')
for app, v in R.items():
    for rt in v['routes']:
        e, peer = rt[1], rt[3]
        name, typ, rpcs = ch.get(e, ('?', None, []))
        if typ != 'evm' or len(peer) != 42:
            print(f'| `{app}` | {name} ({e}) | `{peer}` | | | not read: not an EVM chain |'); continue
        got = None
        for url in rpcs[:6]:
            try:
                t, code = rpc(url, [call(peer, '0xfc0c546a'), ('eth_getCode', [peer, 'latest'])])
                if not t or len(t) < 66:
                    got = (url, None, None, code); break
                tok = '0x' + t[-40:]
                bal, = rpc(url, [call(tok, '0x70a08231' + peer[2:].rjust(64, '0'))])
                got = (url, tok, int(bal, 16) if bal and bal != '0x' else None, code); break
            except Exception:
                time.sleep(0.5)
        if not got:
            print(f'| `{app}` | {name} ({e}) | `{peer}` | | | not read: no public RPC answered |'); continue
        url, tok, bal, code = got
        if tok is None:
            print(f'| `{app}` | {name} ({e}) | `{peer}` | no answer | | code {max(0, (len(code or "0x") - 2) // 2)} bytes|'); continue
        kind = 'burn and mint (token() is the peer itself)' if tok == peer else ('lockbox: holds the token' if bal else 'another token, balance 0')
        print(f'| `{app}` | {name} ({e}) | `{peer}` | `{tok}` | {bal} | {kind}|', flush=True)
