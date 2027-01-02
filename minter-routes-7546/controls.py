# Home-chain stop controls: the BSU token's paused(), unpause() from its owner Safe and from another account;
# setPeer(30101, 0) on each lockbox from its owner and from another account.
# Public RPCs come from LayerZero's metadata; SubTensor EVM and Merlin come from SUBTENSOR_RPC and MERLIN_RPC.
# Usage: python3 controls.py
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
X = "0x00000000000000000000000000000000c7379001"
CASES = [
    ("BSU token paused()", 30102, "0x1aecab957bad4c6e36dd29c3d3bb470c4c29768a", "paused()", []),
    ("BSU token unpause from Safe", 30102, "0x1aecab957bad4c6e36dd29c3d3bb470c4c29768a", "unpause()", [], "0x625248f6ad86798dfa6d7202c43426f5ddbc2bbf"),
    ("BSU token unpause from another", 30102, "0x1aecab957bad4c6e36dd29c3d3bb470c4c29768a", "unpause()", [], X),
    ("BSU lockbox setPeer from Safe", 30102, "0x92771d8fa26b8d019a3c13182a733e3110265a13", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], "0x9a7517afc6f9f2cecf5867f7e58e31975ea2e085"),
    ("BSU lockbox setPeer from another", 30102, "0x92771d8fa26b8d019a3c13182a733e3110265a13", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], X),
    ("GLV lockbox setPeer from owner", 30110, "0x8c92eae643040ff0fb65b423433001c176cb0bb6", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], "0x8d1d2e24ec641edc6a1ebe0f3ae7af0ebc573e0d"),
    ("GLV lockbox setPeer from another", 30110, "0x8c92eae643040ff0fb65b423433001c176cb0bb6", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], X),
    ("TU lockbox setPeer from owner", 30102, "0xbd6f96d1563a18d116714ddfeda8b0faa7386d29", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], "0xf9b6e6aebec71bc20febc39d200ddee071c008a9"),
    ("TU lockbox setPeer from another", 30102, "0xbd6f96d1563a18d116714ddfeda8b0faa7386d29", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], X),
    ("vTAO lockbox setPeer from owner", 30374, "0x79ce842deaa61d7668a2f31d964502f0d777ba89", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], "0xd716bfc71f274e6a3aab6c6adf1e062d1e0160f0"),
    ("vTAO lockbox setPeer from another", 30374, "0x79ce842deaa61d7668a2f31d964502f0d777ba89", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], X),
    ("RMNER lockbox owner()", 30266, "0xdbf3d2a6acb69255e39d76ca1837850bfd88052b", "owner()", []),
    ("RMNER lockbox setPeer from owner", 30266, "0xdbf3d2a6acb69255e39d76ca1837850bfd88052b", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], "0xffda4f634120e0f9e56228db99475d61b5238a20"),
    ("RMNER lockbox setPeer from another", 30266, "0xdbf3d2a6acb69255e39d76ca1837850bfd88052b", "setPeer(uint32,bytes32)", [30101, b"\x00" * 32], X),
]


def cd(sig, vals):
    i = sig.index("(")
    parts, depth, cur = [], 0, ""
    for ch in sig[i + 1:-1]:
        if ch == "," and depth == 0:
            parts.append(cur); cur = ""; continue
        depth += (ch == "(") - (ch == ")")
        cur += ch
    if cur:
        parts.append(cur)
    return "0x" + (keccak.new(digest_bits=256, data=sig.encode()).digest()[:4] + encode(parts, vals)).hex()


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


for label, eid, to, sig, vals, *fr in CASES:
    data = cd(sig, vals)
    for url in ([EXTRA[eid]] if EXTRA.get(eid) else []) + RP.get(eid, [])[:8]:
        if not url:
            continue
        res, err = call(url, to, data, fr[0] if fr else None)
        if res is not None or (err and isinstance(err, dict)):
            out = res if res is not None else "reverted: " + str(err.get("data", err))[:70]
            print(f"{label}: {out}")
            break
        time.sleep(0.3)
    else:
        print(f"{label}: no public RPC answered")
