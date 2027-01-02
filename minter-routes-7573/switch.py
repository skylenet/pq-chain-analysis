# Who can switch the verifiers of SYNC and of LockstepToken, and their upgrade paths, read at one block.
# Usage: ETH_RPC_URL=<node> python3 switch.py BLOCK
import json, os, sys, urllib.request
from eth_abi import encode
from eth_utils import keccak

U = os.environ['ETH_RPC_URL']
B = hex(int(sys.argv[1]))
EP = '0x1a44076050125825900e736c501f859c50fe728c'
TOKENS = {'SYNC': '0xf1d50fc071eef0861084c4fba86cdf8424a965aa',
          'LockstepToken': '0x5f9314ff28817500bf3c556f372766e7919dc8f6'}
FACTORY = '0x75831a60b2fbe664e558e75d07cec63dedcd01d9'
DEPLOYER = '0xebfec8a9ea678432587856c9d0612c98e82257f2'
LIB = '0xc02ab410f0734efa3f14628780e6e695156024c2'

def rpc(m, p):
    body = json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request(U, body, {'content-type': 'application/json'}), timeout=120))
    if 'error' in r:
        raise RuntimeError(r['error'])
    return r['result']

def call(to, sig, types=(), args=()):
    data = '0x' + keccak(text=sig)[:4].hex() + (encode(list(types), list(args)).hex() if types else '')
    return rpc('eth_call', [{'to': to, 'data': data}, B])

def try_call(to, sig, types=(), args=()):
    try:
        return call(to, sig, types, args)
    except Exception:
        return None

def s4(sig):
    return keccak(text=sig)[:4].hex()

def code(a):
    return rpc('eth_getCode', [a, B]).lower()[2:]

def has_sel(c, sig):
    h = s4(sig)
    return (h in c, ('%08x' % (int(h, 16) >> 4)) in c)

def disasm_ops(c):
    c = bytes.fromhex(c); i = 0; ops = []
    while i < len(c):
        op = c[i]
        if 0x60 <= op <= 0x7f:
            i += 1 + (op - 0x5f)
        else:
            ops.append(op); i += 1
    return ops

SELS = ['setConfig(address,address,(uint32,uint32,bytes)[])', 'setSendLibrary(address,uint32,address)',
        'setReceiveLibrary(address,uint32,address,uint256)', 'setDelegate(address)',
        'setEnforcedOptions((uint32,uint16,bytes)[])', 'setPeer(uint32,bytes32)',
        'transferOwnership(address)', 'upgradeTo(address)', 'upgradeToAndCall(address,bytes)',
        'upgrade(address,address)']

print('block', int(B, 16))
print('factory', FACTORY, 'deployer', DEPLOYER)
for name, a in TOKENS.items():
    print('==', name, a)
    dl = call(EP, 'delegates(address)', ['address'], [a])
    dl = '0x' + dl[-40:]
    ow = try_call(a, 'owner()')
    ow = ('0x' + ow[-40:]) if ow else None
    print('  delegate', dl, 'code bytes', (len(code(dl)) // 2) if dl else 0)
    print('  owner', ow if ow else 'no owner() answer')
    if ow:
        print('  owner code bytes', len(code(ow)) // 2)
    c = code(a)
    ops = disasm_ops(c)
    print('  bytecode bytes', len(c) // 2, 'DELEGATECALL ops', ops.count(0xf4), 'SELFDESTRUCT ops', ops.count(0xff))
    for s in SELS:
        d, sh = has_sel(c, s)
        if d or sh:
            print('  selector present', s, 'direct' if d else 'shifted')
    # endpoint setConfig: from the delegate and from another account
    data = '0x' + s4('setConfig(address,address,(uint32,uint32,bytes)[])') + encode(
        ['address', 'address', '(uint32,uint32,bytes)[]'], [a, LIB, []]).hex()
    for who, frm in [('delegate', dl), ('other', '0x1111111111111111111111111111111111111111')]:
        body = json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': 'eth_call',
                           'params': [{'from': frm, 'to': EP, 'data': data}, B]}).encode()
        r = json.load(urllib.request.urlopen(urllib.request.Request(U, body, {'content-type': 'application/json'}), timeout=120))
        print('  endpoint setConfig from', who, frm, '->', r.get('result') if 'result' in r else 'reverted ' + str(r.get('error', {}).get('data', ''))[:10])
print('== factory', FACTORY)
print('  owner', '0x' + call(FACTORY, 'owner()')[-40:])
print('  pendingOwner', '0x' + call(FACTORY, 'pendingOwner()')[-40:])
fo = '0x' + call(FACTORY, 'owner()')[-40:]
print('  owner code bytes', len(code(fo)) // 2, 'owner nonce', int(rpc('eth_getTransactionCount', [fo, B]), 16))
print('  deployer', '0x' + call(FACTORY, 'deployer()')[-40:])
c = code(FACTORY)
for s in SELS:
    d, sh = has_sel(c, s)
    if d or sh:
        print('  selector present', s, 'direct' if d else 'shifted')
for name, a in [('deployer', DEPLOYER)]:
    c = code(a)
    print('==', name, a, 'bytes', len(c) // 2)
    for s in SELS:
        d, sh = has_sel(c, s)
        if d or sh:
            print('  selector present', s, 'direct' if d else 'shifted')
