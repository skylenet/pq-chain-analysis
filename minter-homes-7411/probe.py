import json, urllib.request, time, sys
from Crypto.Hash import keccak
from eth_abi import encode, decode
M=json.load(open('/tmp/lzm.json')); P=json.load(open('/tmp/peers.json'))
R={}
for k,v in M.items():
    for d in v.get('deployments') or []:
        if str(d.get('version'))=='2' and d.get('eid'):
            R[int(d['eid'])]=(v.get('chainDetails',{}).get('chainName') or k,[r['url'] for r in v.get('rpcs') or [] if r.get('url')])
PUB={30102:['https://bsc-rpc.publicnode.com'],30184:['https://base-rpc.publicnode.com'],30110:['https://arbitrum-one-rpc.publicnode.com'],30106:['https://avalanche-c-chain-rpc.publicnode.com'],30109:['https://polygon-bor-rpc.publicnode.com'],30111:['https://optimism-rpc.publicnode.com'],30168:[],30214:['https://rpc.scroll.io'],30398:['https://mainnet.megaeth.com/rpc'],30370:['https://rpc.plume.org'],30367:['https://rpc.hyperliquid.xyz/evm'],30150:['https://public-en-kaia.net'],30212:['https://evm.confluxrpc.com'],30369:['https://evm-rpc.nibiru.fi'],30243:['https://rpc.blast.io'],30390:['https://rpc.monad.xyz'],30324:['https://api.mainnet.abs.xyz'],30260:['https://mainnet.mode.network'],30333:['https://public-node.rsk.co'],30332:['https://rpc.soniclabs.com'],30402:['https://governors.mainnet.redbelly.network'],30383:['https://rpc.plasma.to'],30153:['https://rpc.coredao.org'],30181:['https://rpc.mantle.xyz'],30314:['https://rpc.bitlayer.org'],30396:['https://rpc.stable.xyz'],30365:['https://rpc.xdc.org']}
def sel(s):
    d=0
    for j in range(s.index('('), len(s)):
        d+=(s[j]=='(')-(s[j]==')')
        if d==0:
            k=keccak.new(digest_bits=256); k.update(s[:j+1].encode()); return k.digest()[:4]
def rpc(u,m,p,timeout=15):
    try:
        return json.loads(urllib.request.urlopen(urllib.request.Request(u,json.dumps({'jsonrpc':'2.0','id':1,'method':m,'params':p}).encode(),{'content-type':'application/json','user-agent':'Mozilla/5.0'}),timeout=timeout).read())
    except Exception as e:
        return {'error':str(e)[:80]}
urls={}
def chain_url(e):
    if e in urls: return urls[e]
    cands=PUB.get(e,[]) + (R.get(e,('?',[]))[1] if e in R else [])
    for u in cands:
        r=rpc(u,'eth_blockNumber',[],8)
        if 'result' in r: urls[e]=u; return u
    urls[e]=None; return None
def call(u,to,sig,args=(),types=None,raw=None,block='latest'):
    data=raw if raw else '0x'+(sel(sig)+encode(types or [],list(args))).hex()
    r=rpc(u,'eth_call',[{'to':to,'data':data},block])
    return r.get('result'), r.get('error')
def ad(x): return '0x'+x[-40:] if x and len(x)>=66 else None
def num(x): return int(x,16) if x and x!='0x' else None
out={}
for cid,peers in P.items():
    out[cid]={}
    for e_s,p in peers.items():
        e=int(e_s); hx=p[2:]
        if hx=='0'*64: continue
        if not hx.startswith('0'*24):
            out[cid][e_s]={'chain':R.get(e,('?',))[0],'non_evm':'0x'+hx}
            print(cid,e,R.get(e,('?',))[0],'NON-EVM','0x'+hx,flush=True); continue
        a='0x'+hx[24:]; u=chain_url(e)
        if not u:
            out[cid][e_s]={'chain':R.get(e,('?',))[0],'addr':a,'no_rpc':True}
            print(cid,e,R.get(e,('?',))[0],a,'NO RPC',flush=True); continue
        blk=rpc(u,'eth_blockNumber',[])['result']
        code=rpc(u,'eth_getCode',[a,blk]).get('result') or '0x'
        d={'chain':R.get(e,('?',))[0],'addr':a,'block':int(blk,16),'code_bytes':(len(code)-2)//2}
        t,er=call(u,a,'token()(address)',block=blk); d['token']=ad(t) if t else None
        r,er=call(u,a,'endpoint()(address)',block=blk); d['endpoint']=ad(r) if r else None
        r,er=call(u,a,'symbol()(string)',block=blk)
        try: d['symbol']=decode(['string'],bytes.fromhex(r[2:]))[0] if r else None
        except Exception: d['symbol']=None
        r,er=call(u,a,'owner()(address)',block=blk); d['owner']=ad(r) if r else None
        r,er=call(u,a,'peers(uint32)(bytes32)',[30101],['uint32'],block=blk); d['peer_back']=('0x'+r[-40:]) if r and len(r)>=66 else None
        r,er=call(u,a,'totalSupply()(uint256)',block=blk); d['supply']=num(r) if r else None
        T=d['token']
        if T:
            r,er=call(u,T,'balanceOf(address)(uint256)',[a],['address'],block=blk); d['locked']=num(r) if r else None
            r,er=call(u,T,'symbol()(string)',block=blk)
            try: d['tsymbol']=decode(['string'],bytes.fromhex(r[2:]))[0] if r else None
            except Exception: d['tsymbol']=None
            r,er=call(u,T,'decimals()(uint8)',block=blk); d['tdec']=num(r) if r else None
            r,er=call(u,T,'totalSupply()(uint256)',block=blk); d['tsupply']=num(r) if r else None
            r,er=call(u,T,'owner()(address)',block=blk); d['towner']=ad(r) if r else None
        else:
            r,er=call(u,a,'balanceOf(address)(uint256)',[a],['address'],block=blk); d['self_bal']=num(r) if r else None
            r,er=call(u,a,'decimals()(uint8)',block=blk); d['dec']=num(r) if r else None
            r,er=call(u,a,'sharedDecimals()(uint8)',block=blk); d['sdec']=num(r) if r else None
        out[cid][e_s]=d
        print(cid,e,d['chain'],a,'code',d['code_bytes'],'token',d.get('token'),'sym',d.get('symbol'),'tsym',d.get('tsymbol'),'locked',d.get('locked'),'supply',d.get('supply'),'tsupply',d.get('tsupply'),'owner',d.get('owner'),'peer_back',d.get('peer_back'),flush=True)
json.dump(out,open('/tmp/probe.json','w'),indent=1)
