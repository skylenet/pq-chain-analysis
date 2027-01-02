#!/usr/bin/env python3
"""Re-run the Solana reads behind minter-peers-7613/README.md.

Reads the two Solana peers of the #7613 tokens (ofttoken9seeded-b5ead284 and
zenbtcoftadapter-67c4fb7c): the OFT store, its owner program and upgrade authority,
its mint and mint authority, its escrow and balance, its admin, pause state and its
PeerConfig for Ethereum (eid 30101). Compares the result with solana.json.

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


def main():
    if not SOLANA_RPC:
        print("SOLANA_RPC not set")
        return 1
    want = json.loads((HERE / "solana.json").read_text())
    problems = []
    for cid, t in want["tokens"].items():
        a = acct(SOLANA_RPC, t["store"])
        if a is None:
            problems.append(f"{cid}: store not found")
            continue
        program = a[0]
        raw = a[1]
        off = 8
        oft_type = raw[off]; off += 1
        ld2sd = int.from_bytes(raw[off:off + 8], "little"); off += 8
        token_mint = b58e(raw[off:off + 32]); off += 32
        token_escrow = b58e(raw[off:off + 32]); off += 32
        off += 32
        off += 1
        tvl = int.from_bytes(raw[off:off + 8], "little"); off += 8
        admin = b58e(raw[off:off + 32]); off += 32
        fee = int.from_bytes(raw[off:off + 2], "little"); off += 2
        paused = bool(raw[off]); off += 1
        pf = raw[off]; off += 1
        pauser = b58e(raw[off:off + 32]) if pf else None; off += 32
        uf = raw[off]; off += 1
        unpauser = b58e(raw[off:off + 32]) if uf else None; off += 32
        esc = acct(SOLANA_RPC, token_escrow)
        escrow_amt = int.from_bytes(esc[1][64:72], "little")
        m = acct(SOLANA_RPC, token_mint)
        mraw = m[1]
        mint_auth = b58e(mraw[4:36]) if int.from_bytes(mraw[0:4], "little") else None
        supply = int.from_bytes(mraw[36:44], "little")
        decimals = mraw[44]
        prog = b58d(program)
        pa = acct(SOLANA_RPC, program)[1]
        pd_pub = b58e(pa[4:36])
        pd = acct(SOLANA_RPC, pd_pub)[1]
        upgrade_auth = b58e(pd[13:45]) if pd[12] else None
        pda = b58e(find_pda(b"Peer" + b58d(t["store"]) + (30101).to_bytes(4, "big"), prog))
        praw = acct(SOLANA_RPC, pda)[1]
        o = 8
        peer_address = "0x" + praw[o:o + 32].hex(); o += 32

        def rdvec(r, o):
            n = int.from_bytes(r[o:o + 4], "little"); o += 4
            return r[o:o + n], o + n

        _, o = rdvec(praw, o)
        _, o = rdvec(praw, o)

        def rdopt(r, o):
            tag = r[o]; o += 1
            if tag:
                rl = {"capacity": int.from_bytes(r[o:o + 8], "little"),
                      "tokens": int.from_bytes(r[o + 8:o + 16], "little"),
                      "refill_per_second": int.from_bytes(r[o + 16:o + 24], "little"),
                      "last_refill_time": int.from_bytes(r[o + 24:o + 32], "little")}
                return rl, o + 32
            return None, o

        out_rl, o = rdopt(praw, o)
        in_rl, o = rdopt(praw, o)
        ft = praw[o]; o += 1
        fee_bps = int.from_bytes(praw[o:o + 2], "little") if ft else None
        got = {
            "program": program, "programdata": pd_pub, "upgrade_authority": upgrade_auth,
            "store_len": len(raw), "oft_type_id": oft_type, "ld2sd_rate": ld2sd,
            "token_mint": token_mint, "token_escrow": token_escrow,
            "mint_decimals": decimals, "mint_supply_raw": str(supply), "mint_authority": mint_auth,
            "escrow_balance_raw": str(escrow_amt), "tvl_ld_raw": str(tvl),
            "admin": admin, "paused": paused, "pauser": pauser, "unpauser": unpauser,
            "default_fee_bps": fee, "peer_config_30101_pda": pda, "peer_30101": peer_address,
            "peer_30101_is_eth_token": peer_address == "0x" + "00" * 12 + t["eth_oapp"][2:],
            "inbound_rate_limiter": in_rl, "outbound_rate_limiter": out_rl, "fee_bps": fee_bps,
        }
        for k, v in got.items():
            if k in t and str(v) != str(t[k]):
                problems.append(f"{cid}.{k}: {v} != {t[k]}")
    print("solana:", "ok" if not problems else "DIFFERS", f"({len(want['tokens'])} stores)")
    for p in problems:
        print(" ", p)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
