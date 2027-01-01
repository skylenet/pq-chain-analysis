import json,sys,time,urllib.request,os
U="http://127.0.0.1:8645"
pairs=json.load(open(sys.argv[1]))
os.makedirs('/tmp/s7165/code',exist_ok=True)
for addr,blk in pairs:
    p=f'/tmp/s7165/code/{addr}.hex'
    if os.path.exists(p): continue
    while time.gmtime().tm_min not in (9,10,11,24,25,26,39,40,41,54,55,56): time.sleep(15)
    body=json.dumps({"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":[addr,hex(blk)]}).encode()
    r=json.load(urllib.request.urlopen(urllib.request.Request(U,body,{"Content-Type":"application/json"}),timeout=60))
    open(p,'w').write(r.get('result',''))
    print(addr,len(r.get('result',''))//2,flush=True)
