import json, urllib.request
from Crypto.Hash import keccak
from eth_abi import encode
U="http://127.0.0.1:8545"; B=hex(26740000); X='0x9999999999999999999999999999999999999999'
def sel(s):
    d=0
    for j in range(s.index('('), len(s)):
        d+=(s[j]=='(')-(s[j]==')')
        if d==0:
            k=keccak.new(digest_bits=256); k.update(s[:j+1].encode()); return k.digest()[:4]
def k256(b):
    k=keccak.new(digest_bits=256); k.update(b); return k.digest()
def rpc(m,p):
    return json.loads(urllib.request.urlopen(urllib.request.Request(U,json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode(),{"content-type":"application/json"}),timeout=60).read())
def call(to,data,ov=None,fr=X,val=0):
    o={'to':to,'from':fr,'data':data,'value':hex(val)}
    r=rpc('eth_call',[o,B]+([ov] if ov else []))
    return r.get('result'), r.get('error')
def cd(sig,*args,types=None):
    return '0x'+(sel(sig)+encode(types or [],list(args))).hex()
TOK=json.load(open('/tmp/peers.json'))
jobs=[('whypeoft','whypeoft-d83e3d56',30367),('confluxoft','confluxoft-c1697720',30212),('contract-8a47e412','contract-8a47e412',30369),('cybrooft','cybrooft-d58826d2',30243),('earnausdoft','earnausdoft-a6916b65',30390),('modeoft','modeoft-084382d1',30260),('myoft-01b603be','myoft-01b603be',30333),('myoft-1e44f98c','myoft-1e44f98c',30333),('pumperoft','pumperoft-d86800d5',30396),('xdcoft','xdcoft-11a72d2a',30365),('xpintoken','xpintoken-139a3222',30102)]
for w,fid,eid in jobs:
    # app address from triage card
    import re
    txt=open(f'triage/{fid}-dvn-mint.md').read()
    a=re.search(r'address: "(0x[0-9a-f]{40})"',txt).group(1)
    peer='0x'+TOK[fid][str(eid)][2:]
    d=int(call(a,cd('decimals()(uint8)'))[0],16); sup=int(call(a,cd('totalSupply()(uint256)'))[0],16)
    slot=None
    bases=list(range(0,20))+[int('52c63247e1f47db19d5ce0460030c497f067ca4cebf71ba98eeadabe20bace00',16)]
    for base in bases:
        k='0x'+k256(encode(['address','uint256'],[X,base])).hex()
        r,er=call(a,cd('balanceOf(address)(uint256)',X,types=['address']),{a:{'stateDiff':{k:'0x'+f'{sup:064x}'}}})
        if r and int(r,16)==sup: slot=k; break
    if not slot:
        print(w,'no balance slot'); continue
    sh=10**(d-6) if d>6 else 1
    am=sup//sh*sh
    ov={a:{'stateDiff':{slot:'0x'+f'{sup:064x}'}},X:{'balance':hex(10**20)}}
    opt=bytes.fromhex('0003010011010000000000000000000000000003d090')
    sp=(eid,bytes.fromhex(peer[2:].rjust(64,'0')),am,0,opt,b'',b'')
    q,er=call(a,cd('quoteSend((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),bool)',sp,False,types=['(uint32,bytes32,uint256,uint256,bytes,bytes,bytes)','bool']),ov)
    if not q:
        print(w,eid,'quote refused',er); continue
    fee=int(q[2:66],16)
    r,er=call(a,cd('send((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),(uint256,uint256),address)',sp,(fee,0),X,types=['(uint32,bytes32,uint256,uint256,bytes,bytes,bytes)','(uint256,uint256)','address']),ov,val=fee)
    print(w,eid,'amount',am/10**d,'fee ETH',fee/1e18,'SENT' if r else ('refused '+str(er)[:120]),flush=True)
