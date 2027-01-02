"""What each peer of the four Ethereum contracts holds and pays out, read on its own chain (public RPCs)."""
import json, time, urllib.request
from Crypto.Hash import keccak
from eth_abi import encode, decode

A = json.load(open("addr.json")); X = "0x9999999999999999999999999999999999999999"
EP = "0x1a44076050125825900e736c501f859c50fe728c"


def sel(sig):
    s = sig.split(")(")[0] + ")" if ")(" in sig else sig
    h = keccak.new(digest_bits=256); h.update(s.encode()); return "0x" + h.hexdigest()[:8]


def rpc(u, m, p):
    for _ in range(3):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(
                u, json.dumps({"jsonrpc": "2.0", "id": 1, "method": m, "params": p}).encode(),
                {"content-type": "application/json", "user-agent": "Mozilla/5.0"}), timeout=30).read())
            if "result" in r or "error" in r:
                return r
        except Exception:
            time.sleep(1)
    return {}


def call(u, to, sig, args="", fr=None):
    d = {"to": to, "data": sel(sig) + args}
    if fr:
        d["from"] = fr
    return rpc(u, "eth_call", [d, "latest"]).get("result")


def ad(r): return "0x" + r[-40:] if r and len(r) >= 66 else None


def sdec(r):
    try: return decode(["string"], bytes.fromhex(r[2:]))[0] if r else None
    except Exception: return r


def b32(a): return bytes.fromhex(a[2:].rjust(64, "0"))


def test_payout(u, peer, eth_app, eid, bal, dec, shared):
    sd = bal // 10 ** (dec - shared)
    def lz(amount_sd, src_peer, fr):
        msg = b32(X) + amount_sd.to_bytes(8, "big")
        data = sel("lzReceive((uint32,bytes32,uint64),bytes32,bytes,address,bytes)") + encode(
            ["(uint32,bytes32,uint64)", "bytes32", "bytes", "address", "bytes"],
            [(30101, b32(src_peer), 10 ** 6), b"\1" * 32, msg, X, b""]).hex()
        d = {"to": peer, "from": fr, "data": data}
        r = rpc(u, "eth_call", [d, "latest"])
        return "PAID" if r.get("result") is not None else "refused: " + str(r.get("error"))[:110]
    return {"all it locks": lz(sd, eth_app, EP), "one unit more": lz(sd + 1, eth_app, EP),
            "another sender": lz(sd, X, EP), "not the endpoint": lz(sd, eth_app, X)}


for p in A["peers"]:
    u = p["rpc"]; peer = p["peer"]; card = A["cards"][p["card"]]
    b = rpc(u, "eth_blockNumber", []).get("result")
    code = rpc(u, "eth_getCode", [peer, "latest"]).get("result", "0x")
    cb = (len(code) - 2) // 2
    if cb == 0:
        print(p["card"], p["chain"], peer, "NO CODE"); continue
    ep = ad(call(u, peer, "endpoint()")); tok = ad(call(u, peer, "token()"))
    ap = call(u, peer, "approvalRequired()"); sd = call(u, peer, "sharedDecimals()")
    back = call(u, peer, "peers(uint32)", encode(["uint32"], [30101]).hex())
    own = ad(call(u, peer, "owner()")); twin = ad(call(u, peer, "TWIN_TOKEN()"))
    tk = tok if tok and tok != "0x" + "0" * 40 else None
    line = [p["card"], p["chain"], "block", str(int(b, 16) if b else "?"), "peer", peer, "code", str(cb)]
    if tk:
        sym = sdec(call(u, tk, "symbol()")); dec = int(call(u, tk, "decimals()") or "0x0", 16)
        sup = int(call(u, tk, "totalSupply()") or "0x0", 16)
        bal = int(call(u, tk, "balanceOf(address)", encode(["address"], [peer]).hex()) or "0x0", 16)
        kind = "self mint/burn" if tk == peer else "TwinBridgeAdapter burn/mint" if twin else "OFTAdapter lock/unlock"
        line += ["kind", kind, "token", tk, sym, "holds", str(bal), "supply", str(sup), "peerBack", str(back[-40:] if back else None), "owner", str(own)]
        print(" ".join(line), flush=True)
        if kind == "OFTAdapter lock/unlock":
            res = test_payout(u, peer, card["eth_app"], p["eid"], bal, dec, int(sd or "0x0", 16))
            print("  payout:", res, flush=True)
    else:
        nat = int(rpc(u, "eth_getBalance", [peer, "latest"]).get("result", "0x0"), 16)
        line += ["kind", "native OFT lock/unlock", "holds", str(nat), "peerBack", str(back[-40:] if back else None), "owner", str(own)]
        print(" ".join(line), flush=True)
