# Every LayerZero v2 route of each OApp given, read at one block: the peer on each v2 chain id of LayerZero's metadata,
# the receive library and its ULN config (required and optional verifiers), each verifier's own quorum, and who may
# switch the verifiers (the endpoint's delegate, the owner), with a Safe's owners and the transactions each has sent.
# Usage: ETH_RPC_URL=<node> lz2routes.py BLOCK ADDR...   (one request at a time, batched through Multicall3)
import json, os, sys, urllib.request
from eth_abi import encode, decode
from eth_utils import keccak

U = os.environ['ETH_RPC_URL']
B = hex(int(sys.argv[1]))
APPS = [a.lower() for a in sys.argv[2:]]
EP = '0x1a44076050125825900e736c501f859c50fe728c'
MC = '0xca11bde05977b3631167028862be2a173976ca11'
HERE = os.path.dirname(os.path.abspath(__file__))
E = {}
for k, v in json.load(open(os.path.join(HERE, 'lzmeta.json'))).items():
    for d in v.get('deployments', []) or []:
        if str(d.get('version')) == '2' and d.get('eid') and 30000 < int(d['eid']) < 40000 and int(d['eid']) != 30101:
            E[int(d['eid'])] = k
IDS = sorted(E)


def rpc(m, p):
    r = json.load(urllib.request.urlopen(urllib.request.Request(
        U, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode(),
        {'content-type': 'application/json'}), timeout=300))
    if 'error' in r:
        raise RuntimeError(r['error'])
    return r['result']


def cd(sig, *v):
    t = sig[sig.index('(') + 1:-1]
    return keccak(text=sig)[:4] + encode(t.split(',') if t else [], list(v))


def mc(calls):
    out = []
    for i in range(0, len(calls), 150):
        part = calls[i:i + 150]
        data = keccak(text='aggregate3((address,bool,bytes)[])')[:4] + encode(
            ['(address,bool,bytes)[]'], [[(t, True, d) for t, d in part]])
        r = rpc('eth_call', [{'to': MC, 'data': '0x' + data.hex()}, B])
        out += decode(['(bool,bytes)[]'], bytes.fromhex(r[2:]))[0]
    return out


ad = lambda x: '0x' + x[1][-20:].hex() if x[0] and len(x[1]) == 32 else None
nu = lambda x: int.from_bytes(x[1], 'big') if x[0] and len(x[1]) == 32 else None
Q = {}


def quorum(a):
    if a not in Q:
        r = mc([(a, cd('quorum()')), (a, cd('threshold()')), (a, cd('getThreshold()'))])
        Q[a] = nu(r[0]) or nu(r[1]) or nu(r[2])
    return Q[a]


def kind(a, depth=0):
    if not a or int(a, 16) == 0:
        return {'a': a, 'kind': 'zero'}
    c = rpc('eth_getCode', [a, B])
    if c == '0x' or c.startswith('0xef0100'):
        return {'a': a, 'kind': 'key' if c == '0x' else '7702', 'sent': int(rpc('eth_getTransactionCount', [a, B]), 16)}
    r = mc([(a, cd('getThreshold()')), (a, cd('getOwners()')), (a, cd('owner()')), (a, cd('getMinDelay()'))])
    t = nu(r[0])
    if t and r[1][0]:
        ow = decode(['address[]'], r[1][1])[0]
        owners = [kind(x, depth + 1) if depth < 2 else {'a': x} for x in ow]
        return {'a': a, 'kind': 'safe', 'threshold': t, 'owners': owners,
                'owners_sent': sum(1 for o in owners if o.get('kind') in ('key', '7702') and o.get('sent'))}
    return {'a': a, 'kind': 'contract', 'owner': ad(r[2]), 'min_delay': nu(r[3])}


def short(k):
    if k['kind'] in ('key', '7702'):
        return f"{k['kind']} {k['a']} sent {k['sent']}"
    if k['kind'] == 'safe':
        o = ', '.join(f"{x['a'][:10]}:{x.get('kind')}/{x.get('sent')}" for x in k['owners'])
        return f"safe {k['threshold']}/{len(k['owners'])} {k['a']} owners that sent {k['owners_sent']} [{o}]"
    return f"{k['kind']} {k['a']} {k.get('owner') or ''}"


out = {}
for a in APPS:
    Q.clear()
    r = mc([(a, cd('peers(uint32)', e)) for e in IDS])
    peers = [(e, x[1]) for e, x in zip(IDS, r) if x[0] and len(x[1]) == 32 and int.from_bytes(x[1], 'big')]
    g = mc([(EP, cd('delegates(address)', a)), (a, cd('owner()')), (a, cd('totalSupply()')), (a, cd('decimals()')),
            (a, cd('token()')), (a, cd('endpoint()')), (a, cd('symbol()'))])
    dl, ow = ad(g[0]), ad(g[1])
    sym = decode(['string'], g[6][1])[0] if g[6][0] else None
    dk = kind(dl)
    ok = dk if ow == dl else kind(ow)
    print('==', a, sym, 'supply', nu(g[2]), 'decimals', nu(g[3]), 'token', ad(g[4]), 'endpoint', ad(g[5]))
    print('   delegate', short(dk))
    print('   owner', 'same' if ow == dl else short(ok))
    routes = []
    for e, p in peers:
        lib = mc([(EP, cd('getReceiveLibrary(address,uint32)', a, e))])[0]
        if not lib[0]:
            routes.append((999, e, E[e], p.hex(), 'no library'))
            continue
        l, isdef = decode(['address', 'bool'], lib[1])
        u = mc([(l, cd('getUlnConfig(address,uint32)', a, e))])[0]
        if not u[0]:
            routes.append((999, e, E[e], p.hex(), f'library {l} gives no config'))
            continue
        conf, reqc, optc, optt, req, opt = decode(['(uint64,uint8,uint8,uint8,address[],address[])'], u[1])[0]
        rq = [(x, quorum(x)) for x in req]
        op = sorted([(quorum(x) or 99, x) for x in opt])
        need = sum(k or 99 for _, k in rq) + sum(k for k, _ in op[:optt])
        peer = '0x' + p.hex()[-40:] if p.hex().startswith('0' * 24) else '0x' + p.hex()
        routes.append((need, e, E[e], peer, l, 'default' if isdef else 'set', 'conf', conf,
                       'req', [(x, k) for x, k in rq], 'opt', optt, 'of', [(x, k) for k, x in op]))
    routes.sort(key=lambda x: x[0])
    for x in routes:
        print('  ', *x)
    out[a] = dict(symbol=sym, supply=nu(g[2]), token=ad(g[4]), endpoint=ad(g[5]), delegate=dk, owner=ok,
                  routes=[list(x) for x in routes])
    sys.stdout.flush()
if APPS:
    json.dump(out, open(os.path.join(HERE, 'routes.json'), 'w'), indent=1)
