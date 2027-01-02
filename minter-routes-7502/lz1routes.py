# Every LayerZero v1 chain id (101 to 459) with a trusted sender on each app, the verifiers ReceiveUln301 applies to it,
# each verifier's quorum, and the keys a forger needs (sum of quorums; a verifier with no quorum() counts as one).
# skylenet:T-01a2d566-8563-7652-be1b-e161ed8cd94c for #7502. Run: ETH_RPC_URL=<node> python3 lz1routes.py <app>...
import json,urllib.request,sys
from eth_abi import encode,decode
from eth_utils import keccak
U=__import__('os').environ['ETH_RPC_URL'];MC='0xca11bde05977b3631167028862be2a173976ca11';E1='0x66a71dcef29a0ffbdbe3c6a460a3b5bc225cd675'
BL=26740000
def rpc(m,p):
    r=json.load(urllib.request.urlopen(urllib.request.Request(U,json.dumps({'jsonrpc':'2.0','id':1,'method':m,'params':p}).encode(),{'content-type':'application/json'}),timeout=300))
    assert 'result' in r,r; return r['result']
def cd(s,ty=(),va=()): return keccak(text=s)[:4]+encode(list(ty),list(va))
def multi(c):
    d=cd('aggregate3((address,bool,bytes)[])',['(address,bool,bytes)[]'],[[(t,True,x) for t,x in c]])
    return decode(['(bool,bytes)[]'],bytes.fromhex(rpc('eth_call',[{'to':MC,'data':'0x'+d.hex()},hex(BL)])[2:]))[0]
A=lambda b:'0x'+b[-20:].hex()
Q={}
def q(d):
    if d not in Q:
        ok,x=multi([(d,cd('quorum()'))])[0]; Q[d]=int.from_bytes(x[:32],'big') if ok and len(x)>=32 else None
    return Q[d]
def who(y):
    if int(y,16)==0: return 'none'
    c=rpc('eth_getCode',[y,hex(BL)])
    if c=='0x': return 'plain key, nonce %d'%int(rpc('eth_getTransactionCount',[y,hex(BL)]),16)
    if c.startswith('0xef0100'): return 'delegated EOA'
    (ok,x),(o2,y2),(o3,o)=multi([(y,cd('getThreshold()')),(y,cd('getMinDelay()')),(y,cd('getOwners()'))])
    if ok and len(x)==32: return f'Safe {int.from_bytes(x,"big")} of {len(decode(["address[]"],o)[0]) if o3 else "?"}'
    return 'timelock' if o2 and len(y2)==32 else 'contract'
for a in sys.argv[1:]:
    v1=list(range(101,460));ps=multi([(a,cd('trustedRemoteLookup(uint16)',['uint16'],[e])) for e in v1])
    L=[(e,decode(['bytes'],x)[0].hex()) for e,(ok,x) in zip(v1,ps) if ok and len(x)>64 and int.from_bytes(x[32:64],'big')>0]
    (o1,lx),(o2,vx),(o3,ow),(o4,uac)=multi([(E1,cd('getReceiveLibraryAddress(address)',['address'],[a])),(E1,cd('getReceiveVersion(address)',['address'],[a])),(a,cd('owner()')),(E1,cd('uaConfigLookup(address)',['address'],[a]))])
    lib=A(lx);own=A(ow) if o3 else None
    print('##',a,'library',lib,'version',int.from_bytes(vx,'big'),'(the app pins its own)' if o4 and any(uac) else '(the endpoint default)','owner',own,who(own) if own else '',flush=True)
    for e,rem in L:
        ok,r=multi([(lib,cd('getUlnConfig(address,uint32)',['address','uint32'],[a,e]))])[0]
        if not ok: print('  ',e,rem,'getUlnConfig reverts',r.hex()[:80]);continue
        u=decode(['(uint64,uint8,uint8,uint8,address[],address[])'],r)[0]
        req=[(d,q(d)) for d in u[4]];opt=[(d,q(d)) for d in u[5]]
        k=sum((x or 1) for _,x in req)+sum(sorted((x or 1) for _,x in opt)[:u[3]])
        print('  ',e,'sender',rem[:40],'required',req,'optional',u[3],'of',opt,'keys',k,flush=True)
