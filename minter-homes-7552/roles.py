"""roles.py ADDR [chainid]: RoleGranted/RoleRevoked logs of an AccessControl contract from Routescan; prints role, account, block."""
import json, sys, time, urllib.request
from eth_utils import keccak

a = sys.argv[1]; cid = sys.argv[2] if len(sys.argv) > 2 else '1'
names = {}
for r in ['PROPOSER_ROLE', 'EXECUTOR_ROLE', 'CANCELLER_ROLE', 'TIMELOCK_ADMIN_ROLE', 'DEFAULT_ADMIN_ROLE']:
    names['0x' + keccak(text=r).hex()] = r
names['0x' + '00' * 32] = 'DEFAULT_ADMIN_ROLE(0)'
for ev in ['RoleGranted', 'RoleRevoked']:
    t = '0x' + keccak(text=ev + '(bytes32,address,address)').hex()
    u = f'https://api.routescan.io/v2/network/mainnet/evm/{cid}/etherscan/api?module=logs&action=getLogs&address={a}&topic0={t}&fromBlock=0&toBlock=999999999'
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'user-agent': 'curl/8'}), timeout=60))
    res = d.get('result')
    if not isinstance(res, list):
        print(ev, d); continue
    for l in res:
        print(ev, names.get(l['topics'][1], l['topics'][1]), '0x' + l['topics'][2][26:], int(l['blockNumber'], 16))
    time.sleep(1)
