"""#6117: who calls the WETH feed 0x93776ad3 around the token factory's one launch. Reads the market's logs to block
26,700,000 (10,000-block steps) and the call tree of the launch and of each market transaction; writes calls.json."""
import json,os,sys,urllib.request
U=os.environ['ETH_RPC_URL']
def rpc(m,p):
    r=urllib.request.Request(U,json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode(),{'Content-Type':'application/json'})
    j=json.load(urllib.request.urlopen(r,timeout=300))
    if 'error' in j: raise SystemExit(j['error'])
    return j['result']
M='0xbe81dfb3c8c7be4464cec6aafba34839bd816262'; F='0x93776ad37af2c9eb25f42024963563caf8846169'; R='0x3ad48113c5b152aeffe39fe4bd5569cbc8562c61'
LAUNCH='0x0c2bf9668c7515ef06d1a0eae517d327cdf037350536cf1ea3fa17578a8696a5'
logs=[]
for a in range(26627779,26700001,10000):
    logs+=rpc('eth_getLogs',[{'address':M,'fromBlock':hex(a),'toBlock':hex(min(a+9999,26700000))}])
txs=list(dict.fromkeys(l['transactionHash'] for l in logs))
def flat(c,d,acc):
    acc.append({'depth':d,'type':c['type'],'from':c['from'].lower(),'to':(c.get('to') or '').lower(),'selector':c.get('input','')[:10],'error':c.get('error','')})
    for x in c.get('calls',[]): flat(x,d+1,acc)
out={'feed':F,'registry':R,'market':M,'market_log_range':[26627779,26700000],'market_logs':len(logs),'transactions':[]}
for h in [LAUNCH]+txs:
    tx=rpc('eth_getTransactionByHash',[h]); acc=[]; flat(rpc('debug_traceTransaction',[h,{'tracer':'callTracer'}]),0,acc)
    out['transactions'].append({'hash':h,'block':int(tx['blockNumber'],16),'to':tx['to'],
        'calls_to_feed':[c for c in acc if c['to']==F],'calls_to_registry':[c for c in acc if c['to']==R],'calls':acc})
json.dump(out,open(sys.argv[1],'w'),indent=1)
for t in out['transactions']: print(t['hash'],t['block'],'feed',len(t['calls_to_feed']),'registry',len(t['calls_to_registry']),'calls',len(t['calls']))
