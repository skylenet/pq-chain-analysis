import json,os,re,collections,sys
cards=json.load(open('/tmp/s6053/cards.json'))
D='/tmp/s6053/src'
_cache={}
def files_of(a):
    a=a.lower()
    if a in _cache: return _cache[a]
    p=f'{D}/{a}.json'; out={}
    g=f'/tmp/rotsrc/{a}.gz'
    if os.path.exists(g):
        import gzip
        try:
            d=json.load(gzip.open(g))
            if d.get('s'): _cache[a]=d['s']; return d['s']
        except Exception: pass
    if os.path.exists(p):
        try: d=json.load(open(p))
        except Exception: d={}
        if 'sources' in d and d['sources']:
            out={k:v.get('content','') for k,v in d['sources'].items()}
        elif d.get('rs') and isinstance(d['rs'],dict) and d['rs'].get('result'):
            r=d['rs']['result'][0]; sc=r.get('SourceCode') or ''
            if sc.startswith('{{'):
                try: out={k:v['content'] for k,v in json.loads(sc[1:-1])['sources'].items()}
                except Exception: out={'flat.sol':sc}
            elif sc.startswith('{'):
                try:
                    j=json.loads(sc); out={k:v['content'] for k,v in (j.get('sources') or j).items()}
                except Exception: out={'flat.sol':sc}
            elif sc: out={(r.get('ContractName') or 'flat')+'.sol':sc}
    _cache[a]=out; return out
def find_file(files,name):
    if name in files: return files[name]
    b=name.split('/')[-1]
    for k in files:
        if k.endswith('/'+name) or k.endswith(name) : return files[k]
    for k in files:
        if k.split('/')[-1]==b: return files[k]
    if len(files)==1: return list(files.values())[0]
    return None
def strip_comments(s):
    s=re.sub(r'/\*.*?\*/',lambda m:' '*len(m.group(0)),s,flags=re.S)
    return re.sub(r'//[^\n]*',lambda m:' '*len(m.group(0)),s)
def extract(src,line,name):
    """Return (params, header_after_params, body) of function NAME near LINE."""
    lines=src.split('\n'); off=sum(len(l)+1 for l in lines[:max(0,line-1)])
    cs=strip_comments(src)
    m=None
    for mm in re.finditer(r'function\s+'+re.escape(name)+r'\s*\(',cs):
        if m is None or abs(mm.start()-off)<abs(m.start()-off): m=mm
    if not m: return None
    i=m.end(); depth=1
    while i<len(cs) and depth:
        depth+= {'(':1,')':-1}.get(cs[i],0); i+=1
    params=cs[m.end():i-1]
    j=i
    while j<len(cs) and cs[j] not in '{;': j+=1
    header=cs[i:j]
    if j>=len(cs) or cs[j]==';': return params,header,''
    k=j+1; depth=1
    while k<len(cs) and depth:
        depth+={'{':1,'}':-1}.get(cs[k],0); k+=1
    return params,header,cs[j:k]
SIGP=re.compile(r'\bbytes\s*(\[\]|calldata|memory|\w)|\bbytes\s*$|\buint8\s+_?v\b|\bbytes32\s+_?r\b|[Ss]ignature|[Ss]ig\b|[Pp]roof|Signed\w*\s|\bVAA\b|\bvm\b',re.M)
SIGB=re.compile(r'ecrecover|\.recover\s*\(|\brecover\s*\(|tryRecover|isValidSignature|SignatureChecker|checkSignatures|verifySignature|_verifySig|verifySig|ECDSA\.|MerkleProof|verifyProof|parseAndVerifyVM|verifyVM|_verify\s*\(')
GATE=re.compile(r'msg\.sender|_msgSender\s*\(|\bonly[A-Z_]\w*|\bauth\b|requiresAuth|_check\w*\s*\(|hasRole|isOwner|_onlyOwner|ownerOnly|\brestricted\b|\bauthorized\b|onlyRole|_requireSender\w*|_authorize\w*|isAuthorized|onlyBy|\bonly\w+\b|ifAdmin|_isAdmin|requireOwner|_requireOwner|_auth\w*\(|checkOwner|accessControl|whenAuthorized|_onlyRole|onlyGov\w*|isManager|_require\w*(Owner|Admin|Role|Auth|Manager|Governance)\w*\s*\(')
KW={'public','external','internal','private','view','pure','payable','virtual','override','returns','return','nonpayable'}
def modifiers(header):
    h=re.sub(r'returns\s*\(.*','',header,flags=re.S)
    h=re.sub(r'override\s*\([^)]*\)','',h)
    ids=re.findall(r'\b([A-Za-z_]\w*)\b',re.sub(r'\([^)]*\)','',h))
    return [i for i in ids if i not in KW and not i.startswith(('nonReentrant','whenNotPaused','whenPaused','notPaused','lock','nonreentrant','reinitializer','initializer','onlyInitializing','noDelegateCall','onlyProxy','notDelegated','ensure','validAddress','nonZero'))]
def split_params(params):
    out=[];depth=0;cur=''
    for ch in params:
        if ch in '([': depth+=1
        if ch in ')]': depth-=1
        if ch==',' and depth==0: out.append(cur);cur=''
        else: cur+=ch
    if cur.strip(): out.append(cur)
    return [' '.join(x.split()) for x in out]
def sigparams(params):
    for p in split_params(params):
        t=p.split(' ')[0]; name=p.split(' ')[-1] if len(p.split(' '))>1 else ''
        if re.fullmatch(r'bytes(\[\d*\])*',t): return True
        if re.search(r'Signature|\bSig\b|Sig\w*Data|Proof|VAA|^Signed(?!Mint)',t) : return True
        if t=='uint8' and re.fullmatch(r'_?v\w*',name): return True
        if t.startswith('bytes32') and re.fullmatch(r'_?[rs]s?',name): return True
    return False
def judge_src(c):
    files=files_of(c['source'])
    if not files: return ('nosrc',None)
    src=find_file(files,c.get('file',''))
    if src is None: return ('nofile',None)
    name=re.search(r'function\s+(\w+)',c['has']).group(1)
    line=c.get('line') or (c.get('lines') or [1])[0]
    e=extract(src,line,name)
    if not e: return ('nofn',name)
    params,header,body=e
    sp=sigparams(params); sb=bool(SIGB.search(header+body)); g=bool(GATE.search(header+body[:4000])) or bool(modifiers(header))
    return ('ok',dict(name=name,params=' '.join(params.split())[:200],header=' '.join(header.split())[:200],sigparam=sp,sigbody=sb,gate=g))
if __name__=='__main__':
    res={}
    for o in cards:
        r=[]
        for c in o['checks']:
            if 'action' not in (c.get('for') or []): continue
            if 'source' in c and re.search(r'function\s+\w+',str(c.get('has',''))):
                r.append(judge_src(c))
        if r: res[o['id']]=r
    json.dump(res,open('/tmp/s6053/srcjudge.json','w'))
    cnt=collections.Counter()
    for k,v in res.items():
        st=tuple(sorted(set(x[0] for x in v)))
        if st==('ok',):
            ok=[x[1] for x in v]
            cnt[('ok','sig' if any(x['sigparam'] or x['sigbody'] for x in ok) else 'nosig','gate' if any(x['gate'] for x in ok) else 'nogate')]+=1
        else: cnt[st]+=1
    for k,n in cnt.most_common(): print(n,k)
