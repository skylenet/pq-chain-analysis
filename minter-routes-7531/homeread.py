# Home-chain reads for the lockbox peers of #7531, each pinned to one block of its chain, printed with the exact
# JSON-RPC calls, so they can be run again. For each peer: peers(30101) (is it set to the Ethereum contract?), token(),
# what it holds (balanceOf of token(), or the native balance when token() is zero), owner(); and for that owner on the
# home chain: its code size, and for a Safe its threshold and owners. RPCs: those of LayerZero's metadata (lzmeta.json).
# Usage: homeread.py > home-reads.txt
import json, os, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
meta = json.load(open(os.path.join(HERE, 'lzmeta.json')))
RPCS = {}
for k, v in meta.items():
    for d in v.get('deployments', []) or []:
        if str(d.get('version')) == '2' and d.get('eid'):
            RPCS[int(d['eid'])] = [r['url'] for r in v.get('rpcs', []) if r.get('url', '').startswith('https')]
L = [('GM ETH/USD', 30110, '0xfcff5015627b8ce9ceaa7f5b38a6679f65fe39a7', '0xfcff5015627b8ce9ceaa7f5b38a6679f65fe39a7'),
     ('GM BTC/USD', 30110, '0x91dd54aa8ba9dfde8b956cfb709a7c418f870e21', '0x91dd54aa8ba9dfde8b956cfb709a7c418f870e21'),
     ('GULL', 30217, '0x617f1536dafd893994b9f51381f78875c86d2e95', '0xab5bff303312e24dc77bb71a451343f9feb20093'),
     ('HYPE', 30367, '0x1e0470ef72d029bdc87d3b8543fb62fc04db9670', '0x0762365e088fb8d285b295d782bb7b23690713e2'),
     ('cbBTC', 30184, '0x0eca5fa53b2951f78e916c9b29f45c8d909f1cb2', '0x2e3023ca882ee359ebfa69b740be318df1b5cd7c'),
     ('CREDIT', 30416, '0x08c5b6daf7363ee75789d68d7ee522de7d94b396', '0xe33322da1380e61e5ae5dfb21e7f62924c73004c'),
     ('BONSAI', 30110, '0x3a4031e4f1eceb265c9b815a68e0e153f8644d5c', '0xa756be6948720a4f6f3bff82ac50eea1e68208b7'),
     ('SHARDS', 30102, '0x6efe65c2426b51e9aa0427b96c313e5d8715fd06', '0x6efe65c2426b51e9aa0427b96c313e5d8715fd06')]


def post(url, body):
    req = urllib.request.Request(url, json.dumps(body).encode(), {'content-type': 'application/json', 'user-agent': 'curl/8'})
    data = urllib.request.urlopen(req, timeout=20).read(2_000_000)
    return json.loads(data)


def one(url, method, params):
    r = post(url, {'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params})
    if 'error' in r:
        raise RuntimeError(r['error'])
    return r['result']


for name, eid, peer, eth in L:
    for url in RPCS.get(eid, [])[:8]:
        print(f'# {name}: trying RPC {RPCS[eid].index(url)}', file=sys.stderr, flush=True)
        try:
            blk = one(url, 'eth_blockNumber', [])
            tag = blk
            log = []

            def rd(method, params):
                res = one(url, method, params + [tag])
                log.append((method, params + [tag], res))
                return res

            call = lambda to, data: rd('eth_call', [{'to': to, 'data': data}])
            pb = call(peer, '0xbb0b6a53' + hex(30101)[2:].rjust(64, '0'))
            tok = '0x' + call(peer, '0xfc0c546a')[-40:]
            if int(tok, 16):
                held = int(call(tok, '0x70a08231' + peer[2:].rjust(64, '0')), 16)
                dec = int(call(tok, '0x313ce567'), 16)
            else:
                held = int(rd('eth_getBalance', [peer]), 16)
                dec = 18
            own = '0x' + call(peer, '0x8da5cb5b')[-40:]
            code = rd('eth_getCode', [own])
            safe = ''
            if code != '0x':
                t = call(own, '0xe75235b8')  # getThreshold()
                o = call(own, '0xa0e67e2b')  # getOwners()
                n = int(o[66:130], 16)
                owners = ['0x' + o[130 + 64 * i + 24:130 + 64 * (i + 1)] for i in range(n)]
                safe = f' Safe {int(t, 16)} of {n}: ' + ', '.join(owners)
            print(f'## {name}: peer {peer} on chain id {eid}, block {int(blk, 16)}')
            print(f'peer for Ethereum (30101): 0x{pb[-40:]} (Ethereum contract {eth}: {"same" if pb[-40:] == eth[2:] else "DIFFERENT"})')
            print(f'token(): {tok}{" (native coin)" if not int(tok, 16) else ""}; held by the peer: {held} ({held / 10 ** dec:,.6f} at {dec} decimals)')
            print(f'owner(): {own}; code {max(0, (len(code) - 2) // 2)} bytes.{safe}')
            print('calls:')
            for m, p, r in log:
                print('  ' + json.dumps({'method': m, 'params': p}) + ' -> ' + (r if len(r) < 200 else r[:200] + '...'))
            print(flush=True)
            break
        except Exception as ex:
            print(f'# {name}: {type(ex).__name__} at one listed RPC, next', file=sys.stderr)
            time.sleep(0.5)
    else:
        print(f'## {name}: no public RPC answered\n', flush=True)
