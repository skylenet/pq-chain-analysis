#!/usr/bin/env python3
"""Re-run the Ethereum and EVM-peer reads behind minter-peers-7613/README.md.

Reads, for the fifteen #7613 tokens, every peer set on Ethereum at block 26,740,000
(peers(uint32) over chain ids 30000 to 31000 through Multicall3), then on each EVM
peer's own chain: token(), the token's balance of the peer and localSupply() when it
has one. Compares the result with peers.json.

Set ETH_RPC_URL to an Ethereum node that serves state at block 26,740,000, and RPC_FILE
to a JSON file mapping each chain id to a chain RPC endpoint (not committed). Needs
eth-abi and pycryptodome. The Solana peers are read by solana_read.py, the Hedera
peer by hedera_read.py.
"""
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

from Crypto.Hash import keccak
from eth_abi import decode, encode

HERE = Path(__file__).resolve().parent
ETH = os.environ.get("ETH_RPC_URL")
RPC_FILE = os.environ.get("RPC_FILE")
BLOCK = 26740000
MC = "0xcA11bde05977b3631167028862bE2a173976CA11"
EIDS = list(range(30000, 31001))
SKIP = {30168, 30321, 30316}


def sel(sig):
    k = keccak.new(digest_bits=256)
    k.update(sig.encode())
    return "0x" + k.hexdigest()[:8]


def post(url, body):
    req = urllib.request.Request(url, json.dumps(body).encode(),
                                 {"content-type": "application/json", "User-Agent": "curl/8"})
    for attempt in range(4):
        try:
            return json.loads(urllib.request.urlopen(req, timeout=120).read().decode())
        except Exception:
            if attempt == 3:
                raise
            time.sleep(3 * (attempt + 1))


def rpc(url, method, params):
    r = post(url, {"jsonrpc": "2.0", "id": 1, "method": method, "params": params})
    if "error" in r:
        raise RuntimeError(r["error"])
    return r["result"]


def pad(x):
    return x[2:].lower().rjust(64, "0")


def main():
    if not ETH or not RPC_FILE:
        print("ETH_RPC_URL and RPC_FILE must be set")
        return 1
    rpcs = {int(k): v for k, v in json.loads(Path(RPC_FILE).read_text()).items()}
    want = json.loads((HERE / "peers.json").read_text())
    problems = []
    for cid, t in want["tokens"].items():
        app = t["app"]
        arr = [(app, True, bytes.fromhex((sel("peers(uint32)") + encode(["uint32"], [e]).hex())[2:])) for e in EIDS]
        data = sel("aggregate3((address,bool,bytes)[])") + encode(["(address,bool,bytes)[]"], [arr]).hex()
        res = decode(["(bool,bytes)[]"], bytes.fromhex(rpc(ETH, "eth_call", [{"to": MC, "data": data}, hex(BLOCK)])[2:]))[0]
        peers = {e: "0x" + b.hex() for e, (ok, b) in zip(EIDS, res) if ok and len(b) >= 32 and int.from_bytes(b, "big")}
        exp = {}
        for p in t["peers"]:
            peer = p["peer"] if p["eid"] == 30168 else "0x" + "00" * 12 + p["peer"][2:].lower()
            exp[p["eid"]] = peer
        if peers != exp:
            problems.append(f"{cid}: peers {sorted(peers)} != {sorted(exp)}")
        for p in t["peers"]:
            eid = p["eid"]
            if eid in SKIP:
                continue
            url = ETH if eid == 30101 else rpcs.get(eid)
            if not url:
                problems.append(f"{cid}.{eid}: no RPC in RPC_FILE")
                continue
            peer = p["peer"]
            try:
                if p.get("wop_balance"):
                    bal = rpc(url, "eth_call", [{"to": p["token"], "data": "0x70a08231" + pad(peer)}, "latest"])
                    got_bal = str(int(bal, 16)) if isinstance(bal, str) and bal not in ("0x", "") else None
                    if got_bal != p["balance_raw"]:
                        problems.append(f"{cid}.{eid}: balance {got_bal} != {p['balance_raw']}")
                    continue
                code = rpc(url, "eth_getCode", [peer, "latest"])
                if p.get("code_bytes") is not None and (len(code) - 2) // 2 != p["code_bytes"]:
                    problems.append(f"{cid}.{eid}: code bytes {(len(code) - 2) // 2} != {p['code_bytes']}")
                if p.get("reading") == "no code on this chain":
                    if code != "0x":
                        problems.append(f"{cid}.{eid}: expected no code, got {(len(code) - 2) // 2} bytes")
                    continue
                tok = rpc(url, "eth_call", [{"to": peer, "data": "0xfc0c546a"}, "latest"])
                got_tok = "0x" + tok[-40:] if isinstance(tok, str) and len(tok) >= 66 else None
                if got_tok != p.get("token"):
                    problems.append(f"{cid}.{eid}: token() {got_tok} != {p.get('token')}")
                    continue
                bal = rpc(url, "eth_call", [{"to": got_tok, "data": "0x70a08231" + pad(peer)}, "latest"])
                got_bal = str(int(bal, 16)) if isinstance(bal, str) and bal not in ("0x", "") else None
                if got_bal != p.get("balance_raw"):
                    problems.append(f"{cid}.{eid}: balance {got_bal} != {p.get('balance_raw')}")
                try:
                    ls = rpc(url, "eth_call", [{"to": peer, "data": "0x1b06ce92"}, "latest"])
                    got_ls = str(int(ls, 16)) if isinstance(ls, str) and ls not in ("0x", "") else None
                except Exception:
                    got_ls = None
                if got_ls != p.get("localSupply_raw"):
                    problems.append(f"{cid}.{eid}: localSupply {got_ls} != {p.get('localSupply_raw')}")
            except Exception as e:
                problems.append(f"{cid}.{eid}: not read ({str(e)[:60]})")
    print("evm peers:", "ok" if not problems else "DIFFERS")
    for x in problems:
        print(" ", x)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
