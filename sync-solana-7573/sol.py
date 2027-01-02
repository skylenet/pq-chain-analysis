# Read the Solana peer of SYNC (eid 30168): its OFT store, mint, escrow, PeerConfig for Ethereum (eid 30101),
# its OFT program and ProgramData account, and the transaction that closed the program.
# Usage: SOLANA_RPC=<public Solana JSON-RPC endpoint> python3 sol.py <store-base58>
import hashlib, json, os, sys, urllib.request, base64

AL = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
RPC = os.environ['SOLANA_RPC']

def b58e(b):
    n = int.from_bytes(b, 'big'); s = ''
    while n: n, r = divmod(n, 58); s = AL[r] + s
    return '1' * (len(b) - len(b.lstrip(b'\0'))) + s

def b58d(s):
    n = 0
    for c in s: n = n * 58 + AL.index(c)
    b = n.to_bytes((n.bit_length() + 7) // 8, 'big')
    return b'\0' * (len(s) - len(s.lstrip('1'))) + b

def rpc(m, p):
    body = json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request(RPC, body, {'content-type': 'application/json'}), timeout=30))
    if 'error' in r: raise RuntimeError(r['error'])
    return r.get('result')

# --- ed25519 on-curve check and PDA derivation ---
P = 2 ** 255 - 19
D = (-121665 * pow(121666, P - 2, P)) % P

def on_curve(b):
    y = int.from_bytes(b, 'little') & ((1 << 255) - 1)
    y2 = (y * y) % P
    x2 = ((y2 - 1) * pow((D * y2 + 1) % P, P - 2, P)) % P
    return x2 == 0 or pow(x2, (P - 1) // 2, P) == 1

def find_pda(seeds, program):
    for bump in range(255, -1, -1):
        h = hashlib.sha256(b''.join(seeds) + bytes([bump]) + program + b'ProgramDerivedAddress').digest()
        if not on_curve(h):
            return b58e(h), bump
    raise RuntimeError('no pda')

def account(pk):
    r = rpc('getAccountInfo', [pk, {'encoding': 'base64'}])
    v = r.get('value') if r else None
    return (base64.b64decode(v['data'][0]) if v else None), (v['owner'] if v else None), (r['context']['slot'] if r else None)

store = sys.argv[1]
store_b = b58d(store)
print('store', store, 'hex', store_b.hex())
d, owner, slot = account(store)
print('slot', slot, 'owner program', owner, 'len', len(d), 'disc', d[:8].hex())
print('oft_type', d[8], '(0 mints, 1 locks)', 'ld2sd_rate', int.from_bytes(d[9:17], 'little'))
print('token_mint', b58e(d[17:49]))
print('token_escrow', b58e(d[49:81]))
print('endpoint_program', b58e(d[81:113]))
print('bump', d[113], 'tvl_ld', int.from_bytes(d[114:122], 'little'))
print('admin', b58e(d[122:154]), d[122:154].hex())
print('default_fee_bps', int.from_bytes(d[154:156], 'little'), 'paused', d[156])
print('pauser', d[157], b58e(d[158:190]) if d[157] else None)
print('unpauser', d[190], b58e(d[191:223]) if d[190] else None)

mint = b58e(d[17:49]); esc = b58e(d[49:81])
md, mowner, mslot = account(mint)
print('mint', mint, 'owner', mowner, 'len', len(md), 'slot', mslot)
ma = int.from_bytes(md[:4], 'little'); fa = int.from_bytes(md[46:50], 'little')
print('mint_authority', b58e(md[4:36]) if ma else None, 'supply', int.from_bytes(md[36:44], 'little'),
      'decimals', md[44], 'freeze_authority', b58e(md[50:82]) if fa else None)
off = 166
while off + 4 <= len(md):
    t = int.from_bytes(md[off:off+2], 'little'); l = int.from_bytes(md[off+2:off+4], 'little')
    if t == 0 and l == 0: break
    print('extension', t, 'len', l, md[off+4:off+4+l].hex()[:120])
    off += 4 + l

ed, eowner, eslot = account(esc)
print('escrow', esc, 'owner', eowner, 'len', len(ed), 'slot', eslot)
print('escrow_mint', b58e(ed[:32]), 'escrow_owner', b58e(ed[32:64]), 'amount', int.from_bytes(ed[64:72], 'little'),
      'delegate_option', int.from_bytes(ed[72:76], 'little'), 'state', ed[108])

prog = owner
pd, powner, pslot = account(prog)
print('program', prog, 'owner', powner, 'len', len(pd), 'slot', pslot, 'state', int.from_bytes(pd[:4], 'little'))
pdata = b58e(pd[4:36])
print('programdata', pdata)
pdd, _, pdslot = account(pdata)
print('programdata account exists', pdd is not None, 'slot', pdslot)
if pdd is not None:
    opt = int.from_bytes(pdd[4:12], 'little')
    print('programdata state', int.from_bytes(pdd[:4], 'little'), 'upgrade authority option', opt,
          'authority', b58e(pdd[12:44]) if opt else None)

# PeerConfig for remote eid 30101: seeds ["Peer", store, 30101 big-endian]
pda, bump = find_pda([b'Peer', store_b, (30101).to_bytes(4, 'big')], b58d(prog))
print('peerconfig eid 30101', pda, 'bump', bump)
cd, cowner, cslot = account(pda)
print('peerconfig slot', cslot, 'len', len(cd), 'disc', cd[:8].hex())
print('peer_address', cd[8:40].hex())
# EnforcedOptions: two Vec<u8> (u32 length + bytes), then Option<RateLimiter> x2, Option<u16> fee, bump
i = 40
for name in ('send', 'send_and_call'):
    n = int.from_bytes(cd[i:i+4], 'little'); i += 4
    print('enforced', name, n, cd[i:i+n].hex()); i += n
out_opt = cd[i]; i += 1
print('outbound_rate_limiter option', out_opt)
if out_opt: i += 32
in_opt = cd[i]; i += 1
print('inbound_rate_limiter option', in_opt)
if in_opt: i += 32
fee_opt = cd[i]; i += 1
print('fee_bps option', fee_opt, int.from_bytes(cd[i:i+2], 'little') if fee_opt else None); i += 2 if fee_opt else 0
print('peerconfig bump', cd[i])

# the last transaction that touched the programdata account: the Close
sigs = rpc('getSignaturesForAddress', [pdata, {'limit': 5}])
print('programdata signatures', json.dumps(sigs))
if sigs:
    tx = rpc('getTransaction', [sigs[0]['signature'], {'encoding': 'json', 'maxSupportedTransactionVersion': 0}])
    print('last programdata tx', sigs[0]['signature'], 'slot', tx.get('slot'), 'blockTime', tx.get('blockTime'), 'err', tx['meta'].get('err'))
    print('logs', tx['meta'].get('logMessages'))
    print('preBalances', tx['meta'].get('preBalances'), 'postBalances', tx['meta'].get('postBalances'))
