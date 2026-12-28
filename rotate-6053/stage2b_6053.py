import json,re,collections,sys
sys.path.insert(0,'/home/user/workspace/repo/.amp/in/orb-backup')
import cls6053 as C
from stage2_6053 import cls
L={}
for f in [x.split('/')[-1] for x in __import__('glob').glob('/tmp/s6053/full_out*.jsonl')]+['sample_out.jsonl']:
    try:
        for l in open('/tmp/s6053/'+f): r=json.loads(l); L[r['id']]=r
    except FileNotFoundError: pass
cards={o['id']:o for o in C.cards}
calls=json.load(open('/tmp/s6053/calls.json'))
EXCL=('tokendeposit-a1e2481a','mintenginev1-18a6c23c','contract-1932c038','contract-afdd18e1','contract-d1ad1336','contract-d49b8175')
out={}
for k,r in L.items():
    if k.startswith(EXCL): continue
    a,b=cls(r)
    if a=='read' and not r.get('sig') and b not in('ok-contract',) and not b.startswith('own-wallet'):
        o=cards[k]; js=[]
        for c in o['checks']:
            if 'action' in (c.get('for') or []) and 'source' in c and re.search(r'function\s+\w+',str(c.get('has',''))): js.append(C.judge_src(c))
        okj=[x[1] for x in js if x[0]=='ok']
        if okj and any(x['gate'] for x in okj) and not any(x['sigparam'] or x['sigbody'] for x in okj): a,b='pass','by source: setter gated, no signature'
        elif calls.get(k,{}).get('ok') and calls[k].get('ref') and not any(SIG in json.dumps(calls[k]) for SIG in('ecrecover',)): a,b='pass','card runs: holder passes, stranger refused'
    out[k]=(a,b)
json.dump(out,open('/tmp/s6053/stage2b.json','w'))
c=collections.Counter(out.values())
for x,n in c.most_common(): print(n,x)
print(len(out))
