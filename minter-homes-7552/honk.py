"""HONK's Solana end: an older LayerZero OFT program whose OftConfig account (FjPBJx7V) has ext = Adapter(escrow).
Reads the config, the escrow's balance and the peer account for Ethereum (seeds "Peer", config, 30101 big-endian).
Run: uv run -q --with base58 --with solders python -I honk.py rpcs.json"""
import base64, json, sys, urllib.request
import base58
from solders.pubkey import Pubkey
u = json.load(open(sys.argv[1]))['30168']
def rpc(m, p):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode(), {'content-type': 'application/json', 'user-agent': 'Mozilla/5.0'}), timeout=30))['result']
e = lambda x: base58.b58encode(x).decode()
CFG = 'FjPBJx7Vui2BTfLfATt8LBro7yvC8pVbh8tXFWfnPSvF'
a = rpc('getAccountInfo', [CFG, {'encoding': 'base64'}]); prog = a['value']['owner']; d = base64.b64decode(a['value']['data'][0])
kind = {0: 'Native (mints)', 1: 'Adapter (locks)'}[d[145]]; esc = e(d[146:178])
print('slot', a['context']['slot'], 'config', CFG, 'program', prog, 'ld2sd', int.from_bytes(d[8:16], 'little'), 'mint', e(d[16:48]), 'admin', e(d[113:145]), 'kind', kind, 'escrow', esc)
b = rpc('getTokenAccountBalance', [esc]); print('escrow holds', b['value']['uiAmountString'])
pda, _ = Pubkey.find_program_address([b'Peer', bytes(Pubkey.from_string(CFG)), (30101).to_bytes(4, 'big')], Pubkey.from_string(prog))
p = rpc('getAccountInfo', [str(pda), {'encoding': 'base64'}])['value']
if not p: print('peer account', pda, 'none'); sys.exit()
pd = base64.b64decode(p['data'][0]); print('peer account', pda, 'len', len(pd), 'accepts 0x' + pd[8:40].hex(), 'rate limiter tag', pd[40], 'rest', pd[41:].hex()[:120])
