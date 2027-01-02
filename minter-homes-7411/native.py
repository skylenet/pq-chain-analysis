# Native balances of the native-coin lockboxes, and the Solana OFT accounts of the tokens that have one.
import json, urllib.request, base64
def rpc(u, m, p, timeout=15):
    try:
        return json.loads(urllib.request.urlopen(urllib.request.Request(u, json.dumps({'jsonrpc':'2.0','id':1,'method':m,'params':p}).encode(), {'content-type':'application/json','user-agent':'Mozilla/5.0'}), timeout=timeout).read())
    except Exception as e:
        return {'error': str(e)[:100]}
NATIVE = {'conflux': ('https://evm.confluxrpc.com', '0x9895d81bb462a195b4922ed7de0e3acd007c32cb', 'confluxoft'),
          'rootstock': ('https://public-node.rsk.co', '0x5ca9fa3e15f0d6841a64e83722898b9a80df7a1e', 'myoft-1e44f98c'),
          'xdc': ('https://rpc.ankr.com/xdc', '0x147bffe7074a1b70080e6698542d0d41500a87c3', 'xdcoft')}
for c, (u, a, w) in NATIVE.items():
    b = rpc(u, 'eth_blockNumber', [])['result']
    print(c, w, a, 'block', int(b, 16), 'native wei', int(rpc(u, 'eth_getBalance', [a, b])['result'], 16))
AL = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
def b58(b):
    n = int.from_bytes(b, 'big'); s = ''
    while n: n, r = divmod(n, 58); s = AL[r] + s
    return '1' * (len(b) - len(b.lstrip(b'\0'))) + s
S = {'brs-00000062': '0x051efdea885ea3ab9e2947dbf52838452179819777d4ba6d00b2963f5eb999d1', 'earnausdoft-a6916b65': '0x3c05431b46ad415d99994fee4b9ae284ede125f57a05fdfd9c75428398713584',
     'myoft-01b603be': '0xdd7ee74ef7a712ab6e61d59644eaa5448f460da409aaaffcfa9894417e51af1e', 'myoft-020940df': '0x9d151a6f1c9ec267d6f437077f6f56e820fbdc111c797b9ff19fcddf14e06b31',
     'myoft-1e44f98c': '0x81f990563428345cbf2463569ab3cf0838a4a93d483ea059bf88583859a2e03f', 'xdcoft-11a72d2a': '0xec064cc1027164b839a398f68c6e1838d07fa874d323df7f84b9c6da56eba77d'}
U = 'https://api.mainnet-beta.solana.com'
for w, h in S.items():
    a = b58(bytes.fromhex(h[2:]))
    v = (rpc(U, 'getAccountInfo', [a, {'encoding': 'base64'}]).get('result') or {}).get('value')
    if not v: print('sol', w, a, 'no account'); continue
    d = base64.b64decode(v['data'][0]); mint = b58(d[17:49]); esc = b58(d[49:81]); t = d[8]
    s = rpc(U, 'getTokenSupply', [mint]); e = rpc(U, 'getTokenAccountBalance', [esc])
    print('sol', w, a, 'type', t, '(0 mints, 1 locks)', 'mint', mint, 'supply', ((s.get('result') or {}).get('value') or {}).get('uiAmountString'), 'escrow', ((e.get('result') or {}).get('value') or {}).get('uiAmountString'))
