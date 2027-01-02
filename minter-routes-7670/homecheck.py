# For each EVM lockbox peer: its peer for Ethereum (30101), token(), what it holds, owner(), a call to its lzReceive
# as its endpoint with a message from the Ethereum app (all it holds, one unit more, another sender, not the endpoint),
# and setPeer(30101, 0) from its owner and from another account.
# Public RPCs come from LayerZero's metadata. Usage: LZ_META=lzmeta.json python3 homecheck.py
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
APPS = [
    ("AeonOFT", 30102, "0xfd77a1413898957adb02c3b10188c61427214bf1", "0xa46818964e4fe610f377fa46546e9f595201a849"),
    ("CethRemoteOFT", 30416, "0x53b91b8fc9948c947be42784155a32d78302ffff", "0x2c46d3428b858167c040e7bc6314ced1e4addf56"),
    ("ShareOFT", 30367, "0xa1c3fb3f648b0c143d0bc5957c894766d9c9e434", "0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345"),
    ("ZeitFiShareOFT", 30109, "0x8f389ac2373bd42d17dfe62bb9410f9196de3ac4", "0xead3dde48c04ccc32dc8d0b74dc961ce237b3ca1"),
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
    for url in RP.get(eid, [])[:12]:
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

            def st(r, e):
                return "PAID" if r is not None else "refused: " + str(e)[:80]

            ownaddr = "0x" + own[-40:]
            sp_own, sp_err = call(url, lock, cd("setPeer(uint32,bytes32)", 30101, b"\0" * 32), ownaddr)
            sp_oth, _ = call(url, lock, cd("setPeer(uint32,bytes32)", 30101, b"\0" * 32), X)
            print(f"{name} eid {eid} lock {lock} block {int(rpc(url, [('eth_blockNumber', [])])[0], 16)} code {(len(code) - 2) // 2} "
                  f"peer back {bool(pb and pb[-40:].lower() == eth[2:].lower())} token {tok} decimals {dec} shared {sd} "
                  f"locked {bal / 10 ** dec} owner {ownaddr} | all {st(*rel(cap))} | +1 {st(*rel(cap + 1))} | "
                  f"other sender {st(*rel(cap, sender=X))} | not endpoint {st(*rel(cap, fr=X))} | "
                  f"setPeer from owner {'PASS' if sp_own is not None else 'refused: ' + str(sp_err)[:60]} | "
                  f"from another {'PASS' if sp_oth is not None else 'refused'}", flush=True)
            break
        except Exception:
            time.sleep(0.3)
    else:
        print(name, eid, lock, "no public RPC answered")
