import json, os, urllib.request
from Crypto.Hash import keccak
ETH=os.environ["ETH_RPC_URL"]
BNB=os.environ.get("BNB_RPC","https://bsc-rpc.publicnode.com")
BLOCK=26740000
PM="0x000000000004444c5dc75cb358380d2e3de08a90"
X="0x00000000000000000000000000000000c7379001"
def sel(s): return "0x"+keccak.new(digest_bits=256,data=s.encode()).hexdigest()[:8]
def rpc(url,method,params):
    body=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode()
    return json.loads(urllib.request.urlopen(urllib.request.Request(url,body,{"content-type":"application/json","user-agent":"curl/8"}),timeout=120).read())
def words_for(dst_eid, from_addr, fee=0, lz=0):
    return ["0"*62+"80", hex(fee)[2:].zfill(64), hex(lz)[2:].zfill(64), "0"*24+from_addr[2:].lower(),
            hex(dst_eid)[2:].zfill(64), "0"*56+"c0ffee77", hex(10**12)[2:].zfill(64), "0"*64,
            format(0xe0,"064x"), format(0x100,"064x"), format(0x120,"064x"), "0"*64, "0"*64, "0"*64]
def send_calls(tok,dst_eid,from_addr):
    w=words_for(dst_eid,from_addr); w[1]='0'*64; w[2]='0'*64; w[3]='0'*24+from_addr[2:].lower(); w[4]=hex(dst_eid)[2:].zfill(64)
    sp=''.join(w[4:])
    qdata='0x3b6f743b'+'0'*62+'40'+'0'*64+sp
    return w,qdata
out={"block":BLOCK,"note":"eth_call of an ordinary OFT send from a holder to the destination eid; no state override on Ethereum. XANGEA's Solana store has no peer for Ethereum; its peers are BNB Chain (30102) and Robinhood (30416), so the send goes Ethereum -> BNB Chain -> Solana. The BNB call gives a test holder XANGEA and BNB by state override.","calls":{},"bnb_calls":{}}
# Ethereum calls
for name,tok,dst in [("BERBS","0x04d6b94699a79347c0b1479f6134ae4fed3de6ea",30168),("XANGEA","0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea",30102)]:
    w,qdata=send_calls(tok,dst,PM)
    qr=rpc(ETH,"eth_call",[{"to":tok,"data":qdata,"from":PM},hex(BLOCK)])
    fee=int(qr["result"][2:66],16); lz=int(qr["result"][66:130],16)
    w[1]=hex(fee)[2:].zfill(64); w[2]=hex(lz)[2:].zfill(64)
    sdata='0xc7c7f5b3'+''.join(w)
    sr=rpc(ETH,"eth_call",[{"to":tok,"data":sdata,"from":PM,"value":hex(fee)},hex(BLOCK)])
    out["calls"][name]={"token":tok,"dst_eid":dst,"quote":{"to":tok,"from":PM,"data":qdata,"result":qr["result"],"nativeFee":fee,"lzTokenFee":lz},"send":{"to":tok,"from":PM,"value":fee,"data":sdata,"result":sr["result"]}}
# BNB call
tok="0xc425dc27ebc7c95afb0309bb72c8c8d75d45a6ea"
w,qdata=send_calls(tok,30168,X)
qr=rpc(BNB,"eth_call",[{"to":tok,"data":qdata,"from":X},"latest"])
fee=int(qr["result"][2:66],16); lz=int(qr["result"][66:130],16)
w[1]=hex(fee)[2:].zfill(64); w[2]=hex(lz)[2:].zfill(64)
sdata='0xc7c7f5b3'+''.join(w)
slot=keccak.new(digest_bits=256,data=bytes.fromhex('0'*24+X[2:].lower()+hex(5)[2:].zfill(64))).hexdigest()
override={X:{"balance":"0xde0b6b3a7640000"},tok:{"stateDiff":{"0x"+slot:"0x"+hex(10**18)[2:].zfill(64)}}}
sr=rpc(BNB,"eth_call",[{"to":tok,"data":sdata,"from":X,"value":hex(fee)},"latest",override])
out["bnb_calls"]["XANGEA"]={"chain_id":56,"token":tok,"dst_eid":30168,"quote":{"to":tok,"from":X,"data":qdata,"result":qr["result"],"nativeFee":fee,"lzTokenFee":lz},"send":{"to":tok,"from":X,"value":fee,"data":sdata,"result":sr["result"],"state_override":override}}
json.dump(out,open("send-home.json","w"),indent=1)
print(json.dumps(out,indent=1)[:1200])
