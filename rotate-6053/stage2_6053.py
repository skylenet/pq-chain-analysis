import json,re,collections,sys
F=sys.argv[1:] or ['/tmp/s6053/full_out.jsonl','/tmp/s6053/sample_out.jsonl']
L={}
for f in F:
    for l in open(f):
        r=json.loads(l); L[r['id']]=r
SIGREV=re.compile(r'sig|ecdsa|recover|signer|quorum|threshold|proof|verif',re.I)
def cls(r):
    res=r['res']; runs=r.get('runs') or []
    okrun=[x for x in runs if x.get('got')=='ok']
    if res in('ok','ok-unused'): return 'pass',res
    if res=='ok-sigcode':
        if r.get('self'): return 'read','own-wallet?:'+','.join(r['self'])
        return 'pass','ok-sigcode (holder call works with placeholder signature arguments)'
    if res=='ok-contract': return 'read','ok-contract'
    if res=='args':
        revs=' '.join(str(x.get('rev')) for x in runs if x.get('got')=='args')
        if r.get('sig'): return 'read','args+sigcode'
        if SIGREV.search(revs): return 'read','args, signature-like revert'
        return 'pass','args (holder passes the gate; stranger refused; setter verifies no signature)'
    return 'read',res
if __name__=='__main__':
    C=collections.Counter(); R={}
    for k,r in L.items():
        a,b=cls(r); C[(a,b)]+=1; R[k]=(a,b)
    for k,n in C.most_common(): print(n,k)
    json.dump(R,open('/tmp/s6053/stage2.json','w'))
