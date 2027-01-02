# Calls each home lockbox as its chain's LayerZero endpoint does on a message from Ethereum (eth_call, nothing sent).
# Message: OFTMsgCodec packed (bytes32 to, uint64 amountSD). Origin: srcEid 30101, sender = the Ethereum token.
import json, urllib.request
from Crypto.Hash import keccak
from eth_abi import encode
def sel(s):
    d = 0
    for j in range(s.index('('), len(s)):
        d += (s[j] == '(') - (s[j] == ')')
        if d == 0:
            k = keccak.new(digest_bits=256); k.update(s[:j+1].encode()); return k.digest()[:4]
def rpc(u, m, p, timeout=20):
    try:
        return json.loads(urllib.request.urlopen(urllib.request.Request(u, json.dumps({'jsonrpc':'2.0','id':1,'method':m,'params':p}).encode(), {'content-type':'application/json','user-agent':'Mozilla/5.0'}), timeout=timeout).read())
    except Exception as e:
        return {'error': str(e)[:100]}
def call(u, to, sig, args, types, fr, block):
    data = '0x' + (sel(sig) + encode(types, args)).hex()
    r = rpc(u, 'eth_call', [{'to': to, 'from': fr, 'data': data}, block])
    return r.get('result'), r.get('error')
def ad(x): return '0x' + x[-40:] if x and len(x) >= 66 else None
def num(x): return int(x, 16) if x and x != '0x' else None
X = '0x00000000000000000000000000000000c7379001'
def msg(to, amt): return bytes.fromhex(to[2:].rjust(64, '0')) + amt.to_bytes(8, 'big')
JOBS = [
 ('whypeoft-d83e3d56', 'hyperliquid', 'https://rpc.hyperliquid.xyz/evm', '0x2b7e48511ea616101834f09945c11f7d78d9136d', '0xd83e3d560ba6f05094d9d8b3eb8aaea571d1864e'),
 ('confluxoft-c1697720', 'conflux', 'https://evm.confluxrpc.com', '0x9895d81bb462a195b4922ed7de0e3acd007c32cb', '0xc16977205c53cd854136031bd2128f75d6ff63c9'),
 ('contract-8a47e412', 'nibiru', 'https://evm-rpc.nibiru.fi', '0x4df4efa0a3707b6cc964f62042e8a303a0376f54', '0x8a47e412a865198b9d5f10ff2e54f788f1696195'),
 ('cybrooft-d58826d2', 'blast', 'https://blast.api.pocket.network', '0x7bb6cac7e47e8149c4ef62b759ee8b2e56c0304f', '0xd58826d2c0babf1a60d8b508160b52e9c19aff07'),
 ('earnausdoft-a6916b65', 'monad', 'https://rpc.monad.xyz', '0x9549fa3df579cca9f3e328695382675f7f1f0f34', '0xa6916b65c5e3fedf46c0a2f59bff776e872c8992'),
 ('modeoft-084382d1', 'mode', 'https://mainnet.mode.network', '0x6b7b1574bf0c612dd655144b8b39f50476bd4dea', '0x084382d1cc4f4dfd1769b1cc1ac2a9b1f8365e90'),
 ('myoft-01b603be', 'rootstock', 'https://public-node.rsk.co', '0x9156935cd0c26ea9f50bef255f62bc88f94765a2', '0x01b603be3d545f096015741e6503440282bf45fb'),
 ('myoft-1e44f98c', 'rootstock', 'https://public-node.rsk.co', '0x5ca9fa3e15f0d6841a64e83722898b9a80df7a1e', '0x1e44f98cc78d505a61f63b26d13b116cf51dbb87'),
 ('pumperoft-d86800d5', 'stable', 'https://rpc.stable.xyz', '0xea74b261017269a6f9a68f96aced19739c41a06a', '0xd86800d5b021f5d79350c2f742bbb1ecc010bf82'),
 ('xdcoft-11a72d2a', 'xdc', 'https://rpc.ankr.com/xdc', '0x147bffe7074a1b70080e6698542d0d41500a87c3', '0x11a72d2a88468c09f1bb63fc729d8649e84275a9'),
 ('xpintoken-139a3222', 'bsc', 'https://bsc-rpc.publicnode.com', '0x31ad5113527b25de31a4c95355d1d49e312be911', '0x139a3222df78494c9a9bcb732f9161d1bf890993'),
]
for w, ch, u, h, eth in JOBS:
    b = rpc(u, 'eth_blockNumber', [])['result']
    t, _ = call(u, h, 'token()(address)', (), [], h, b); T = ad(t) if t else None
    nat = (T is None or T == '0x' + '0' * 40)
    sd_r, _ = call(u, h, 'sharedDecimals()(uint8)', (), [], h, b); sd = num(sd_r) if sd_r else 6
    ep_r, _ = call(u, h, 'endpoint()(address)', (), [], h, b); EP = ad(ep_r) or '0x1a44076050125825900e736c501f859c50fe728c'
    if nat:
        bal = num(rpc(u, 'eth_getBalance', [h, b])['result']); dec = 18
    else:
        r, _ = call(u, T, 'decimals()(uint8)', (), [], h, b); dec = num(r) if r else 18
        r, _ = call(u, T, 'balanceOf(address)(uint256)', (h,), ['address'], h, b); bal = num(r)
    rate = 10 ** (dec - sd); cap = bal // rate
    def rel(amt, fr=None, snd=eth):
        m = msg(X, amt)
        return call(u, h, 'lzReceive((uint32,bytes32,uint64),bytes32,bytes,address,bytes)', ((30101, bytes.fromhex((snd or eth)[2:].rjust(64, '0')), 10 ** 6), b'\x01' * 32, m, X, b''), ['(uint32,bytes32,uint64)','bytes32','bytes','address','bytes'], fr or EP, b)
    def s(r):
        if r[0] is not None: return 'PAID'
        e = r[1]
        if isinstance(e, dict): return 'refused: ' + str(e.get('message') or e)[:80] + ' ' + str(e.get('data') or '')[:10]
        return 'refused: ' + str(e)[:90]
    print(json.dumps({'token': w, 'chain': ch, 'peer': h, 'block': int(b, 16), 'underlying': T, 'decimals': dec, 'shared': sd, 'locked': bal / 10 ** dec, 'all': s(rel(cap)), 'one_more': s(rel(cap + 1)), 'other_sender': s(rel(cap, snd=X)), 'not_endpoint': s(rel(cap, fr=X))}), flush=True)
