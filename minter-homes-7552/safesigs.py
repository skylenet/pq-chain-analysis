"""safesigs.py SAFE TXHASH...: for each executed Safe transaction, recompute its safeTxHash on the Safe one block before
it ran and recover the owners whose ECDSA signatures it carries (v 27/28 plain, v 31/32 eth_sign). Reads $ETH_RPC_URL.
Run: ETH_RPC_URL=<node> uv run -q --with eth-abi --with eth-utils --with pycryptodome --with eth-keys python -I safesigs.py SAFE TX..."""
import json, os, sys, urllib.request
from eth_abi import decode, encode
from eth_utils import keccak
from eth_keys import keys
U = os.environ['ETH_RPC_URL']
def rpc(m, p):
    return json.load(urllib.request.urlopen(urllib.request.Request(U, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode(), {'content-type': 'application/json'}), timeout=120))['result']
safe = sys.argv[1].lower()
T = ['address', 'uint256', 'bytes', 'uint8', 'uint256', 'uint256', 'uint256', 'address', 'address', 'bytes']
sel = keccak(text='execTransaction(address,uint256,bytes,uint8,uint256,uint256,uint256,address,address,bytes)')[:4]
for h in sys.argv[2:]:
    tx = rpc('eth_getTransactionByHash', [h]); b = int(tx['blockNumber'], 16)
    assert tx['to'].lower() == safe and bytes.fromhex(tx['input'][2:10]) == sel, 'not a direct execTransaction'
    a = decode(T, bytes.fromhex(tx['input'][10:]))
    n = int(rpc('eth_call', [{'to': safe, 'data': '0x' + keccak(text='nonce()')[:4].hex()}, hex(b - 1)]), 16)
    gh = keccak(text='getTransactionHash(address,uint256,bytes,uint8,uint256,uint256,uint256,address,address,uint256)')[:4]
    sh = bytes.fromhex(rpc('eth_call', [{'to': safe, 'data': '0x' + (gh + encode(T[:9] + ['uint256'], list(a[:9]) + [n])).hex()}, hex(b - 1)])[2:])
    sigs = a[9]; out = []
    for i in range(0, len(sigs), 65):
        r, s, v = sigs[i:i + 32], sigs[i + 32:i + 64], sigs[i + 64]
        if v in (27, 28): d = sh
        elif v in (31, 32): d = keccak(b'\x19Ethereum Signed Message:\n32' + sh); v -= 4
        else: out.append(f'type {v} (not ECDSA)'); continue
        out.append(keys.Signature(vrs=(v - 27, int.from_bytes(r, 'big'), int.from_bytes(s, 'big'))).recover_public_key_from_msg_hash(d).to_checksum_address().lower())
    print(h, 'block', b, 'safe nonce', n, 'safeTxHash 0x' + sh.hex(), 'signed by', ' '.join(out), flush=True)
