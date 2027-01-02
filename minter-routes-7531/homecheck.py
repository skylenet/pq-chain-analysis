# For each lockbox peer: its peers(30101) (is it set to the Ethereum app?), token(), what it holds (ERC-20 balance,
# or native balance when token() is zero), owner(), paused(). State now, public RPCs. Usage: homecheck.py
import json, os, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
meta = json.load(open(os.path.join(HERE, 'lzmeta.json')))
rp = {}
for k, v in meta.items():
    for d in v.get('deployments', []) or []:
        if str(d.get('version')) == '2' and d.get('eid'):
            rp[int(d['eid'])] = [r['url'] for r in v.get('rpcs', []) if r.get('url', '').startswith('https')]
EXTRA = {}  # more RPCs tried by hand for chains whose listed ones did not answer
L = [('GM ETH/USD', 30110, '0xfcff5015627b8ce9ceaa7f5b38a6679f65fe39a7', '0xfcff5015627b8ce9ceaa7f5b38a6679f65fe39a7'),
     ('GM BTC/USD', 30110, '0x91dd54aa8ba9dfde8b956cfb709a7c418f870e21', '0x91dd54aa8ba9dfde8b956cfb709a7c418f870e21'),
     ('GULL', 30217, '0x617f1536dafd893994b9f51381f78875c86d2e95', '0xab5bff303312e24dc77bb71a451343f9feb20093'),
     ('HYPE', 30367, '0x1e0470ef72d029bdc87d3b8543fb62fc04db9670', '0x0762365e088fb8d285b295d782bb7b23690713e2'),
     ('cbBTC', 30184, '0x0eca5fa53b2951f78e916c9b29f45c8d909f1cb2', '0x2e3023ca882ee359ebfa69b740be318df1b5cd7c'),
     ('CREDIT', 30416, '0x08c5b6daf7363ee75789d68d7ee522de7d94b396', '0xe33322da1380e61e5ae5dfb21e7f62924c73004c'),
     ('BONSAI', 30110, '0x3a4031e4f1eceb265c9b815a68e0e153f8644d5c', '0xa756be6948720a4f6f3bff82ac50eea1e68208b7'),
     ('SHARDS', 30102, '0x6efe65c2426b51e9aa0427b96c313e5d8715fd06', '0x6efe65c2426b51e9aa0427b96c313e5d8715fd06'),
     ('sUSDa zircuit', 30303, '0x5d5c8aec46661f029a5136a4411c73647a5714a7', '0x2b66aade1e9c062ff411bd47c44e0ad696d43bd9'),
     ('sUSDa mp1', 30331, '0x2840f9d9f96321435ab0f977e7fdbf32ea8b304f', '0x2b66aade1e9c062ff411bd47c44e0ad696d43bd9'),
     ('sUSDa botanix', 30376, '0x4b9d58314aa14ada0b96714cc87486a7a17231d0', '0x2b66aade1e9c062ff411bd47c44e0ad696d43bd9')]


def rpc(url, calls):
    body = json.dumps([{'jsonrpc': '2.0', 'id': i, 'method': m, 'params': p} for i, (m, p) in enumerate(calls)]).encode()
    out = json.load(urllib.request.urlopen(urllib.request.Request(url, body, {'content-type': 'application/json', 'user-agent': 'curl/8'}), timeout=20))
    out = out if isinstance(out, list) else [out]
    return [r.get('result') for r in sorted(out, key=lambda r: r.get('id', 0))]


c = lambda to, d: ('eth_call', [{'to': to, 'data': d}, 'latest'])
for name, e, peer, eth in L:
    for url in EXTRA.get(e, []) + rp.get(e, [])[:6]:
        try:
            pb, tok, own, pau, code, nat, blk = rpc(url, [c(peer, '0xbb0b6a53' + hex(30101)[2:].rjust(64, '0')), c(peer, '0xfc0c546a'),
                                                 c(peer, '0x8da5cb5b'), c(peer, '0x5c975abb'), ('eth_getCode', [peer, 'latest']),
                                                 ('eth_getBalance', [peer, 'latest']), ('eth_blockNumber', [])])
            t = '0x' + tok[-40:] if tok and len(tok) >= 66 else None
            bal = rpc(url, [c(t, '0x70a08231' + peer[2:].rjust(64, '0'))])[0] if t and int(t, 16) else None
            print(name, e, peer, 'block', int(blk, 16), 'code', (len(code) - 2) // 2, 'peer back', pb and pb[-40:] == eth[2:], pb,
                  'token', t, 'erc20 held', bal and int(bal, 16), 'native held', int(nat, 16), 'owner', own and '0x' + own[-40:],
                  'paused', pau, flush=True)
            break
        except Exception as ex:
            time.sleep(0.5)
    else:
        print(name, e, peer, 'no public RPC answered', flush=True)
