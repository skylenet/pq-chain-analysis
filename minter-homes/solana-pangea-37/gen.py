import base64, hashlib, json, os, sys, time, urllib.request
ALPHA="123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
SOL=os.environ.get("SOLANA_RPC","https://api.mainnet-beta.solana.com")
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
            req=urllib.request.Request(SOL,data=body,headers={"content-type":"application/json"})
            out=json.loads(urllib.request.urlopen(req,timeout=60).read().decode())
            time.sleep(0.2)
            return out
        except urllib.error.HTTPError as e:
            if e.code in (429,500,502,503,504) and k<5:
                time.sleep(2*(k+1)); continue
            raise
def acct(pub):
    r=rpc("getAccountInfo",[pub,{"encoding":"base64","commitment":"finalized"}])
    v=r["result"]["value"]
    return None if v is None else (v["owner"],base64.b64decode(v["data"][0]))
def decode_pc(d):
    o=8; peer="0x"+d[o:o+32].hex(); o+=32
    for _ in range(2):
        n=int.from_bytes(d[o:o+4],"little"); o+=4+n
    def opt(fn):
        nonlocal o
        t=d[o]; o+=1
        return None if t==0 else fn()
    def rl():
        nonlocal o
        x=dict(capacity=int.from_bytes(d[o:o+8],"little"),tokens=int.from_bytes(d[o+8:o+16],"little"),refill_per_second=int.from_bytes(d[o+16:o+24],"little"),last_refill_time=int.from_bytes(d[o+24:o+32],"little")); o+=40; return x
    out=opt(rl); inb=opt(rl)
    fee=opt(lambda: int.from_bytes(d[o:o+2],"little") if not (o:=o+2) is None else None)
    return peer,out,inb,fee,d[o]
TOKENS=[
 ("AEGNAP","0x0f00f66bf1e8e9080ed66cdbd53a53ddadd0c6ea","0x5dcf55bddd8b486b6aae9ccd98bd16e126424c339bc2d96a7a7bf97503c83cd6"),
 ("UNITY","0x308f9332a8a1848cad00edb5957b075f3b2b26ea","0x272e3390b621a11065a50d5be04107ff16dd379a4ab0ec33b41cf30d6ef562d4"),
 ("MERLIN","0x3167b56231a84ab90ede3da9a7f1fa3408c7d6ea","0x9752e282eec2733f8775a9b8e3684e2168c7a5cce00f02ab014e7e5f31a5a6a3"),
 ("FLYWHEEL","0x515a68b75918f5085aa816690ad58fe3551066ea","0xb29d07ad3d20064e60598efca1a8fd4300470b7ff30ff6c8ea212bfacd1201e6"),
 ("QBTC","0x64ea9edb58d0d8f51fa7ce2862b0cd8ec35796ea","0x7966df91d14bf770b9bac7ae0dfea4097cbc86e17d333890be07f044346d7a04"),
 ("UNIPCS","0x6e4f48a2b6138143ec18ea2118ca6d6c3dde06ea","0xf088f93b54f4358b84b1befb8a5ce57821767538de0b69295fc9505a52381d8b"),
 ("PTEST4","0x835e9cfb333b9e4811ca1585460442806a99d6ea","0xbad1e830d4a3bba670d642dd253151f5564074eb91e9197e0216ec274e91df6e"),
 ("SWAMP","0xac44854b6c7088c100247b2258c16d341e6486ea","0xddac5e0c56b22a4bb86bfab27c805cce37259b12a16aca499d381fca4479b197"),
 ("FLAT","0xc83f919dacfe822c46403c106b289acf156326ea","0x267b2b88515516f181c03474d06d2beda2210ed7018a1d4abaff99c55085b228"),
 ("OINU","0xea67a73c3eb902cb8a26fa123a3b8dea52a856ea","0x697cfaba71da3e8e45ab8682f4f8645c27039a311fa59545bee88f0a4294e370"),
 ("BERBS","0x04d6b94699a79347c0b1479f6134ae4fed3de6ea","0x9756d5ef051138a185278a9aedd9a67d4f0273a4ebb371de7ad29dff041c8d87"),
 ("XANGEA","0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea","0x4adadcf78d6a1033aa050f0fec706369124a601b41bc9ee902aae6a8d855d55f"),
 ("MUSK2028","0xf80b13b60cd2f4058cb35aff2392cb44e99886ea","0xcf007be49285c23fadeae6fcb9a65cd6d26c89612e2f342be4b121a01a10df85"),
 ("NMS","0xfb08f17fe65a2ddf3871a08190c68d58e092c6ea","0xc5a0ed1d4b149af546162bdfe7f9a48ebe0121b875b0850dde8eff47e11154e6"),
 ("JOSÉ","0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea","0x27506a84d7dec4852bb91f6d78bc3ffe0dc1e20a7947f1a11e8f213126290891"),
]
prog="SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf"
pa=acct(prog); pd_pub=b58e(pa[1][4:36]); pd=acct(pd_pub)
slot=rpc("getSlot",[])["result"]
out={"program":{"address":prog,"programdata":pd_pub,"programdata_slot":None,"upgrade_authority":b58e(pd[1][13:45]) if pd[1][12] else None,"read_slot":slot,"executable":True},"tokens":{}}
for sym,eth,peer in TOKENS:
    store=b58e(bytes.fromhex(peer[2:]))
    a=acct(store); raw=a[1]
    o=8; typ=raw[o]; o+=1
    ld2sd=int.from_bytes(raw[o:o+8],"little"); o+=8
    mint=b58e(raw[o:o+32]); o+=32
    escrow=b58e(raw[o:o+32]); o+=32
    o+=32; o+=1
    tvl=int.from_bytes(raw[o:o+8],"little"); o+=8
    admin=b58e(raw[o:o+32]); o+=32
    fee_bps=int.from_bytes(raw[o:o+2],"little"); o+=2
    paused=bool(raw[o]); o+=1
    pf=raw[o]; o+=1; pauser=b58e(raw[o:o+32]) if pf else None; o+=32
    uf=raw[o]; o+=1; unpauser=b58e(raw[o:o+32]) if uf else None; o+=32
    esc=acct(escrow); esc_amt=int.from_bytes(esc[1][64:72],"little")
    esc_mint=b58e(esc[1][:32]); esc_owner=b58e(esc[1][32:64])
    ma=acct(mint); mint_auth=b58e(ma[1][4:36]) if ma[1][0]==1 else None
    mint_supply=int.from_bytes(ma[1][36:44],"little"); dec=ma[1][44]
    freeze=b58e(ma[1][46:78]) if ma[1][45]==1 else None
    pda=b58e(find_pda(b"Peer"+b58d(store)+(30101).to_bytes(4,"big"),b58d(prog)))
    pcacc=acct(pda)
    if pcacc:
        peer30101,outrl,inrl,fee,pcbump=decode_pc(pcacc[1])
    else:
        peer30101,outrl,inrl,fee,pcbump=None,None,None,None,None
    out["tokens"][sym]={"eth_token":eth,"solana_oft_store":store,"oft_type":"Adapter" if typ==1 else "Native","oft_type_id":typ,"ld2sd_rate":ld2sd,"token_mint":mint,"token_escrow":escrow,"escrow_balance_raw":str(esc_amt),"escrow_balance_ui":str(esc_amt/10**dec),"tvl_ld_raw":str(tvl),"tvl_ld_ui":str(tvl/10**dec),"mint_supply_raw":str(mint_supply),"mint_supply_ui":str(mint_supply/10**dec),"mint_decimals":dec,"mint_authority":mint_auth,"freeze_authority":freeze,"admin":admin,"paused":paused,"pauser":pauser,"unpauser":unpauser,"default_fee_bps":fee_bps,"peer_config_30101_pda":pda,"peer_config_30101_exists":bool(pcacc),"peer_30101":peer30101,"peer_30101_is_eth_token":bool(peer30101 and peer30101=="0x"+"00"*12+eth[2:].lower()),"inbound_rate_limiter":inrl,"outbound_rate_limiter":outrl,"fee_bps":fee,"escrow_mint_matches":esc_mint==mint,"escrow_owner_is_store":esc_owner==store,"store_owner_program":a[0]}
    print(sym,store,out["tokens"][sym]["oft_type"],out["tokens"][sym]["escrow_balance_ui"],out["tokens"][sym]["tvl_ld_ui"],flush=True)
out["read_slot_max"]=slot
json.dump(out,open("solana.json","w"),indent=1)
print("program",out["program"])
