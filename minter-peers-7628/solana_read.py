#!/usr/bin/env python3
"""Re-run the Solana reads behind minter-peers-7628/README.md.

Reads the thirteen Solana peers of the #7628 tokens: the OFT program and its upgrade
authority, the launch splitter and its authority PDA, each token's OFT store, its type
(Native or Adapter), mint and mint authority, escrow and balance, tvl_ld, admin, pause
state, and its PeerConfig for Ethereum (eid 30101): the peer, the rate limiters and the
fee. Compares the result with solana.json.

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
    prog = b58d(want["program"]["address"])
    pa = acct(SOLANA_RPC, want["program"]["address"])
    pd_pub = b58e(pa[1][4:36])
    pd = acct(SOLANA_RPC, pd_pub)[1]
    up = b58e(pd[13:45]) if pd[12] else None
    if pd_pub != want["program"]["programdata"]:
        problems.append(f"programdata {pd_pub} != {want['program']['programdata']}")
    if up != want["program"]["upgrade_authority"]:
        problems.append(f"program upgrade authority {up} != {want['program']['upgrade_authority']}")
    sp = acct(SOLANA_RPC, want["splitter"]["program"])
    sp_pd_pub = b58e(sp[1][4:36])
    sp_pd = acct(SOLANA_RPC, sp_pd_pub)[1]
    sp_up = b58e(sp_pd[13:45]) if sp_pd[12] else None
    auth = b58e(find_pda(b"authority", b58d(want["splitter"]["program"])))
    if sp_pd_pub != want["splitter"]["programdata"]:
        problems.append(f"splitter programdata {sp_pd_pub} != {want['splitter']['programdata']}")
    if sp_up != want["splitter"]["upgrade_authority"]:
        problems.append(f"splitter upgrade authority {sp_up} != {want['splitter']['upgrade_authority']}")
    if auth != want["splitter"]["authority_pda"]:
        problems.append(f"splitter authority PDA {auth} != {want['splitter']['authority_pda']}")
    for eth, t in want["tokens"].items():
        a = acct(SOLANA_RPC, t["solana_oft_store"])
        if a is None:
            problems.append(f"{eth}: store not found")
            continue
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
        checks = {
            "owner_program": a[0], "oft_type_id": oft_type, "ld2sd_rate": ld2sd,
            "token_mint": token_mint, "token_escrow": token_escrow,
            "escrow_balance_raw": str(escrow_amt), "tvl_ld_raw": str(tvl),
            "admin": admin, "paused": paused, "pauser": pauser, "unpauser": unpauser,
            "default_fee_bps": fee, "mint_supply_raw": str(supply), "mint_decimals": decimals,
            "mint_authority": mint_auth,
        }
        for k, v in checks.items():
            if str(v) != str(t[k]):
                problems.append(f"{eth}.{k}: {v} != {t[k]}")
        pda = b58e(find_pda(b"Peer" + b58d(t["solana_oft_store"]) + (30101).to_bytes(4, "big"), prog))
        pc = acct(SOLANA_RPC, pda)
        if (pc is not None) != t["has_peer_config_30101"]:
            problems.append(f"{eth}: has_peer_config_30101 {pc is not None} != {t['has_peer_config_30101']}")
        if pc is not None:
            pcr = pc[1]
            peer_eth = "0x" + pcr[8:40].hex()
            o = 40
            n1 = int.from_bytes(pcr[o:o + 4], "little"); o += 4 + n1
            n2 = int.from_bytes(pcr[o:o + 4], "little"); o += 4 + n2
            outb = bool(pcr[o]); o += 1
            if outb:
                o += 32
            inb = bool(pcr[o]); o += 1
            if inb:
                o += 32
            fee_flag = bool(pcr[o]); o += 1
            fee_bps = int.from_bytes(pcr[o:o + 2], "little") if fee_flag else None
            if fee_flag:
                o += 2
            bump = pcr[o]
            for k, v in (("peer_30101", peer_eth), ("peer_bump", bump), ("fee_bps", fee_bps),
                         ("inbound_rate_limiter", inb), ("outbound_rate_limiter", outb)):
                if str(v) != str(t[k]) and not (k.endswith("rate_limiter") and t[k] is None and v is False):
                    problems.append(f"{eth}.{k}: {v} != {t[k]}")
            if t["peer_30101_is_eth_token"] != (peer_eth == "0x" + "00" * 12 + eth[2:].lower()):
                problems.append(f"{eth}: peer_30101_is_eth_token differs")
    print("solana:", "ok" if not problems else "DIFFERS", f"({len(want['tokens'])} stores)")
    for x in problems:
        print(" ", x)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
