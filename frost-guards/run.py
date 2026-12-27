"""#5828: guard refusals behind the FROST group approval, as eth_call with state overrides.
Runs against ETH_RPC_URL (an archive node). Reads the deposit and escrow cases from the cards' checks.
Usage: ETH_RPC_URL=... python3 run.py <repo root>"""
import json, os, sys, subprocess, urllib.request, yaml
U = os.environ['ETH_RPC_URL']
def rpc(m, *p):
    r = urllib.request.Request(U, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': list(p)}).encode(), {'content-type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=300))
def show(label, frm, to, data, block, ov):
    r = rpc('eth_call', {'from': frm, 'to': to, 'data': data, 'gas': hex(30_000_000)}, hex(block), ov)
    if 'error' in r:
        d = r['error'].get('data', '') or ''
        if d.startswith('0x08c379a0'):
            b = bytes.fromhex(d[10:]); n = int.from_bytes(b[32:64], 'big'); d = repr(b[64:64 + n].decode())
        print(f'{label}: reverts {d}')
    else:
        print(f'{label}: ok {r["result"][:66]}')
def card(name):
    path = next(f'{root}/{d}/{name}.md' for d in ('findings', 'triage') if os.path.exists(f'{root}/{d}/{name}.md'))
    t = open(path).read().split('---')[1]
    return {c['id']: c for c in yaml.safe_load(t)['checks']}
root = sys.argv[1]
w = lambda v: '0x' + hex(v)[2:].rjust(64, '0')
print('== deposits 0x8c277b3e: credited deposit with another recipient (block 26,643,110)')
c = card('contract-8c277b3e-frost-approved-deposits')
for k in ('approved', 'not-approved', 'forged-recipient', 'forged-recipient-control'):
    x = c[k]; show(k, x['from'], x['call'], x['data'], x['at'], x.get('override', {}))
print('== escrow 0xd8650559: recorded payment with another payee (block 26,656,975)')
c = card('contract-d8650559-frost-approved-escrow')
for k in ('approved', 'not-approved', 'forged-payee', 'forged-payee-control'):
    x = c[k]; show(k, x['from'], x['call'], x['data'], x['at'], x.get('override', {}))
print('== escrow 0xd8650559: naming a recovery contract (block 26,720,000)')
E = '0xd86505597015b858bbc760ba10ba1cfdcd0721d7'; F = '0x3e850192644dd39122bee8ae7b08cda72c0ee5d2'
BT = '0x5cf59aef9ba74de6b710c943a111b81a1549d17e'; AP = '0x4e677e6d523981d7c810a0af008dc4aeda64787c'
S = '0x0000000000000000000000000000000000c0ffee'; X = '0x00000000000000000000000000000000000c0de1'
idx = lambda key, slot: subprocess.check_output(['cast', 'index', key[0], key[1], str(slot)]).decode().strip()
OPID = '0x1aa785e16e4c02a2f45f50d9432c407914890027881777a69889c255f28c4834'  # the approval contract's id for this call (1368f95e)
data = '0xe8e3df3c' + S[2:].rjust(64, '0') + OPID[2:]
stub = {F: {'stateDiff': {idx(('address', S), 0): w(1)}}, S: {'code': '0x73' + E[2:] + '60005260206000f3'}}
forge = {AP: {'stateDiff': {idx(('bytes32', OPID), 4): '0x' + E[2:].rjust(64, '0'), idx(('bytes32', OPID), 5): w(1)}}}
one = {BT: {'stateDiff': {w(2): w(1)}}}
print('batch counter', int(rpc('eth_call', {'to': BT, 'data': '0xaffed0e0'}, hex(26720000))['result'], 16))
show('factory-marked stub, no approval', X, E, data, 26720000, {**stub})
show('factory-marked stub, forged approval', X, E, data, 26720000, {**stub, **forge})
show('counter set to 1, no approval', X, E, data, 26720000, {**stub, **one})
show('counter set to 1, forged approval', X, E, data, 26720000, {**stub, **forge, **one})
