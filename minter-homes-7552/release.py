"""The home side of the lockboxes of #7552, at each chain's latest block.

EVM (LISTA, GLV, gBLUE, Mellow, two Yield.xyz shares): call the lockbox as that chain's LayerZero endpoint does when a message
from Ethereum arrives (eth_call, nothing is sent): origin eid 30101, sender the Ethereum token, a packed
(bytes32 to, uint64 amountSD) message for everything it locks. Controls: one unit more, another sender, a caller
that is not the endpoint.

Solana (AINTI): the OFT store (type 1 locks), whether it is paused, its escrow's balance, and the peer
account it keeps for Ethereum (seeds "Peer", store, 30101): the sender it accepts and its inbound rate limit.

Run: uv run -q --with eth-abi --with eth-utils --with pycryptodome --with base58 --with solders python -I release.py rpcs.json
"""
import base64, json, sys, time, urllib.request
import base58
from eth_abi import encode
from eth_utils import keccak
from solders.pubkey import Pubkey

U = json.load(open(sys.argv[1]))
X = '0x00000000000000000000000000000000c7379001'


def rpc(u, m, p):
    for i in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': m, 'params': p}).encode(),
                                                                           {'content-type': 'application/json', 'user-agent': 'Mozilla/5.0'}), timeout=30))
        except Exception as e:
            er = str(e); time.sleep(2)
    return {'error': er}


def split(t):
    out, d, c = [], 0, ''
    for ch in t:
        if ch == ',' and d == 0:
            out.append(c); c = ''; continue
        d += (ch == '(') - (ch == ')'); c += ch
    if c: out.append(c)
    return out


def cd(s, *v):
    return '0x' + (keccak(text=s)[:4] + encode(split(s[s.index('(') + 1:-1]), list(v))).hex()


EVM = [('listaoftv2-11632069', '0x11632069f202b06d5ff56aeb4aabd0662dd1933b', '30102', '0x90cb458b2d030c07664384790f2e232a4411df56'),
       ('glvtoken-oft-3c218941', '0x3c21894169d669c5f0767c1289e71ec8d6132c0f', '30110', '0x27ef981e6fcb274a6c5c75983725d265fd3dcdac'),
       ('gblueshareoft-afd518bf', '0xafd518bfe1d7e48e6dfc2eb0f967eba396a83711', '30324', '0xb4d54770a3b842f446cdcd34ae3c91bac9935a3a'),
       ('mellowoft-e42215bd', '0xe42215bd71e190b3864267569c2f66077260eae4', '30388', '0x28ecbdbf7aa257a42d786409c7a27b9ce92aa1ff'),
       ('yieldxyzshareoft-4213afaa', '0x4213afaacfb40ede65cf40cf87d22f7a9a6c8ebd', '30184', '0x66f5498d2fb0fe63867bf4f6345fe82c8e4fbbf5'),
       ('yieldxyzshareoft-774cb773', '0x774cb77327debf573dc06c312bd1faa4cf1e3496', '30184', '0x774cb77327debf573dc06c312bd1faa4cf1e3496')]
for w, eth, e, h in EVM:
    u = U[e]; b = hex(int(rpc(u, 'eth_blockNumber', [])['result'], 16) - 20)  # a settled block
    c = lambda to, d, fr=None: rpc(u, 'eth_call', [dict(to=to, data=d, **({'from': fr} if fr else {})), b])
    ad = lambda r: '0x' + r['result'][-40:]
    ep = ad(c(h, cd('endpoint()'))); t = ad(c(h, cd('token()')))
    bal = int(c(t, cd('balanceOf(address)', h))['result'], 16); dec = int(c(t, cd('decimals()'))['result'], 16)
    sd = int(c(h, cd('sharedDecimals()'))['result'], 16); cap = bal // 10 ** (dec - sd)
    pb = c(h, cd('peers(uint32)', 30101)).get('result'); ow = ad(c(h, cd('owner()')))

    def rel(x, fr=ep, snd=eth):
        return c(h, cd('lzReceive((uint32,bytes32,uint64),bytes32,bytes,address,bytes)', (30101, bytes.fromhex(snd[2:].rjust(64, '0')), 10 ** 6), b'\1' * 32,
                       bytes.fromhex(X[2:].rjust(64, '0')) + x.to_bytes(8, 'big'), X, b''), fr)
    s = lambda r: 'PAID' if 'result' in r else 'refused ' + str((r.get('error') or {}).get('data', r.get('error')))[:10]
    print(w, e, 'block', int(b, 16), 'lockbox', h, 'token', t, 'locked', bal / 10 ** dec, 'peer for Ethereum', pb and pb[-40:] == eth[2:], 'owner', ow,
          '| all it locks:', s(rel(cap)), '| one unit more:', s(rel(cap + 1)), '| another sender:', s(rel(cap, snd=X)), '| not the endpoint:', s(rel(cap, fr=X)), flush=True)

SOL = [('ainti-686c5961', '0x686c5961370db7f14f57f5a430e05deae64df504', 'C9JR68Wsmvs8pANwwTBv52K4iAWKb38WgCpjqozokj5f')]
u = U['30168']
for w, eth, st in SOL:
    a = rpc(u, 'getAccountInfo', [st, {'encoding': 'base64'}])['result']
    prog = a['value']['owner']; d = base64.b64decode(a['value']['data'][0]); slot = a['context']['slot']
    esc = base58.b58encode(d[49:81]).decode(); admin = base58.b58encode(d[122:154]).decode(); paused = d[156]
    eb = rpc(u, 'getTokenAccountBalance', [esc])['result']['value']['uiAmountString']
    pda, _ = Pubkey.find_program_address([b'Peer', bytes(Pubkey.from_string(st)), (30101).to_bytes(4, 'big')], Pubkey.from_string(prog))
    p = rpc(u, 'getAccountInfo', [str(pda), {'encoding': 'base64'}])['result']['value']
    pd = base64.b64decode(p['data'][0]); peer = '0x' + pd[8:40].hex()
    i = 40
    for _ in range(2):  # enforced options: send, send_and_call
        n = int.from_bytes(pd[i:i + 4], 'little'); i += 4 + n
    lim = []
    for _ in range(2):  # outbound, inbound rate limiters: Option<{capacity, tokens, refill_per_second, last_refill_time}>
        if pd[i] == 1:
            lim.append(tuple(int.from_bytes(pd[i + 1 + 8 * k:i + 9 + 8 * k], 'little') for k in range(4))); i += 33
        else:
            lim.append(None); i += 1
    print(w, 'Solana slot', slot, 'store', st, 'type', d[8], 'paused', paused, 'admin', admin, 'escrow', esc, 'holds', eb,
          '| peer account', str(pda), 'accepts', peer, 'the Ethereum token' if peer[-40:] == eth[2:] else 'ANOTHER', '| outbound limit', lim[0], 'inbound limit', lim[1], flush=True)
