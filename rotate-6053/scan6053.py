"""#6046: for each fixed/ PQ-17 rotate card, run the replacing call at the card's block from the holder and from a stranger.
One request at a time; one JSON line per card in OUT; a restart skips the cards already there."""
import json,sys,re,os,time,gzip,yaml,threading,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
from eth_utils import keccak
from eth_abi import encode
OUT=sys.argv[1]; IDS=sys.argv[2] if len(sys.argv)>2 else None; ELOCK=threading.Lock()
U='http://127.0.0.1:8645'; FX='/tmp/wt6053/fixed/'; SRC='/tmp/rotsrc/'; os.makedirs(SRC,exist_ok=True)
NEW='0x'+'5a'*19+'11'; ST='0x'+'77'*19+'13'; KEY=os.environ.get('ETHERSCAN_API_KEY','')
DEAD={'0x'+'0'*40,'0x'+'0'*36+'dead','0x'+'0'*39+'1','0x'+'dead'*10}
def post(url,body):
    r=urllib.request.Request(url,json.dumps(body).encode(),{'Content-Type':'application/json'}); return json.load(urllib.request.urlopen(r,timeout=60))
class Down(Exception): pass
def rpc(m,p):
    for k in range(6):
        try: x=post(U,dict(jsonrpc='2.0',id=1,method=m,params=p))
        except Exception as e: time.sleep(3*(k+1)); continue
        if 'result' in x: return x
        ms=str(x.get('error',{}).get('message','')); 
        if 'revert' in ms.lower() or x['error'].get('data') or re.search('invalid opcode|out of gas|stack|jump|gas required|INVALID',ms,re.I): return x
        time.sleep(2*(k+1))
    raise Down(m)
sel=lambda s:'0x'+keccak(text=s)[:4].hex()
def call(to,d,f,b):
    x=rpc('eth_call',[{'to':to,'data':d,'from':f},hex(b)])
    if 'result' in x: return ('ok',x['result'])
    e=x['error']; return ('rev',str(e.get('data') or '')+'|'+e.get('message','')[:90])

# --- many calls in one eth_call: P runs a list of calls; F, put at a holder's address, forwards one call as that holder and undoes it
def asm(src):
    OPS=dict(STOP=0,ADD=1,SUB=3,LT=0x10,ISZERO=0x15,SHR=0x1c,CALLDATALOAD=0x35,CALLDATASIZE=0x36,CALLDATACOPY=0x37,EXTCODESIZE=0x3b,EXTCODECOPY=0x3c,RETURNDATASIZE=0x3d,RETURNDATACOPY=0x3e,MLOAD=0x51,MSTORE=0x52,MSTORE8=0x53,SLOAD=0x54,JUMP=0x56,JUMPI=0x57,GAS=0x5a,JUMPDEST=0x5b,DUP1=0x80,DUP3=0x82,CALL=0xf1,RETURN=0xf3,REVERT=0xfd)
    out=b'';lab={};fix=[]
    for w in src.split():
        if w[0]=='@': lab[w[1:]]=len(out); out+=b'\x5b'
        elif w[0]==':': fix.append((len(out)+1,w[1:])); out+=b'\x61\0\0'
        elif w in OPS: out+=bytes([OPS[w]])
        else:
            n=int(w,0); b=n.to_bytes(max(1,(n.bit_length()+7)//8),'big'); out+=bytes([0x5f+len(b)])+b
    out=bytearray(out)
    for p,l in fix: out[p:p+2]=lab[l].to_bytes(2,'big')
    return '0x'+bytes(out).hex()
P_=asm("""0x10000 0x20 MSTORE @L CALLDATASIZE 0 MLOAD LT ISZERO :END JUMPI
 0 MLOAD 20 ADD CALLDATALOAD 224 SHR 0x40 MSTORE 0x40 MLOAD 0 MLOAD 24 ADD 0x100 CALLDATACOPY
 0 0 0x40 MLOAD 0x100 0 0 MLOAD CALLDATALOAD 96 SHR 5000000 CALL 0x20 MLOAD MSTORE8
 RETURNDATASIZE 0x60 MSTORE RETURNDATASIZE 1024 LT ISZERO :K JUMPI 1024 0x60 MSTORE @K
 0x60 MLOAD 0x20 MLOAD 1 ADD MSTORE 0x60 MLOAD 0 0x20 MLOAD 33 ADD RETURNDATACOPY
 0x60 MLOAD 33 ADD 0x20 MLOAD ADD 0x20 MSTORE 0x40 MLOAD 24 ADD 0 MLOAD ADD 0 MSTORE :L JUMP
 @END 0x10000 0x20 MLOAD SUB 0x10000 RETURN""")
F_=asm("""20 CALLDATASIZE SUB DUP1 20 0 CALLDATACOPY 0 0 DUP3 0 0 0 CALLDATALOAD 96 SHR GAS CALL 0 MSTORE8
 RETURNDATASIZE 0 1 RETURNDATACOPY RETURNDATASIZE 1 ADD 0 REVERT""")
Q_=asm("0 CALLDATALOAD 96 SHR DUP1 EXTCODESIZE 0 MSTORE 32 0 32 DUP3 EXTCODECOPY 64 0 RETURN".replace("DUP3","DUP4")) if 0 else '0x5f3560601c803b5f5260205f6020833c60405ff3'
SL=list(range(16))+[51,101,151,201]
S_=asm(' '.join(f'{x} SLOAD {32*i} MSTORE' for i,x in enumerate(SL))+f' {32*len(SL)} 0 RETURN')
PA,QA='0x'+'70'*19+'01','0x'+'70'*19+'02'
def multi(items,ov,b):
    """items: (to,hexdata); returns [(success,bytes)]"""
    out=[]; pend=[items]
    while pend:
        it=pend.pop(0)
        if not it: continue
        d=''.join(t[2:].rjust(40,'0')+f'{(len(x)-2)//2:08x}'+x[2:] for t,x in it)
        x=rpc('eth_call',[{'to':PA,'data':'0x'+d,'from':'0x'+'70'*19+'03','gas':'0x1dcd6500'},hex(b),{PA:{'code':P_},QA:{'code':Q_},**ov}])
        r=bytes.fromhex(x.get('result','0x')[2:]); o=0; got=[]
        while o<len(r):
            n=int.from_bytes(r[o+1:o+33],'big'); got.append((r[o],r[o+33:o+33+n])); o+=33+n
        if len(got)!=len(it):
            if len(it)==1: out.append((0,b'')); continue
            h=len(it)//2; pend[:0]=[it[:h],it[h:]]; continue
        out+=got
    return out
def web(url):
    for k in range(8):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'curl/8'}),timeout=40))
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            time.sleep(5*(k+1))
        except Exception: time.sleep(5*(k+1))
    raise Down('web')
ES=lambda q:f'https://api.routescan.io/v2/network/mainnet/evm/1/etherscan/api?{q}'
def es(q):
    for k in range(5):
        with ELOCK: x=web(ES(q)); time.sleep(0.35)
        if x is None: return None
        if isinstance(x.get('result'),str) and re.search('rate limit|invalid api',x['result'],re.I): time.sleep(2*(k+1)); continue
        return x.get('result')
    raise Down('etherscan')
def src(a):
    p=SRC+a+'.gz'
    if os.path.exists(p): return json.load(gzip.open(p))
    q='/tmp/s6053/src/'+a+'.json'
    if os.path.exists(q):
        try:
            j=json.load(open(q))
            if j.get('sources'):
                d=dict(s={k:v.get('content','') for k,v in j['sources'].items()},abi=j.get('abi') or []); json.dump(d,gzip.open(p,'wt')); return d
            if 'rs' in j and j['rs'] and isinstance(j['rs'].get('result'),list) and j['rs']['result']:
                x=j['rs']['result'][0]; s_=x.get('SourceCode') or ''
                if s_.startswith('{{'): s_=s_[1:-1]
                try: S=json.loads(s_); S=S.get('sources',S); S={k:v['content'] for k,v in S.items()}
                except Exception: S={'a.sol':s_} if s_ else {}
                try: abi=json.loads(x.get('ABI','[]'))
                except Exception: abi=[]
                d=dict(s=S,abi=abi); json.dump(d,gzip.open(p,'wt')); return d
        except Exception: pass
    d=web(f'https://sourcify.dev/server/v2/contract/1/{a}?fields=sources,abi')
    if d and d.get('sources'): d=dict(s={k:v['content'] for k,v in d['sources'].items()},abi=d.get('abi') or [])
    else:
        r=es(f'module=contract&action=getsourcecode&address={a}'); x=r[0] if isinstance(r,list) and r else {}
        s=x.get('SourceCode') or ''
        if s.startswith('{{'): s=s[1:-1]
        try: S=json.loads(s); S=S.get('sources',S); S={k:v['content'] for k,v in S.items()}
        except Exception: S={'a.sol':s} if s else {}
        try: abi=json.loads(x.get('ABI','[]'))
        except Exception: abi=[]
        d=dict(s=S,abi=abi)
    json.dump(d,gzip.open(p,'wt')); return d
def strip(t): return re.sub(r'/\*.*?\*/|//[^\n]*','',t,flags=re.S)
def funcs(T,kind='function'):
    F={}
    for m in re.finditer(rf'\b{kind}\s+(\w+)\s*',T):
        i=m.end(); j=i; 
        while j<len(T) and T[j] not in '{;': j+=1
        if j>=len(T) or T[j]==';': continue
        d=0;k=j
        while k<len(T):
            d+=(T[k]=='{')-(T[k]=='}'); k+=1
            if d==0: break
        F.setdefault(m[1],[]).append((T[i:j],T[j:k]))
    return F
def expand(name,F,M,depth=3):
    seen=set(); out=[]
    def go(n,d):
        if n in seen or d<0: return
        seen.add(n)
        for h,b in F.get(n,[])+M.get(n,[]):
            out.append(h+b); 
            for w in set(re.findall(r'\b([a-zA-Z_]\w*)\b',h+b)):
                if (w in F and re.search(rf'\b{w}\s*\(',h+b)) or w in M: go(w,d-1)
    go(name,depth); return '\n'.join(out)
SIG=re.compile(r'ecrecover|\brecover(Signer|Address|Calldata)?\b|tryRecover|isValidSignature|SignatureChecker|check\w*Signature|verif\w*(Sig|Proof|Message|Signer)|validate\w*Sig|\b_?verify\w*\s*\(',re.I)
SELF=re.compile(r'(msg\.sender|_msgSender\(\))\s*[!=]=\s*(address\(this\)|this\b)|address\(this\)\s*[!=]=\s*msg\.sender|onlySelf|onlyWallet\b|onlyThis|onlyByWallet')
def ty(i):
    t=i['type']
    return '('+','.join(ty(c) for c in i['components'])+')'+t[5:] if t.startswith('tuple') else t
def val(i,v,role):
    t=i['type']
    if t.endswith(']'):
        n=re.search(r'\[(\d*)\]$',t)[1]; e=dict(i,type=t[:t.rindex('[')]); return [val(e,v,role) for _ in range(int(n) if n else v['len'])]
    if t.startswith('tuple'): return [val(c,v,role) for c in i['components']]
    if t=='address': return v.get('addr',NEW)
    if t=='bool': return v['b']
    if 'int' in t: return v['n']
    if t=='string': return 'x'
    if t=='bytes': return b''
    if t=='bytes32' and role is not None: return role
    return b'\x11'*int(t[5:] or 1) if v['n'] else b'\0'*int(t[5:])
KQ=lambda a:[(QA,'0x'+a[2:]),(a,sel('getThreshold()')),(a,sel('getOwners()')),(a,sel('getMinDelay()')),(a,sel('delay()')),(a,sel('votingDelay()'))]
def kind(a,r):
    if a in DEAD: return 'dead'
    L=int.from_bytes(r[0][1][:32],'big'); c=r[0][1][32:]
    if L==0: return 'eoa'
    if L==23 and c.startswith(b'\xef\x01\0'): return '7702'
    w=lambda x:int.from_bytes(x[1][:32],'big') if x[0] and len(x[1])>=32 else 0
    if w(r[1]) and r[2][0] and len(r[2][1])>=96: return f'safe {w(r[1])}/{int.from_bytes(r[2][1][32:64],"big")}'
    for i,n in((3,'timelock'),(4,'timelock'),(5,'governor')):
        if r[i][0] and len(r[i][1])==32: return f'{n} {w(r[i])}s'
    return f'contract {L}'
SK=re.compile(r'\b(new|add|set|update|change|replace|rotate|transfer|grant|register|configure|enable|install|propose|force|init|reset|assign|modify|edit|toggle|approve|authorize|allow|white|remove|revoke|accept|nominate|switch|manage|swap)',re.I)

GET=['owner()','admin()','getOwner()','governance()','governor()','operator()','manager()','controller()','authority()','gov()','timelock()','multisig()','treasury()','deployer()','dao()','getAdmin()','contractOwner()','_owner()']
def adr(r): return '0x'+r[1][12:32].hex() if r[0] and len(r[1])==32 and not any(r[1][:12]) and any(r[1]) else None
def one(p):
    t=open(FX+p['id']+'.md').read(); h=yaml.safe_load(t.split('\n---\n')[0][4:]); A=p['a']; B=p['block']; c=h['contract']; act=h.get('action') or ''; ck=h.get('checks') or []
    R=dict(id=p['id'],a=A,block=B,code=c.get('code'),action=act); body=t.split('\n---\n',1)[1]
    impl=(c.get('proxy_of') or A).lower()
    signers={str(x.get('code')).lower() for x in ck if x.get('code') and x.get('is') in('empty','delegation')}
    D=None; exp={}; T=''; roles=[]; sg=[]
    names=re.findall(r'\b([a-zA-Z_]\w*)\b',act)
    for x in ck:
        for m in re.finditer(r'function\s+(\w+)',str(x.get('has') or '')): names.append(m[1])
        if x.get('fn') and x.get('selector'): names.append(x['fn'].split('(')[0])
    names+=re.findall(r'\b([a-z_]+[A-Z]\w*)\b',body); names=list(dict.fromkeys(names))
    IN=lambda n:re.search(rf'\b{n}\b',act)
    rn=[]
    SQ=list(dict.fromkeys(([impl,A] if c.get('code')=='verified' or c.get('proxy_of') else [])+[str(x['source']).lower() for x in ck if x.get('source')]))[:4]
    for q in SQ:
        D=yield ('src',q)
        if not D['s']: continue
        T=strip('\n'.join(D['s'].values())); F=funcs(T); M=funcs(T,'modifier'); ab={}
        for x in D['abi']:
            if x.get('type')=='function' and x.get('stateMutability') not in('view','pure') and not x.get('constant'): ab.setdefault(x['name'],[]).append(x)
        ch=[n for n in names if n in ab and SK.match(n)]
        cand=[n for n in names if n in ab and IN(n)] or [n for n in ch if any(re.search(rf'function\s+{n}\b',str(x.get('has') or '')) for x in ck)] or ch[:4]
        for n in cand:
            for x in ab[n]: sg.append((n,x['inputs']))
            exp[n]=expand(n,F,M)
        rn=[x['name']+'()' for x in D['abi'] if x.get('type')=='function' and not x['inputs'] and [o['type'] for o in x.get('outputs',[])]==['bytes32'] and re.search('ROLE|SIGNER|ADMIN',x['name'])][:12]
        if sg: break
    else: D=None; exp={}; rn=[]
    if not D:
        for x in ck:
            m=re.match(r'(\w+)\(([^()]*)\)',str(x.get('fn') or ''))
            if m and SK.match(m[1]) and not x.get('absent') and (IN(m[1]) or x.get('selector')): sg.append((m[1],[dict(type=y.strip()) for y in m[2].split(',') if y.strip()]))
        for n in names:
            if IN(n) and SK.match(n) and re.match('[a-zA-Z_]+[a-z][A-Z]',n) and n not in[s[0] for s in sg]:
                for q in(['address'],['address','bool'],['bytes32','address'],['address[]'],['address[]','uint256']): sg.append((n,[dict(type=y) for y in q]))
        sg=[s for s in sg if IN(s[0])] or sg
        x=yield ('rpc','eth_getCode',[impl,hex(B)]); code=x['result']
        sg=[s for s in sg if sel(f"{s[0]}({','.join(ty(i) for i in s[1])})")[2:].lstrip('0') in code]
    extra=[]
    def lit(t,v):
        v=v if not isinstance(v,str) else v.strip()
        if t.endswith(']'): return [lit(t[:t.rindex('[')],y) for y in (v if isinstance(v,list) else json.loads(v))]
        if t=='bool': return v in(True,'true','True')
        if 'int' in t: return int(str(v),0)
        if t=='string': return v
        if t.startswith('bytes'): return bytes.fromhex(str(v)[2:])
        return str(v).lower()
    for x in ck:
        if not(x.get('from') and x.get('call')) or x.get('override'): continue
        f=str(x.get('fn') or ''); d=str(x.get('data') or ''); tg=str(x['call']).lower()
        if not d.startswith('0x') and f:
            m=re.match(r'\w+\(([^()]*)\)',f)
            try: tt=[y.strip() for y in m[1].split(',') if y.strip()]; d=sel(m[0])+encode(tt,[lit(q,v) for q,v in zip(tt,x.get('args') or [])]).hex(); f=m[0]
            except Exception: continue
        if len(d)>=10 and d[:10] not in(sel('owner()'),): extra.append((f.split(')')[0]+')' if f else d[:10],d,tg))
    for q in re.findall(r'\b0x[0-9a-f]{8}\b',act):
        for tt in(['address'],['address','bool'],['bytes32','address'],['uint256','address'],['address[]'],['address','uint256']):
            extra.append((f"{q}({','.join(tt)})",q+encode(tt,[val(dict(type=y),dict(len=1,n=1,b=True),None) for y in tt]).hex(),A))
    extra=list(dict.fromkeys(extra))[:30]
    if not sg and not extra: return dict(R,res='no-setter')
    g=yield ('read',[(A,sel(f)) for f in GET+rn])
    hold={}
    for f,r in zip(GET,g):
        if adr(r): hold.setdefault(adr(r),f)
    roles=[r[1] for r in g[len(GET):] if r[0] and len(r[1])==32]
    if re.match('0x',str(c.get('admin'))): hold.setdefault(str(c['admin']).lower(),'card admin')
    for x in ck:
        for a in re.findall(r'0x[0-9a-fA-F]{40}\b',json.dumps([x.get('from'),x.get('is'),x.get('args'),x.get('nonce'),x.get('code')])): hold.setdefault(a.lower(),'card check')
        for a in re.findall(r'0x0{24}([0-9a-f]{40})\b',str(x.get('is'))): hold.setdefault('0x'+a,'card slot')
    hold={a:k for a,k in hold.items() if int(a,16)>>80 and a not in(A,impl) and a not in DEAD}
    V=[dict(len=1,n=1,b=True),dict(len=1,n=0,b=False),dict(len=4,n=1,b=True),dict(len=1,n=10**6,b=True),dict(len=1,n=3600,b=True)]+[dict(len=1,n=1,b=False,addr=s) for s in list(signers)[:2]]
    V1,V2=V[:2],V[2:]; KD={}; best={}
    def sweep(H,VV):
        nk=[a for a in H if a not in KD]
        if nk:
            r=yield ('read',[q for a in nk for q in KQ(a)])
            for i,a in enumerate(nk): KD[a]=kind(a,r[6*i:6*i+6])
        cs=[]
        for n,ins in sg:
            S=f"{n}({','.join(ty(i) for i in ins)})"
            if best.get(S,{}).get('got')=='ok': continue
            for v in (VV if ins else VV[:1]):
                for ro in((roles+[b'\0'*32]) if any(i['type']=='bytes32' for i in ins) else [None]):
                    try: cs.append((S,sel(S)+encode([ty(i) for i in ins],[val(i,v,ro) for i in ins]).hex(),A))
                    except Exception as e: best.setdefault(S,dict(fn=S,got='enc',rev=str(e)[:100]))
        cs=list(dict.fromkeys(cs+([e for e in extra if best.get(e[0],{}).get('got')!='ok'] if VV is not V2 else [])))
        if not cs: return
        plain=[a for a in H if KD[a] in('eoa','7702')]; con=[a for a in H if KD[a] not in('eoa','7702','dead')]
        tgs={c[2] for c in cs}; plain=[a for a in plain if a not in tgs]; con=[a for a in con if a not in tgs]
        for G in [plain+[ST]]+[[a,ST] for a in con]:
            if len(G)==1 and con: continue
            r=yield ('probe',G,[(a,tg,d) for S,d,tg in cs for a in G])
            for i,(S,d,tg) in enumerate(cs):
                row=r[i*len(G):(i+1)*len(G)]; s=row[-1]
                for a,x in zip(G[:-1],row):
                    if x[0]: w='open' if s[0] else 'ok'
                    elif not s[0] and x[1]!=s[1] and bytes.fromhex(a[2:]) not in x[1] and a[2:].encode() not in x[1]: w='args'
                    elif s[0]: w='odd'
                    else: w='refused'
                    rank=dict(refused=0,enc=0,odd=1,args=2,open=3,ok=4)
                    if S not in best or rank[w]>rank[best[S]['got']]:
                        best[S]=dict(fn=S,data=d[:400],to=tg,holder=a,how=H[a],got=w,rev='' if x[0] else rv(x[1]),stranger='ok' if s[0] else rv(s[1]))
                if len(G)==1: 
                    if s[0] and best.get(S,{}).get('got')!='ok': best[S]=dict(fn=S,data=d[:400],got='open',stranger='ok')
                    else: best.setdefault(S,dict(fn=S,got='refused',stranger=rv(s[1])))
    won=lambda:any(b['got'] in('ok','open') for b in best.values())
    yield from sweep(hold,V1)
    if not won(): yield from sweep(hold,V2)
    if not won():
        old=dict(hold)
        if not D or re.search('AccessControl|hasRole|RoleGranted',T):
            r=yield ('es',f'module=logs&action=getLogs&address={A}&fromBlock=0&toBlock={B}&topic0=0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d&page=1&offset=100')
            for l in(r if isinstance(r,list) else []):
                if len(l['topics'])>2: hold.setdefault('0x'+l['topics'][2][-40:],'role log')
        r=yield ('slots',A)
        for i,n in zip(SL,r):
            for w in{n&(2**160-1),(n>>8)&(2**160-1),n>>96,(n>>16)&(2**160-1)}:
                if w>>140 and w&0xffffffffff: hold.setdefault(f'0x{w:040x}',f'slot {i}')
        nw={a:k for a,k in hold.items() if a not in old and a not in DEAD and a not in(A,impl)}
        if nw:
            yield from sweep(nw,V1)
            if not won(): yield from sweep(nw,V2)
    b=list(best.values()); R['runs']=[r for r in b if r['got'] in('ok','open','args')] or b[:4]
    for n in exp:
        x=exp[n]
        if SIG.search(x): R.setdefault('sig',[]).append(n+': '+' | '.join(sorted({m[0] for m in SIG.finditer(x)}))[:160])
        if SELF.search(x): R.setdefault('self',[]).append(n)
    for n,ins in sg:
        if any(i['type'] in('bytes','bytes[]') for i in ins) or {'uint8','bytes32'}<={i['type'] for i in ins}: R.setdefault('sigarg',[]).append(n)
    R['H']={}
    ok=[r for r in b if r['got']=='ok']
    for r in ok or [r for r in b if r['got']=='args']:
        a=r['holder']; n=None
        if KD[a] in('eoa','7702'): n=int((yield ('rpc','eth_getTransactionCount',[a,hex(B)]))['result'],16)
        R['H'][a]=[KD[a],n,a in signers]
    if not ok: return dict(R,res='open' if any(r['got']=='open' for r in b) else 'args' if R['H'] else 'refused')
    if R.get('sig') or R.get('self') or R.get('sigarg'): return dict(R,res='ok-sigcode')
    good=[a for a,x in R['H'].items() if re.match('eoa|7702|safe|timelock|governor',x[0])]
    if not good: return dict(R,res='ok-contract')
    if all(x[0]=='eoa' and x[1]==0 for x in R['H'].values()): return dict(R,res='ok-unused')
    return dict(R,res='ok')
def rv(x):
    if x[:4]==bytes.fromhex('08c379a0'):
        try: n=int.from_bytes(x[36:68],'big'); return x[68:68+n].decode('utf8','replace')[:90]
        except Exception: pass
    return '0x'+x[:40].hex()
NODE=threading.Lock()
def serve(rq):
    """rq: list of (key,request); answers in as few node calls as it can"""
    ans={}; W=ThreadPoolExecutor(4)
    fut={k:W.submit(src,r[1]) if r[0]=='src' else W.submit(es,r[1]) for k,r,b in rq if r[0] in('src','es')}
    for b in {b for k,r,b in rq}:
        rd=[(k,r) for k,r,x in rq if x==b and r[0]=='read']
        for i in range(0,len(rd),8):
            part=rd[i:i+8]; o=multi([q for k,r in part for q in r[1]],{},b); j=0
            for k,r in part: ans[k]=o[j:j+len(r[1])]; j+=len(r[1])
        sl=[(k,r) for k,r,x in rq if x==b and r[0]=='slots']
        for i in range(0,len(sl),20):
            part=sl[i:i+20]; o=multi([(r[1],'0x') for k,r in part],{r[1]:{'code':S_} for k,r in part},b)
            for (k,r),x in zip(part,o): ans[k]=[int.from_bytes(x[1][32*z:32*z+32],'big') for z in range(len(SL))]
        pr=[(k,r) for k,r,x in rq if x==b and r[0]=='probe']
        while pr:
            part=[];ov=set();tg=set();n=0;rest=[]
            for k,r in pr:
                H=set(r[1]); 
                if part and (n+len(r[2])>150 or H&tg or {z[1] for z in r[2]}&ov): rest.append((k,r)); continue
                part.append((k,r)); ov|=H; tg|={z[1] for z in r[2]}; n+=len(r[2])
            o=multi([(a,'0x'+to[2:]+d[2:]) for k,r in part for a,to,d in r[2]],{a:{'code':F_} for a in ov},b); j=0
            for k,r in part:
                ans[k]=[(x[1][0],x[1][1:]) if x[1] else (0,b'?') for x in o[j:j+len(r[2])]]; j+=len(r[2])
            pr=rest
    for k,r,b in rq:
        if r[0]=='rpc': ans[k]=rpc(r[1],r[2])
    for k,f in fut.items():
        try: ans[k]=f.result()
        except Exception as e: ans[k]=e
    W.shutdown(); return ans
if __name__=='__main__':
    P=json.load(open('pop.json')); S={x['id'] for x in json.load(open('sample.json'))}
    skip={'contract-1932c038','contract-afdd18e1','contract-d1ad1336','contract-d49b8175'}
    if IDS=='sample': P=[p for p in P if p['id'] in S]
    elif IDS: P=[p for p in P if any(p['id'].startswith(i) for i in IDS.split(','))]
    else: P=[p for p in P if p['id'] not in S and not any(p['id'].startswith(x) for x in skip)]
    done={json.loads(l)['id'] for l in open(OUT)} if os.path.exists(OUT) else set()
    P=[p for p in P if p['id'] not in done]; print(len(P),'to do',flush=True); live={}; N=24; t0=time.time(); fin=0
    def end(p,r):
        global fin
        r.setdefault('id',p['id']); fin+=1
        with open(OUT,'a') as f: f.write(json.dumps(r)+'\n')
        if fin%100==0: print(fin,round(time.time()-t0),flush=True)
    while P or live:
        while P and len(live)<N:
            p=P.pop(0); g=one(p)
            try: live[p['id']]=[p,g,next(g)]
            except StopIteration as e: end(p,e.value)
            except Exception as e: end(p,dict(res='error',err=f'{type(e).__name__} {e}'[:200]))
        try: ans=serve([(k,x[2],x[0]['block']) for k,x in live.items()])
        except Down as e: print('node down',e,flush=True); time.sleep(60); continue
        for k in list(live):
            p,g,q=live[k]
            try:
                if isinstance(ans[k],Exception): 
                    print(k,ans[k],flush=True); x=g.throw(ans[k])
                else: x=g.send(ans[k])
                live[k][2]=x
            except StopIteration as e: del live[k]; end(p,e.value)
            except Exception as e: del live[k]; end(p,dict(res='error',err=f'{type(e).__name__} {e}'[:200]))
    print('finished',flush=True)

