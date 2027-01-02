# For each lockbox peer: its peer for Ethereum (30101), token(), what it holds, owner(), and a call to its lzReceive
# as its endpoint with a message from the Ethereum app (all it holds, one unit more, another sender, not the endpoint).
# Public RPCs come from LayerZero's metadata. Usage: python3 homecheck.py
import json, os, time, urllib.request
from pathlib import Path
from eth_abi import encode
from Crypto.Hash import keccak

HERE = Path(__file__).resolve().parent
META = json.load(open(os.environ.get("LZ_META", HERE / "lzmeta.json")))
RP = {}
for key, v in META.items():
    for dep in v.get("deployments", []) or []:
        if str(dep.get("version")) == "2" and dep.get("eid"):
            RP[int(dep["eid"])] = [r["url"] for r in v.get("rpcs", []) if r.get("url", "").startswith("https")]
EXTRA = {30374: os.environ.get("SUBTENSOR_RPC", ""), 30266: os.environ.get("MERLIN_RPC", "")}
APPS = [
    ("BsuOFT", 30102, "0x92771d8fa26b8d019a3c13182a733e3110265a13", "0x5243c4961917c33d71f1c1765f2e87e9def2f741"),
    ("GlvToken_OFT", 30110, "0x8c92eae643040ff0fb65b423433001c176cb0bb6", "0x0bc5ab50fd581b34681a9be180179b1ef0b238c7"),
    ("MyOFT (TU)", 30102, "0xbd6f96d1563a18d116714ddfeda8b0faa7386d29", "0xbc9130608e553acee30e2d0d00963de43ae3c1e0"),
    ("MyOFT (vTAO)", 30374, "0x79ce842deaa61d7668a2f31d964502f0d777ba89", "0xe9f6d9898f9269b519e1435e6ebaff766c7f46bf"),
    ("RMNEREthereum", 30266, "0xdbf3d2a6acb69255e39d76ca1837850bfd88052b", "0x4fd67c2d9e8c4fdd9c66954bafe124ca50fc1819"),
]


def kecc(s):
    return keccak.new(digest_bits=256, data=s.encode()).digest()


def cd(sig, *v):
    i = sig.index("(")
    parts, depth, cur = [], 0, ""
    for ch in sig[i + 1:-1]:
        if ch == "," and depth == 0:
            parts.append(cur); cur = ""; continue
        depth += (ch == "(") - (ch == ")")
        cur += ch
    if cur:
        parts.append(cur)
    return "0x" + (kecc(sig)[:4] + encode(parts, list(v))).hex()


def rpc(url, calls, timeout=25):
    body = json.dumps([{"jsonrpc": "2.0", "id": i, "method": m, "params": p} for i, (m, p) in enumerate(calls)]).encode()
    out = json.load(urllib.request.urlopen(urllib.request.Request(url, body, {"content-type": "application/json", "user-agent": "curl/8"}), timeout=timeout))
    out = out if isinstance(out, list) else [out]
    return [r.get("result") for r in sorted(out, key=lambda r: r.get("id", 0))]


def call(url, to, data, fr=None):
    o = {"to": to, "data": data}
    if fr:
        o["from"] = fr
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": [o, "latest"]}).encode()
    try:
        r = json.loads(urllib.request.urlopen(urllib.request.Request(url, body, {"content-type": "application/json", "user-agent": "curl/8"}), timeout=30).read())
        return r.get("result"), r.get("error")
    except Exception as e:
        return None, str(e)


X = "0x00000000000000000000000000000000c7379001"
for name, eid, lock, eth in APPS:
    for url in ([EXTRA[eid]] if EXTRA.get(eid) else []) + RP.get(eid, [])[:8]:
        if not url:
            continue
        try:
            ep, tok, own, code, nat = rpc(url, [
                ("eth_call", [{"to": lock, "data": cd("endpoint()")}, "latest"]),
                ("eth_call", [{"to": lock, "data": cd("token()")}, "latest"]),
                ("eth_call", [{"to": lock, "data": cd("owner()")}, "latest"]),
                ("eth_getCode", [lock, "latest"]), ("eth_getBalance", [lock, "latest"])])
            if not ep or not tok:
                continue
            ep = "0x" + ep[-40:]; tok = "0x" + tok[-40:]
            sd = int(call(url, lock, cd("sharedDecimals()"))[0], 16)
            dec = int(call(url, tok, cd("decimals()"))[0], 16)
            bal = int(call(url, tok, cd("balanceOf(address)", lock))[0], 16)
            pb = call(url, lock, cd("peers(uint32)", 30101))[0]
            cap = bal // 10 ** (dec - sd)

            def rel(amount_sd, fr=ep, sender=eth):
                origin = (30101, bytes.fromhex(sender[2:].rjust(64, "0")), 10 ** 6)
                msg = bytes.fromhex(X[2:].rjust(64, "0")) + amount_sd.to_bytes(8, "big")
                return call(url, lock, cd("lzReceive((uint32,bytes32,uint64),bytes32,bytes,address,bytes)", origin, b"\1" * 32, msg, X, b""), fr)

            st = lambda r, e: "PAID" if r is not None else "refused: " + str(e)[:80]
            print(f"{name} eid {eid} lock {lock} block {int(rpc(url, [('eth_blockNumber', [])])[0], 16)} code {(len(code) - 2) // 2} "
                  f"peer back {bool(pb and pb[-40:].lower() == eth[2:].lower())} token {tok} decimals {dec} shared {sd} "
                  f"locked {bal / 10 ** dec} owner 0x{own[-40:]} | all {st(*rel(cap))} | +1 {st(*rel(cap + 1))} | "
                  f"other sender {st(*rel(cap, sender=X))} | not endpoint {st(*rel(cap, fr=X))}", flush=True)
            break
        except Exception:
            time.sleep(0.3)
    else:
        print(name, eid, lock, "no public RPC answered")
