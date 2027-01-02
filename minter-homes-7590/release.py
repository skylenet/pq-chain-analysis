#!/usr/bin/env python3
"""For #7590: what each EVM lockbox pays on a message from the Ethereum token (eth_call as its endpoint)."""
import json, sys, urllib.request, time
from eth_abi import encode, decode
from Crypto.Hash import keccak

def sel(sig):
    k = keccak.new(digest_bits=256); k.update(sig.encode()); return bytes.fromhex(k.hexdigest()[:8])

def rpc(url, method, params, tries=4):
    p = json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode()
    for a in range(tries):
        try:
            req = urllib.request.Request(url, data=p, headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as r: out = json.loads(r.read())
            if "result" in out: return out["result"]
            raise RuntimeError(json.dumps(out.get("error"))[:200])
        except Exception:
            if a == tries-1: raise
            time.sleep(1+a)

def call_raw(url, to, data, frm=None):
    obj = {"to": to, "data": "0x"+data.hex()}
    if frm: obj["from"] = frm
    try:
        return "ok", rpc(url, "eth_call", [obj, "latest"])
    except Exception as e:
        return "revert", str(e)[:220]

def call_dec(url, to, sig, types=(), args=(), rets=()):
    d = sel(sig) + (encode(list(types), list(args)) if types else b"")
    try:
        r = rpc(url, "eth_call", [{"to": to, "data": "0x"+d.hex()}, "latest"])
        b = bytes.fromhex(r[2:])
        return decode(list(rets), b)[0] if rets else None
    except Exception as e:
        return "ERR:"+str(e)[:120]

LZ = "0x1a44076050125825900e736c501f859c50fe728c"
LZR = sel("lzReceive((uint32,bytes32,uint64),bytes32,bytes,address,bytes)")
def lzr(src_eid, sender_addr, nonce, to_addr, amount_sd):
    sender = bytes.fromhex("0"*24 + sender_addr[2:].lower())
    to = bytes.fromhex("0"*24 + to_addr[2:].lower())
    message = to + amount_sd.to_bytes(8, "big")
    return LZR + encode(["uint32","bytes32","uint64","bytes32","bytes","address","bytes"],
        [src_eid, sender, nonce, b"\x11"*32, message, "0x0000000000000000000000000000000000000000", b""])

CASES = [
 ("hardoft-63fe3eb2","Kava","https://evm.kava.io","0xadc565c6bc2dcc268abdd4408ac156e0d00fcb62","0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c",1032817113,6),
 ("memeticoft-d8e24640","Robinhood Chain","https://rpc.mainnet.chain.robinhood.com","0x97ca7090551f07bf19aeb6f822fe5e32bd5235e2","0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677",723157108724126000000000000,18),
 ("sershtoken-cdc9ad7f","BNB Chain","https://bsc-rpc.publicnode.com","0x5bee56794c80ba67b63175a6eae345549aa01852","0xcdc9ad7f29b1f40d8e4b6d90fd9596fbd3733155",100046566515000000000000,18),
 ("shareoft-0c0104e3","HyperEVM","https://rpc.hyperliquid.xyz/evm","0xc92cdd68986c268a468a3cb11894b9ebbb8c3914","0x0c0104e35a101de9af2e0cb307a15e1175580bd5",653546063000000000000,18),
 ("silenciotestoft-c14c3513","peaq","https://peaq.api.onfinality.io/public","0x93621f4536ff0dc7455045c99d9c8cf5611b9a42","0xc14c3513e0f1df5221a74fc831cbf474c950dcbe",10000000000000000000000,18),
 ("yieldxyzoft-01e2bc28","Base","https://gateway.tenderly.co/public/base","0x7e378850544863fde2e39eaf878957684a002073","0x01e2bc28b91bff88f98951779ce6674d95ce2cba",100000000000000,18),
]
TO = "0x000000000000000000000000000000000000bEEF"
OTHER = "0x1111111111111111111111111111111111111111"
out = open(sys.argv[1], "w") if len(sys.argv) > 1 else sys.stdout
for card, chain, url, adapter, eth_tok, escrow_raw, dec in CASES:
    tok = call_dec(url, adapter, "token()", (), (), ("address",))
    peer = call_dec(url, adapter, "peers(uint32)", ("uint32",), (30101,), ("bytes32",))
    sd = call_dec(url, adapter, "sharedDecimals()", (), (), ("uint8",))
    ep = call_dec(url, adapter, "endpoint()", (), (), ("address",))
    print(f"== {card} on {chain}: adapter {adapter}", file=out)
    print(f"   token() {tok} peers(30101) 0x{peer.hex() if isinstance(peer,(bytes,bytearray)) else peer} sharedDecimals() {sd} endpoint() {ep}", file=out)
    amount_sd = escrow_raw * 10**sd // 10**dec
    r1 = call_raw(url, adapter, lzr(30101, eth_tok, 0, TO, amount_sd), ep)
    r2 = call_raw(url, adapter, lzr(30101, eth_tok, 0, TO, amount_sd + 1), ep)
    r3 = call_raw(url, adapter, lzr(30101, OTHER, 0, TO, amount_sd), ep)
    r4 = call_raw(url, adapter, lzr(30101, eth_tok, 0, TO, amount_sd), OTHER)
    print(f"   escrow raw {escrow_raw} -> amountSD {amount_sd}: full {r1[0]} {r1[1][:120]}", file=out)
    print(f"   one unit more: {r2[0]} {r2[1][:120]}", file=out)
    print(f"   sender another: {r3[0]} {r3[1][:120]}", file=out)
    print(f"   caller another: {r4[0]} {r4[1][:120]}", file=out)
    out.flush()
if len(sys.argv) > 1: out.close()
