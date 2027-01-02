"""Every open LayerZero v2 route of each minter at its card's block: the peer, the receive library, the verifiers it
asks for and the fewest of their keys that suffice; and who can switch the verifiers (the endpoint's delegate), what
kind of account that is and how many transactions it has sent. Reads go to $ETH_RPC_URL, one at a time, batched
through Multicall3.

Run: ETH_RPC_URL=<node> uv run -q --with eth-abi --with eth-utils --with pycryptodome python -I routes.py cards.json
"""
import json, os, sys, urllib.request
from eth_abi import encode, decode
from eth_utils import keccak

U = os.environ['ETH_RPC_URL']
MC = '0xca11bde05977b3631167028862be2a173976ca11'
EP = '0x1a44076050125825900e736c501f859c50fe728c'


def rpc(m, p):
    r = json.load(urllib.request.urlopen(urllib.request.Request(
        U, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode(),
        {'content-type': 'application/json'}), timeout=300))
    assert 'result' in r, r
    return r['result']


def cd(s, ty=(), va=()):
    return keccak(text=s)[:4] + encode(list(ty), list(va))


def multi(c, bl):
    d = cd('aggregate3((address,bool,bytes)[])', ['(address,bool,bytes)[]'], [[(t, True, x) for t, x in c]])
    return decode(['(bool,bytes)[]'], bytes.fromhex(rpc('eth_call', [{'to': MC, 'data': '0x' + d.hex()}, hex(bl)])[2:]))[0]


A = lambda b: '0x' + b[-20:].hex()
Q = {}


def quorum(ds, bl):
    n = [d for d in ds if (d, bl) not in Q]
    if n:
        for d, (ok, x) in zip(n, multi([(d, cd('quorum()')) for d in n], bl)):
            Q[d, bl] = int.from_bytes(x[:32], 'big') if ok and len(x) >= 32 else None


def keys(u, bl):
    _, _, _, ot, r, o = u
    quorum(list(r) + list(o), bl)
    f = lambda d: Q[d, bl] if Q[d, bl] is not None else 1
    odd = [d for d in list(r) + list(o) if Q[d, bl] is None]
    return sum(map(f, r)) + sum(sorted(map(f, o))[:ot]), len(r) + ot, odd


def who(y, bl):
    if int(y, 16) == 0:
        return {'kind': 'none'}
    c = rpc('eth_getCode', [y, hex(bl)])
    n = int(rpc('eth_getTransactionCount', [y, hex(bl)]), 16)
    if c == '0x' or c.startswith('0xef0100'):
        return {'kind': 'plain key', 'nonce': n}
    (ok, x), (o2, y2) = multi([(y, cd('getThreshold()')), (y, cd('getOwners()'))], bl)
    if ok and len(x) == 32:
        ow = list(decode(['address[]'], y2)[0])
        return {'kind': 'Safe', 'threshold': int.from_bytes(x, 'big'),
                'owners': [(o, len(rpc('eth_getCode', [o, hex(bl)])) // 2 - 1,
                            int(rpc('eth_getTransactionCount', [o, hex(bl)]), 16)) for o in ow]}
    return {'kind': 'contract', 'bytes': len(c) // 2 - 1}


out = []
for m in json.load(open(sys.argv[1])):
    a, bl = m['a'], m['block']
    eids = [30000 + i for i in range(100, 460)]
    ps = multi([(a, cd('peers(uint32)', ['uint32'], [e])) for e in eids], bl)
    peers = {e: '0x' + x.hex() for e, (ok, x) in zip(eids, ps) if ok and len(x) == 32 and any(x)}
    R = []
    if peers:
        L = list(peers)
        lib = multi([(EP, cd('getReceiveLibrary(address,uint32)', ['address', 'uint32'], [a, e])) for e in L], bl)
        to = multi([(EP, cd('receiveLibraryTimeout(address,uint32)', ['address', 'uint32'], [a, e])) for e in L], bl)
        for e, (ok, x), (o2, t) in zip(L, lib, to):
            if not ok:
                R.append(dict(eid=e, note='no library')); continue
            l, dflt = decode(['address', 'bool'], x)
            nt = ''
            if o2 and any(t) and decode(['address', 'uint256'], t)[1] > bl:
                nt = 'old library still valid ' + str(decode(['address', 'uint256'], t))
            ok2, r = multi([(l, cd('getUlnConfig(address,uint32)', ['address', 'uint32'], [a, e]))], bl)[0]
            if not ok2:
                R.append(dict(eid=e, library=l, default=dflt, note='no ULN config ' + nt)); continue
            u = decode(['(uint64,uint8,uint8,uint8,address[],address[])'], r)[0]
            k, n, odd = keys(u, bl)
            R.append(dict(eid=e, library=l, default=dflt, required=list(u[4]), optional=list(u[5]), opt_threshold=u[3],
                          quorums={d: Q[d, bl] for d in list(u[4]) + list(u[5])}, keys=k, verifiers=n, odd=odd,
                          dead=any(d.startswith('0x000000000000000000000000000000000000dead') for d in u[4]), note=nt))
    dl = A(multi([(EP, cd('delegates(address)', ['address'], [a]))], bl)[0][1])
    ok, ow = multi([(a, cd('owner()'))], bl)[0]
    ow = A(ow) if ok and len(ow) == 32 else '0x' + '0' * 40
    rec = dict(id=m['id'], a=a, block=bl, peers=peers, routes=R, delegate=dl, delegate_who=who(dl, bl), owner=ow,
               owner_who=who(ow, bl))
    out.append(rec)
    print('##', m['id'], 'delegate', dl, rec['delegate_who'], 'owner', ow, rec['owner_who'], flush=True)
    for r in R:
        print('   ', r['eid'], 'peer', peers[r['eid']][-40:], {k: v for k, v in r.items() if k not in ('eid',)}, flush=True)
    json.dump(out, open('routes.json', 'w'), indent=1)
