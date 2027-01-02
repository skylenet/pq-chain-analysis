#!/usr/bin/env python3
"""Read delegate/owner code, Safe threshold/owners, nonces at block 26740000."""
import json, os, urllib.request
from eth_abi import encode, decode
from Crypto.Hash import keccak
BLOCK=26740000
RPC=os.environ["ETH_RPC_URL"]
def sel(s):
    k=keccak.new(digest_bits=256); k.update(s.encode()); return bytes.fromhex(k.hexdigest()[:8])
def rpc(m,p):
    payload=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    req=urllib.request.Request(RPC,data=payload,headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=120) as r:
        out=json.loads(r.read())
    if "result" not in out: raise RuntimeError(out.get("error"))
    return out["result"]
def call(to,data):
    try: return rpc("eth_call",[{"to":to,"data":"0x"+data.hex()},hex(BLOCK)])
    except Exception as e: return "ERR:"+str(e)[:80]
def code(a): return rpc("eth_getCode",[a,hex(BLOCK)])
def nonce(a): return int(rpc("eth_getTransactionCount",[a,hex(BLOCK)]),16)
P=json.load(open("routes.json"))
out={}
for name,f in P["facts"].items():
    d=f["delegate"][1]; o=f["owner"][1]
    deleg="0x"+d[-40:] if len(d)==64 else None
    owner="0x"+o[-40:] if len(o)==64 else None
    rec={"delegate":deleg,"owner":owner}
    for role,a in (("delegate",deleg),("owner",owner)):
        if not a: continue
        c=code(a); rec[role+"_code"]=len(c)//2-1
        if len(c)>2:
            th=call(a,sel("getThreshold()")); ow=call(a,sel("getOwners()"))
            if not str(th).startswith("ERR") and not str(ow).startswith("ERR") and th!="0x":
                rec[role+"_threshold"]=int(th,16)
                owners=list(decode(["address[]"],bytes.fromhex(ow[2:]))[0])
                rec[role+"_owners"]=owners
                rec[role+"_owner_nonces"]=[(x,nonce(x)) for x in owners]
        else:
            rec[role+"_nonce"]=nonce(a)
    out[name]=rec
    print(json.dumps(rec),flush=True)
json.dump(out,open("delegates.json","w"),indent=1)
