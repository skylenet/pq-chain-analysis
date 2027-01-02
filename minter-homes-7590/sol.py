#!/usr/bin/env python3
import json, base64, struct, hashlib, urllib.request, time

RPC="https://api.mainnet-beta.solana.com"
ALPH="123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
def b58enc(b):
    n=int.from_bytes(b,"big"); s=""
    while n: n,r=divmod(n,58); s=ALPH[r]+s
    for x in b:
        if x==0: s="1"+s
        else: break
    return s
def b58dec(s):
    n=0
    for c in s: n=n*58+ALPH.index(c)
    b=n.to_bytes((n.bit_length()+7)//8,"big") if n else b""
    return b"\0"*(len(s)-len(s.lstrip("1")))+b
def rpc(method, params, tries=5):
    payload=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode()
    for a in range(tries):
        try:
            req=urllib.request.Request(RPC,data=payload,headers={"Content-Type":"application/json"})
            with urllib.request.urlopen(req,timeout=40) as r: out=json.loads(r.read())
            if "result" in out: return out["result"]
            raise RuntimeError(out.get("error"))
        except Exception as e:
            if a==tries-1: raise
            time.sleep(2*(a+1))
def acct(pk):
    v=rpc("getAccountInfo",[pk,{"encoding":"base64"}]).get("value")
    if not v: return None,None,None
    return v["owner"], base64.b64decode(v["data"][0]), v.get("lamports")
def create_pda(seeds, program):
    p=2**255-19; d=-121665*pow(121666,p-2,p)%p; I=pow(2,(p-1)//4,p)
    def on_curve(b):
        y=int.from_bytes(b,"little")&((1<<255)-1)
        if y>=p: return False
        y2=y*y%p; u=(y2-1)%p; v=(d*y2+1)%p; x2=u*pow(v,p-2,p)%p
        x=pow(x2,(p+3)//8,p)
        if (x*x-x2)%p!=0: x=x*I%p
        return (x*x-x2)%p==0
    for bump in range(255,-1,-1):
        h=hashlib.sha256(b"".join(seeds)+bytes([bump])+program+b"ProgramDerivedAddress").digest()
        if not on_curve(h): return h,bump
    raise ValueError

p2=json.load(open("routes.json"))
CARDS=["hardoft-63fe3eb2","myoft-f7b4358d","ofttoken9seeded-c2908db3","sershtoken-cdc9ad7f","silenciotestoft-c14c3513","zgeth-oft-b6a3ad99"]
for c in CARDS:
    raw=p2["peers"][c].get("30168")
    print("====",c,"peer bytes32",raw)
    if not raw: continue
    pk=b58enc(bytes.fromhex(raw[2:]))
    print(" store",pk)
    owner,data,lam=acct(pk)
    print(" owner(program)",owner,"len",len(data) if data else None)
    if not data: continue
    rec={"card":c,"store":pk,"program":owner}
    if len(data)>=223:
        rec.update({"oft_type":data[8],"ld2sd_rate":struct.unpack("<Q",data[9:17])[0],
          "token_mint":b58enc(data[17:49]),"token_escrow":b58enc(data[49:81]),
          "endpoint_program":b58enc(data[81:113]),"bump":data[113],
          "tvl_ld":struct.unpack("<Q",data[114:122])[0],"admin":b58enc(data[122:154]),
          "fee_bps":struct.unpack("<H",data[154:156])[0],"paused":bool(data[156]),
          "pauser_tag":data[157],"unpauser_tag":data[190]})
        if data[157]==1: rec["pauser"]=b58enc(data[158:190])
        if data[190]==1: rec["unpauser"]=b58enc(data[191:223])
        try:
            b=rpc("getTokenAccountBalance",[rec["token_escrow"]])
            rec["escrow_ui"]=b["value"]["uiAmountString"]; rec["escrow_dec"]=b["value"]["decimals"]; rec["escrow_raw"]=b["value"]["amount"]
        except Exception as e: rec["escrow_err"]=str(e)[:80]
        try:
            mint=acct(rec["token_mint"])[1]
            if mint and len(mint)>=82:
                rec["mint_decimals"]=mint[44]
                rec["mint_supply"]=struct.unpack("<Q",mint[36:44])[0]
        except Exception as e: rec["mint_err"]=str(e)[:80]
        # peer config for 30101
        try:
            prog=b58dec(owner)
            pda,bump=create_pda([b"Peer",b58dec(pk),(30101).to_bytes(4,"big")],prog)
            rec["peer_cfg_30101"]=b58enc(pda)
            o2,d2,_=acct(rec["peer_cfg_30101"])
            if d2 and len(d2)>=40:
                rec["peer_address_30101"]="0x"+d2[8:40].hex()
                rec["peer_cfg_len"]=len(d2)
                # rate limits: after bump(1)+peer(32)=33, align? print tail
                rec["peer_cfg_tail"]=d2[40:80].hex()
        except Exception as e: rec["peer_err"]=str(e)[:120]
        # program account + programdata upgrade authority
        try:
            o3,d3,_=acct(owner)
            rec["program_owner"]=o3; rec["program_len"]=len(d3) if d3 else None
            if d3 and len(d3)>=36 and d3[0:4]==bytes.fromhex("02000000"):
                pd=b58enc(d3[4:36])
                rec["programdata"]=pd
                o4,d4,_=acct(pd)
                if d4 and len(d4)>=45:
                    rec["programdata_upgrade_authority"]= b58enc(d4[13:45]) if d4[12]==1 else None
                    rec["programdata_upgrade_tag"]=d4[12]
        except Exception as e: rec["prog_err"]=str(e)[:120]
    print(json.dumps(rec))
