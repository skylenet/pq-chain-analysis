import json,re,collections,glob,subprocess
subprocess.run(['python3','/home/user/workspace/repo/.amp/in/orb-backup/stage2b_6053.py'],cwd='/tmp/s6053',capture_output=True)
L={}
for f in sorted(glob.glob('/tmp/s6053/full_out*.jsonl'))+['/tmp/s6053/sample_out.jsonl']:
    for l in open(f):
        r=json.loads(l)
        if r['id'] not in L or L[r['id']].get('res')=='error': L[r['id']]=r
cards={o['id']:o for o in json.load(open('/tmp/s6053/cards.json'))}
EXCL=('tokendeposit-a1e2481a','mintenginev1-18a6c23c','contract-1932c038','contract-afdd18e1','contract-d1ad1336','contract-d49b8175')
import sys; sys.path.insert(0,'/home/user/workspace/repo/.amp/in/orb-backup')
from stage2_6053 import cls
S=json.load(open('/tmp/s6053/stage2b.json'))
OWN=re.compile(r'user operation|smart account|the account\b|account owner|owners? (sign|approve)|signed by (the )?(owner|admin)s?\b|in (a|an \w+) (transaction|call) (that )?(two|three|four|\w+) (owners|signers) sign|wallet|have the admin sign|have the owner sign|bag holders|member|seat',re.I)
QUO=re.compile(r'quorum|validators?|guardians?|signers sign|signed by (two|three|four|all|\w+ of)|consuls?|oracles|committee|DVN|relayers',re.I)
out={}
for k,o in cards.items():
    if k.startswith(EXCL): continue
    r=L.get(k)
    if not r: out[k]=('missing','not scanned'); continue
    a,b=S.get(k) or cls(r)
    if a=='pass': out[k]=('pass',b.split(' (')[0]); continue
    act=(o['action'] or '')+' '+(o['what'] or '')
    runs=r.get('runs') or []
    named=[x for x in runs if x.get('fn') and re.search(r'\b'+re.escape(x['fn'].split('(')[0])+r'\b',o['action'] or '')]
    held=any(x.get('got')=='ok' for x in named)
    if OWN.search(act) and not re.search(r'\bDVN\b',act) and not k.startswith('dvn-'): out[k]=('own-wallet',b); continue
    if r.get('sig') and named and not held:
        out[k]=('fail-quorum' if QUO.search(act) or k.startswith('dvn-') else 'fail-signed-setter',b); continue
    if r.get('sig') and k.startswith('dvn-'): out[k]=('fail-quorum',b); continue
    out[k]=('unsettled',b)
json.dump(out,open('/tmp/s6053/final.json','w'))
c=collections.Counter(v[0] for v in out.values()); print(c)
for t in ('fail-quorum','fail-signed-setter'):
    ids=sorted(k for k,v in out.items() if v[0]==t)
    usd=sum(int(cards[k]['v'].get('usd') or 0) for k in ids)
    print(t,len(ids),'usd',usd)

# second look: unsettled cards with verified source, judged from the setter the action names
import cls6053 as C
SIGB=re.compile(r'ecrecover|\.recover\s*\(|\brecover\w*\s*\(|tryRecover|isValidSignature|SignatureChecker|checkSignatures?|verif\w*(Sig|Signature|Proof|Quorum)\w*\s*\(|_verify\s*\(')
SKIPW={'replace','rotate','grant','transfer','set','add','swap','change','update','install','remove','revoke','register','approve','accept','propose','schedule','toggle','new','admin'}
def by_action(o):
    act=o['action'] or ''
    names=[n for n in re.findall(r'\b([a-z_][A-Za-z0-9_]*)\b',act) if re.match(r'(set|add|change|update|rotate|replace|grant|transfer|swap|register|install|approve|accept|propose|schedule|toggle|remove|revoke|new|admin)',n) and n not in SKIPW and re.search(r'[A-Z]',n) or n in('grantRole','transferOwnership')]
    srcs=[]
    for a in [o['c'].get('proxy_of'),o['c'].get('address')]+[c.get('source') for c in o['checks'] if c.get('source')]:
        if a and a.lower() not in srcs: srcs.append(a.lower())
    T=''
    for a in srcs:
        fs=C.files_of(a)
        if fs: T=C.strip_comments('\n'.join(fs.values())); break
    if not T or not names: return None
    res=[]
    for n in names[:3]:
        m=re.search(r'function\s+'+re.escape(n)+r'\s*\(',T)
        if not m: continue
        e=C.extract(T,T[:m.start()].count('\n')+1,n)
        if not e: continue
        p,h,b=e
        selfg=bool(re.search(r'onlySelf|selfCall|onlyThis|onlyWallet|onlyEntryPoint|authorized\s*\(|address\(this\)\s*==\s*msg\.sender|msg\.sender\s*==\s*address\(this\)|_requireFromEntryPointOrSelf|onlyFromSelf',h+b[:1500]))
        res.append(dict(n=n,sp=C.sigparams(p),sb=bool(SIGB.search(b)) or selfg,g=(bool(C.GATE.search(h+b[:4000])) or bool(C.modifiers(h))) and not selfg))
    return res
n2=collections.Counter()
for k,v in list(out.items()):
    if v[0] not in('unsettled','fail-signed-setter','fail-quorum') or v[1]=='ok-contract': continue
    r=by_action(cards[k])
    if not r: continue
    if all(x['g'] and not x['sp'] and not x['sb'] for x in r): out[k]=('pass','by source: named setter gated, no signature'); n2['pass '+v[0]]+=1
    elif v[0]=='unsettled' and any(x['sp'] or x['sb'] for x in r): out[k]=('signed-setter?',v[1]+' | '+','.join(x['n'] for x in r if x['sp'] or x['sb'])); n2['signed?']+=1
json.dump(out,open('/tmp/s6053/final.json','w'))
print('second look',n2, collections.Counter(v[0] for v in out.values()))
