# An OpenZeppelin TimelockController's delay and the accounts granted its roles, from its own RoleGranted and
# RoleRevoked logs between its creation block (found by bisecting eth_getCode) and BLOCK.
# Usage: ETH_RPC_URL=<node> timelock.py BLOCK ADDR
import json, os, sys, urllib.request
from eth_utils import keccak

U = os.environ['ETH_RPC_URL']; B = int(sys.argv[1]); A = sys.argv[2].lower()


def rpc(m, p):
    r = json.load(urllib.request.urlopen(urllib.request.Request(U, json.dumps(
        {'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode(), {'content-type': 'application/json'}), timeout=300))
    if 'error' in r:
        raise RuntimeError(r['error'])
    return r['result']


def call(sig, data=''):
    return rpc('eth_call', [{'to': A, 'data': '0x' + keccak(text=sig)[:4].hex() + data}, hex(B)])


print('getMinDelay', int(call('getMinDelay()'), 16))
lo, hi = 0, B
while hi - lo > 1:
    mid = (lo + hi) // 2
    if rpc('eth_getCode', [A, hex(mid)]) == '0x':
        lo = mid
    else:
        hi = mid
print('created at block', hi)
roles = {('0x' + keccak(text=n).hex()): n for n in ('PROPOSER_ROLE', 'EXECUTOR_ROLE', 'CANCELLER_ROLE', 'TIMELOCK_ADMIN_ROLE')}
roles['0x' + '00' * 32] = 'DEFAULT_ADMIN_ROLE'
G = '0x' + keccak(text='RoleGranted(bytes32,address,address)').hex()
R = '0x' + keccak(text='RoleRevoked(bytes32,address,address)').hex()
F = int(sys.argv[3]) if len(sys.argv) > 3 else hi
T = int(sys.argv[4]) if len(sys.argv) > 4 else hi
print('logs from', F, 'to', T)
for t, what in ((G, 'granted'), (R, 'revoked')):
    for x in rpc('eth_getLogs', [{'address': A, 'topics': [t], 'fromBlock': hex(F), 'toBlock': hex(T)}]):
        print(what, roles.get(x['topics'][1], x['topics'][1]), '0x' + x['topics'][2][-40:], 'block', int(x['blockNumber'], 16))
for role, n in roles.items():
    print(n, 'members now:')
