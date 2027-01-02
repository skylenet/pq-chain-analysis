#!/usr/bin/env python3
"""Re-run the Solana reads behind minter-peers-7577/README.md.

Reads the two Solana peers of the #7577 tokens and compares them with solana.json:
- USDeAD: the config PDA of its own program, its Token-2022 mint and mint authority.
- xavier: the OFT store, its program's upgrade authority, its escrow and balance, and the
  PeerConfig for Ethereum (eid 30101).

Only the Python standard library is used. Set SOLANA_RPC to a Solana JSON-RPC endpoint.
"""
import base64
import hashlib
import json
import os
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOLANA_RPC = os.environ.get("SOLANA_RPC")
ALPHA = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58e(b):
    n = int.from_bytes(b, "big")
    s = ""
    while n:
        n, r = divmod(n, 58)
        s = ALPHA[r] + s
    for x in b:
        if x == 0:
            s = "1" + s
        else:
            break
    return s


def b58d(s):
    n = 0
    for c in s:
        n = n * 58 + ALPHA.index(c)
    b = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    return b"\x00" * (len(s) - len(s.lstrip("1"))) + b


P = 2**255 - 19
D = (-121665 * pow(121666, P - 2, P)) % P


def is_on_curve(comp):
    y = int.from_bytes(comp, "little") & ((1 << 255) - 1)
    if y >= P:
        return False
    y2 = (y * y) % P
    x2 = ((y2 - 1) * pow((D * y2 + 1) % P, P - 2, P)) % P
    if x2 == 0:
        return True
    return pow(x2, (P - 1) // 2, P) == 1


def find_pda(seeds, program):
    for bump in range(255, -1, -1):
        h = hashlib.sha256(seeds + bytes([bump]) + program + b"ProgramDerivedAddress").digest()
        if not is_on_curve(h):
            return h
    raise RuntimeError("no pda")


def rpc(url, method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(url, data=body, headers={"content-type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=60).read().decode())


def acct(url, pub):
    r = rpc(url, "getAccountInfo", [pub, {"encoding": "base64", "commitment": "finalized"}])
    v = r["result"]["value"]
    return None if v is None else (v["owner"], base64.b64decode(v["data"][0]))


def program_upgrade_authority(url, program):
    pa = acct(url, program)[1]
    pd = b58e(pa[4:36])
    pda = acct(url, pd)[1]
    return pd, (b58e(pda[13:45]) if pda[12] else None)


def main():
    if not SOLANA_RPC:
        print("SOLANA_RPC not set; skipped")
        return 1
    want = json.loads((HERE / "solana.json").read_text())
    problems = []
    # USDeAD
    u = want["tokens"]["USDeAD"]
    got = {}
    store = acct(SOLANA_RPC, u["store"])
    got["store_owner"] = store[0]
    got["store_len"] = len(store[1])
    pd, auth = program_upgrade_authority(SOLANA_RPC, u["program"])
    got["programdata"] = pd
    got["upgrade_authority"] = auth
    m = acct(SOLANA_RPC, u["token_mint"])[1]
    got["mint_authority"] = b58e(m[4:36]) if int.from_bytes(m[0:4], "little") else None
    got["mint_decimals"] = m[44]
    got["mint_supply_raw"] = str(int.from_bytes(m[36:44], "little"))
    for k in ("store_owner", "store_len", "programdata", "upgrade_authority", "mint_authority",
              "mint_decimals", "mint_supply_raw"):
        exp = {"store_owner": u["program"]}.get(k, u.get(k))
        if str(got[k]) != str(exp):
            problems.append(f"USDeAD.{k}: {got[k]} != {exp}")
    # xavier
    x = want["tokens"]["xavier"]
    raw = acct(SOLANA_RPC, x["store"])[1]
    off = 8
    oft_type = raw[off]; off += 1
    ld2sd = int.from_bytes(raw[off:off + 8], "little"); off += 8
    token_mint = b58e(raw[off:off + 32]); off += 32
    token_escrow = b58e(raw[off:off + 32]); off += 32
    off += 32  # endpoint program
    off += 1   # bump
    tvl = int.from_bytes(raw[off:off + 8], "little"); off += 8
    admin = b58e(raw[off:off + 32]); off += 32
    off += 2   # default fee bps
    paused = bool(raw[off]); off += 1
    pf = raw[off]; off += 1
    pauser = b58e(raw[off:off + 32]) if pf else None; off += 32
    uf = raw[off]; off += 1
    unpauser = b58e(raw[off:off + 32]) if uf else None; off += 32
    esc = acct(SOLANA_RPC, token_escrow)[1]
    escrow_amt = int.from_bytes(esc[64:72], "little")
    prog = b58d(acct(SOLANA_RPC, x["store"])[0])
    pda = b58e(find_pda(b"Peer" + b58d(x["store"]) + (30101).to_bytes(4, "big"), prog))
    pc = acct(SOLANA_RPC, pda)[1]
    peer = "0x" + pc[8:40].hex()
    pd2, auth2 = program_upgrade_authority(SOLANA_RPC, x["program"])
    got = {
        "oft_type_id": oft_type, "ld2sd_rate": ld2sd, "token_mint": token_mint, "token_escrow": token_escrow,
        "tvl_ld_raw": str(tvl), "admin": admin, "paused": paused, "pauser": pauser, "unpauser": unpauser,
        "escrow_balance_raw": str(escrow_amt), "programdata": pd2, "upgrade_authority": auth2,
        "peer_30101": peer, "peer_30101_is_eth_token": peer == "0x" + "00" * 12 + x["eth_token"][2:].lower(),
    }
    for k, v in got.items():
        if str(v) != str(x[k]):
            problems.append(f"xavier.{k}: {v} != {x[k]}")
    print("solana:", "ok" if not problems else "DIFFERS")
    for p in problems:
        print(" ", p)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
