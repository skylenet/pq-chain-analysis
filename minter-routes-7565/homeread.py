# Home-chain reads for the lockbox peers of #7565, each pinned to one block of its chain, printed with the exact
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
L = [('ESPORTS.w', 30102, '0xb7200891e561ad3bfb632152b5f37d6c2739e4f5', '0xec78c53a7b196b283f99eb40587c8359af327cb3'),
     ('IDOL', 30102, '0xb5980fd3ead26d07993b683218256a780060b1db', '0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca'),
     ('QONE', 30367, '0x169c5e62128dcffb4b8a33db79d15e163cde647b', '0x067dd95a17f0aeb7b432819be44d878c0ea80a74'),
     ('xTOPAZ', 30102, '0x7947b32e4b30413c83ee3602996edf97f6093748', '0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6'),
     ('TEST', 30183, '0x39655dd658a1bb9cd090c793f83d2e355d97d94e', '0xc4d70105af3904a90649323ef34c8b58fc19634f')]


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
