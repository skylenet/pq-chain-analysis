#!/usr/bin/env python3
"""Read the Hedera lockbox of QAIT (the peer for eid 30316) and write hedera.json.

Set HEDERA_RPC to a Hedera JSON-RPC endpoint. Only the Python standard library is used.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = os.environ.get("HEDERA_RPC")
CONNECTOR = "0x00000000000000000000000000000000009c1fcc"
TOKEN = "0x0000000000000000000000000000000000992f8e"
ENDPOINT = "0x3A73033C0b1407574C76BdBAc67f126f6b4a9AA9"
ETH_TOKEN = "0x2c9a0895a18c6ba7404e86bc5aec0518f859181a"
PAD = "000000000000000000000000"


def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(URL, data=body, headers={"content-type": "application/json", "User-Agent": "curl/8"})
    r = json.loads(urllib.request.urlopen(req, timeout=60).read().decode())
    if "error" in r:
        raise RuntimeError(r["error"])
    return r["result"]


def call(to, data):
    return rpc("eth_call", [{"to": to, "data": data}, "latest"])


def word(h):
    return "0x" + h[2:].rjust(64, "0")


def addr(h):
    return "0x" + h[-40:].lower()


def dsym(h):
    b = bytes.fromhex(h[2:])
    try:
        off = int.from_bytes(b[:32], "big")
        ln = int.from_bytes(b[off:off + 32], "big")
        return b[off + 32:off + 32 + ln].decode("utf8", "replace")
    except Exception:
        return b[:32].rstrip(b"\0").decode("utf8", "replace")


def main():
    if not URL:
        print("HEDERA_RPC not set")
        return 1
    code = rpc("eth_getCode", [CONNECTOR, "latest"])
    tok = addr(call(CONNECTOR, "0xfc0c546a"))
    peer = addr(call(CONNECTOR, "0xbb0b6a53" + "0000000000000000000000000000000000000000000000000000000000007595"))
    owner = addr(call(CONNECTOR, "0x8da5cb5b"))
    delegate = addr(call(ENDPOINT, "0x587cde1e" + CONNECTOR[2:].rjust(64, "0")))
    bal = int(call(tok, "0x70a08231" + CONNECTOR[2:].rjust(64, "0")), 16)
    sym = dsym(call(tok, "0x95d89b41"))
    dec = int(call(tok, "0x313ce567"), 16)
    sup = int(call(tok, "0x18160ddd"), 16)
    try:
        call(CONNECTOR, "0x53d4fe33")  # rateLimiter()
        limiter = True
    except Exception:
        limiter = False
    try:
        call(CONNECTOR, "0x83732411" + "0000000000000000000000000000000000000000000000000000000000007595")
        limcfg = True
    except Exception:
        limcfg = False
    got = {
        "connector": CONNECTOR, "connector_code_bytes": (len(code) - 2) // 2,
        "token": tok, "token_symbol": sym, "token_decimals": dec, "token_supply_raw": str(sup),
        "balance_raw": str(bal), "balance_ui": str(bal / 10 ** dec),
        "peer_30101": peer, "peer_30101_is_eth_token": peer == ETH_TOKEN,
        "owner": owner, "owner_code_bytes": (len(rpc("eth_getCode", [owner, "latest"])) - 2) // 2,
        "endpoint_delegate": delegate, "rate_limiter": limiter, "rate_limit_config": limcfg,
    }
    if "--write" in sys.argv or not (HERE / "hedera.json").exists():
        got["note"] = ("the QAIT HTS Connector on Hedera: an OFT adapter that locks QAIT and pays it out on an "
                       "inbound message from the peer 0x2c9a0895; no rate limiter")
        (HERE / "hedera.json").write_text(json.dumps(got, indent=1))
        print("wrote hedera.json", got["balance_ui"], sym, "peer", peer)
        return 0
    want = json.loads((HERE / "hedera.json").read_text())
    problems = [f"{k}: {got[k]} != {want[k]}" for k in got if k in want and str(got[k]) != str(want[k])]
    if not problems:
        print("hedera: ok", got["balance_ui"], sym, "peer", peer)
        return 0
    print("hedera: DIFFERS")
    for p in problems:
        print(" ", p)
    return 1


if __name__ == "__main__":
    sys.exit(main())
