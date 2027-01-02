import base64, hashlib, json, time, urllib.request
ALPHA="123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
def b58e(b):
    n=int.from_bytes(b,"big"); s=""
    while n: n,r=divmod(n,58); s=ALPHA[r]+s
    return "1"*(len(b)-len(b.lstrip(b"\x00")))+s
def b58d(s):
    n=0
    for c in s: n=n*58+ALPHA.index(c)
    b=n.to_bytes((n.bit_length()+7)//8,"big") if n else b""
    return b"\x00"*(len(s)-len(s.lstrip("1")))+b
P=2**255-19; D=(-121665*pow(121666,P-2,P))%P
def on_curve(comp):
    y=int.from_bytes(comp,"little")&((1<<255)-1)
    if y>=P: return False
    y2=(y*y)%P; x2=((y2-1)*pow((D*y2+1)%P,P-2,P))%P
    if x2==0: return True
    return pow(x2,(P-1)//2,P)==1
def find_pda(seeds,program):
    for bump in range(255,-1,-1):
        h=hashlib.sha256(seeds+bytes([bump])+program+b"ProgramDerivedAddress").digest()
        if not on_curve(h): return h
def rpc(method,params):
    body=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode()
    for k in range(6):
        try:
            out=json.loads(urllib.request.urlopen(urllib.request.Request("https://api.mainnet-beta.solana.com",data=body,headers={"content-type":"application/json"}),timeout=60).read().decode())
            time.sleep(0.15); return out
        except urllib.error.HTTPError as e:
            if e.code in (429,500,502,503,504) and k<5: time.sleep(2*(k+1)); continue
            raise
def acct(pub):
    r=rpc("getAccountInfo",[pub,{"encoding":"base64","commitment":"finalized"}])
    v=r["result"]["value"]; return None if v is None else (v["owner"],base64.b64decode(v["data"][0]))
d=json.load(open('solana.json')); prog=b58d(d['program']['address'])
for sym,t in d['tokens'].items():
    store=b58d(t['solana_oft_store']); out=[]
    for eid in [30101,30102,30184,30416]:
        pda=b58e(find_pda(b"Peer"+store+eid.to_bytes(4,"big"),prog))
        a=acct(pda)
        if a:
            peer="0x"+a[1][8:40].hex()
            out.append((eid,peer))
    print(sym,t['oft_type'],out)
