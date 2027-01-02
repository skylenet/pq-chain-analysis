#!/usr/bin/env python3
"""Scan the 14 cards' EVM peers for locked originals: token(), symbol(), peers(30101), code, escrow."""
import json, time, urllib.request
from eth_abi import encode, decode
from Crypto.Hash import keccak

RPCS = {
    30102: ("bsc", "https://bsc-rpc.publicnode.com"),
    30184: ("base", "https://gateway.tenderly.co/public/base"),
    30110: ("arbitrum", "https://arb1.arbitrum.io/rpc"),
    30416: ("robinhood", "https://rpc.mainnet.chain.robinhood.com"),
    30321: ("lisk", "https://1135.rpc.thirdweb.com"),
    30367: ("hyperliquid", "https://rpc.hyperliquid.xyz/evm"),
    30177: ("kava", "https://kava-evm.publicnode.com"),
    30339: ("ink", "https://ink-rpc.publicnode.com"),
    30302: ("peaq", "https://peaq.api.onfinality.io/public"),
}

def sel(sig):
    k = keccak.new(digest_bits=256); k.update(sig.encode()); return bytes.fromhex(k.hexdigest()[:8])

def rpc(url, method, params, tries=4):
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for a in range(tries):
        try:
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=40) as r:
                out = json.loads(r.read())
            if "result" in out:
                return out["result"]
            raise RuntimeError(out.get("error"))
        except Exception:
            if a == tries - 1: raise
            time.sleep(1 + a)

def call(url, to, data):
    try:
        return rpc(url, "eth_call", [{"to": to, "data": data}, "latest"])
    except Exception as e:
        return "ERR:" + str(e)[:80]

def dec_addr(h):
    return "0x" + h[-40:] if isinstance(h, str) and h.startswith("0x") and len(h) >= 66 else None

def dec_str(h):
    if not isinstance(h, str) or not h.startswith("0x") or len(h) < 130: return None
    try:
        b = bytes.fromhex(h[2:])
        off = int.from_bytes(b[:32], "big"); ln = int.from_bytes(b[off:off+32], "big")
        return b[off+32:off+32+ln].decode("utf-8", "replace")
    except Exception:
        return None

# (card, eid, peer)
PAIRS = [
 ("ct-e3d89986", 30102, "0xe3d89986cfedd75b428ff318a64afc4bd26d5308"),
 ("hardoft-63fe3eb2", 30102, "0x0f1e2c34f688d68af730cbd0b79bb4b5519e00e0"),
 ("hardoft-63fe3eb2", 30177, "0xadc565c6bc2dcc268abdd4408ac156e0d00fcb62"),
 ("mellowoft-1e6b0ff8", 30321, "0xcdf0b12ef7716f3848f98d77dd842bfbdcf6b857"),
 ("memeticoft-d8e24640", 30184, "0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677"),
 ("memeticoft-d8e24640", 30339, "0xac73938f66b119a7c8272552be836d06b668b53c"),
 ("memeticoft-d8e24640", 30416, "0x97ca7090551f07bf19aeb6f822fe5e32bd5235e2"),
 ("midaslzmintburnoftadapter-55b40c5e", 30367, "0x5d6ffd092776ac02bbbcbf8eae8e62a75adb3e10"),
 ("myoft-f7b4358d", 30184, "0xe223ba1e03b10ae9f930fcc0de59248a1d7d8c15"),
 ("pharosoft-200108fc", 30102, "0x200108fc3179fd7b8607f714a17139665472fc59"),
 ("pharosoft-200108fc", 30184, "0x200108fc3179fd7b8607f714a17139665472fc59"),
 ("pharosoft-200108fc", 30416, "0x200108fc3179fd7b8607f714a17139665472fc59"),
 ("s88-e9c2c9be", 30102, "0xe9c2c9be78ad0a06151295192549bf7789aa4114"),
 ("s88-e9c2c9be", 30110, "0xe9c2c9be78ad0a06151295192549bf7789aa4114"),
 ("s88-e9c2c9be", 30184, "0xe9c2c9be78ad0a06151295192549bf7789aa4114"),
 ("s88-e9c2c9be", 30416, "0xe9c2c9be78ad0a06151295192549bf7789aa4114"),
 ("sershtoken-cdc9ad7f", 30102, "0x5bee56794c80ba67b63175a6eae345549aa01852"),
 ("sershtoken-cdc9ad7f", 30184, "0x52478bd333bf7b6a7547bb905a38ae5f3436d119"),
 ("shareoft-0c0104e3", 30110, "0xa06a65032b78106ea47d122387e40e1fbcba942d"),
 ("shareoft-0c0104e3", 30367, "0xc92cdd68986c268a468a3cb11894b9ebbb8c3914"),
 ("silenciotestoft-c14c3513", 30184, "0xcf426bc4fb42fe4f32e1cae104abaff3e739b558"),
 ("silenciotestoft-c14c3513", 30302, "0x93621f4536ff0dc7455045c99d9c8cf5611b9a42"),
 ("yieldxyzoft-01e2bc28", 30184, "0x7e378850544863fde2e39eaf878957684a002073"),
]

out = []
for card, eid, peer in PAIRS:
    chain, url = RPCS[eid]
    rec = {"card": card, "eid": eid, "chain": chain, "peer": peer}
    try:
        code = rpc(url, "eth_getCode", [peer, "latest"])
        rec["code_bytes"] = (len(code) - 2) // 2
    except Exception as e:
        rec["code_err"] = str(e)[:100]
    sym = dec_str(call(url, peer, "0x" + sel("symbol()").hex()))
    tok = dec_addr(call(url, peer, "0x" + sel("token()").hex()))
    pr = call(url, peer, "0x" + (sel("peers(uint32)") + encode(["uint32"], [30101])).hex())
    rec["symbol"] = sym
    rec["token"] = tok
    rec["peer_30101"] = pr if isinstance(pr, str) and pr.startswith("0x") and len(pr) >= 66 else pr[:60]
    if tok and tok != peer:
        rec["kind"] = "adapter"
        rec["underlying"] = tok
        usym = dec_str(call(url, tok, "0x" + sel("symbol()").hex()))
        udec = call(url, tok, "0x" + sel("decimals()").hex())
        bal = call(url, tok, "0x" + (sel("balanceOf(address)") + encode(["address"], [peer])).hex())
        rec["underlying_symbol"] = usym
        try:
            rec["underlying_decimals"] = int(udec, 16) if isinstance(udec, str) and udec.startswith("0x") and udec != "0x" else None
        except Exception:
            rec["underlying_decimals"] = None
        try:
            rec["escrow_raw"] = str(int(bal, 16)) if isinstance(bal, str) and bal.startswith("0x") and bal != "0x" else bal[:60]
        except Exception:
            rec["escrow_raw"] = bal[:60]
    elif tok == peer:
        rec["kind"] = "burn-and-mint"
        bal = call(url, peer, "0x" + (sel("balanceOf(address)") + encode(["address"], [peer])).hex())
        rec["self_balance"] = bal[:66]
    else:
        rec["kind"] = "unknown"
    print(json.dumps(rec), flush=True)
    out.append(rec)
json.dump(out, open("peer_scan.json", "w"), indent=1)
