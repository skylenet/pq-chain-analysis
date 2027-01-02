#!/usr/bin/env python3
"""Re-run the send-home eth_calls behind minter-peers-7628/send-home.json.

An ordinary OFT send from the Uniswap v4 PoolManager (a holder with ETH) to Solana
(dstEid 30168), 1,000 tokens, no options, no state override, at block 26,740,000, for
the two Adapter tokens (ETHTEST and DOCK). Compares the quote and send results with
send-home.json. Set ETH_RPC_URL to an Ethereum node. Needs eth-abi and pycryptodome.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

from Crypto.Hash import keccak
from eth_abi import decode, encode

HERE = Path(__file__).resolve().parent
ETH = os.environ.get("ETH_RPC_URL")


def sel(sig):
    k = keccak.new(digest_bits=256)
    k.update(sig.encode())
    return "0x" + k.hexdigest()[:8]


def rpc(url, method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(url, data=body, headers={"content-type": "application/json"})
    r = json.loads(urllib.request.urlopen(req, timeout=120).read().decode())
    if "error" in r:
        raise RuntimeError(r["error"])
    return r["result"]


def main():
    if not ETH:
        print("ETH_RPC_URL not set")
        return 1
    want = json.loads((HERE / "send-home.json").read_text())
    block = hex(want["block"])
    ok = True
    for name, c in want["calls"].items():
        q = rpc(ETH, "eth_call", [{"to": c["token"], "from": c["quote"]["from"], "data": c["quote"]["data"]}, block])
        same = q == c["quote"]["result"]
        ok = ok and same
        print(f"{name} quote:", "ok" if same else f"DIFFERS {q[:80]}")
        s = rpc(ETH, "eth_call", [{"to": c["token"], "from": c["send"]["from"], "value": hex(c["send"]["value"]),
                                   "data": c["send"]["data"]}, block])
        same = s == c["send"]["result"]
        ok = ok and same
        print(f"{name} send:", "ok" if same else f"DIFFERS {s[:80]}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
