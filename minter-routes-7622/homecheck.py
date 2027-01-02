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
    ("BaseOFT", 30255, "0x2eb21db64587a1dbce7334413f01c0ddb394ceaf", "0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34"),
    ("LSD", 30102, "0xe18d27ec06dfa5f46dc1f97f367bc583e258af7e", "0x7e5ed3c8b3b58e963a2c1871aa950cad1b357d7b"),
    ("MellowOFT (rstFRAX)", 30255, "0x24e6d68a553ba3146e10cdb06e9db996cea2bbba", "0xf85932ace734e3cf04b5c2a6cb7b10f44014ecb9"),
    ("MidasLzMintBurnOFTAdapter", 30390, "0x01859189cf84b01efc545bbf2ca1e130cee134ad", "0xb97e7987b38c360ea5613c26d999304ddfc8d417"),
    ("OFTBurnMint (Morph)", 30322, "0xbcd43a419dbcd62cc97eeaee63f33dc20ebad12a", "0xb2e605d64d3a5c7aca48d98c9da7965b98172837"),
    ("StoneBTCLayerZeroAdapter (BSC)", 30102, "0x2b1d947f995cdad9ee38aed2096c75fcbb47ec8d", "0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d"),
    ("StoneBTCLayerZeroAdapter (Scroll)", 30214, "0x061b9977d71c9d88830a8b9a828f100769504692", "0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d"),
    ("TipsTokenOFT", 30102, "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b", "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"),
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
