# Simulate a call to the closed SYNC Solana OFT program and, as a control, to LayerZero's endpoint program.
# Usage: SOLANA_RPC=<public Solana JSON-RPC endpoint> uv run --with solders python sim.py <funded-fee-payer-pubkey>
import base64, hashlib, json, os, sys, urllib.request
from solders.pubkey import Pubkey
from solders.message import Message
from solders.instruction import Instruction
from solders.hash import Hash
from solders.transaction import VersionedTransaction
from solders.null_signer import NullSigner

RPC = os.environ['SOLANA_RPC']
payer = Pubkey.from_string(sys.argv[1])

def rpc(m, p):
    body = json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request(RPC, body, {'content-type': 'application/json'}), timeout=30))
    if 'error' in r: raise RuntimeError(r['error'])
    return r['result']

bh = rpc('getLatestBlockhash', [{'commitment': 'finalized'}])['value']['blockhash']
for name, prog, data in [
    ('closed SYNC OFT program', 'EtsL4MN2pjTiYdg8NhBXgHhe7mf9ZrQRwiUtFMwQ4AEF', hashlib.sha256(b'global:oft_version').digest()[:8]),
    ('endpoint program (control)', '76y77prsiCMvXMjuoZ5VRrhG5qYBrUMYTE5WgHqgjEn6', bytes(8)),
]:
    ix = Instruction(Pubkey.from_string(prog), data, [])
    msg = Message.new_with_blockhash([ix], payer, Hash.from_string(bh))
    tx = VersionedTransaction(msg, [NullSigner(payer)])
    sim = rpc('simulateTransaction', [base64.b64encode(bytes(tx)).decode(),
                                      {'encoding': 'base64', 'sigVerify': False, 'replaceRecentBlockhash': True, 'commitment': 'finalized'}])
    v = sim['value']
    print('==', name, prog)
    print('slot', sim['context']['slot'], 'err', v.get('err'), 'fee', v.get('fee'))
    print('logs', v.get('logs'))
