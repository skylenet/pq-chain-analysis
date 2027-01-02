#!/usr/bin/env python3
"""Re-run the reads behind minter-homes/solana-pangea-37/README.md.

Solana: the OFT program, each token's OFT store, escrow, mint and its PeerConfigs.
Ethereum: the send-home eth_calls in send-home.json at block 26,740,000.
BNB Chain: the XANGEA send-home eth_call with the recorded state override (needs BNB_RPC).
Only the Python standard library is used.
"""
import base64, hashlib, json, os, sys, time, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
SOLANA_RPC = os.environ.get("SOLANA_RPC")
ALPHA = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
def b58e(b):
    n = int.from_bytes(b, "big"); s = ""
    while n: n, r = divmod(n, 58); s = ALPHA[r] + s
    for x in b:
        if x == 0: s = "1" + s
        else: break
    return s
def b58d(s):
    n = 0
    for c in s: n = n * 58 + ALPHA.index(c)
    b = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    return b"\x00" * (len(s) - len(s.lstrip("1"))) + b
P = 2**255 - 19
D = (-121665 * pow(121666, P - 2, P)) % P
def is_on_curve(comp):
    y = int.from_bytes(comp, "little") & ((1 << 255) - 1)
    if y >= P: return False
    y2 = (y * y) % P
    x2 = ((y2 - 1) * pow((D * y2 + 1) % P, P - 2, P)) % P
    if x2 == 0: return True
    return pow(x2, (P - 1) // 2, P) == 1
def find_pda(seeds, program):
    for bump in range(255, -1, -1):
        h = hashlib.sha256(seeds + bytes([bump]) + program + b"ProgramDerivedAddress").digest()
        if not is_on_curve(h): return h
    raise RuntimeError("no pda")
def rpc(url, method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for k in range(6):
        try:
            req = urllib.request.Request(url, data=body, headers={"content-type": "application/json", "user-agent": "curl/8"})
            out = json.loads(urllib.request.urlopen(req, timeout=60).read().decode())
            time.sleep(0.2)
            return out
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and k < 5:
                time.sleep(2 * (k + 1)); continue
            raise
def solana_acct(pub):
    r = rpc(SOLANA_RPC, "getAccountInfo", [pub, {"encoding": "base64", "commitment": "finalized"}])
    v = r["result"]["value"]
    return None if v is None else (v["owner"], base64.b64decode(v["data"][0]))
def decode_pc(d):
    o = 8; peer = "0x" + d[o:o + 32].hex(); o += 32
    for _ in range(2):
        n = int.from_bytes(d[o:o + 4], "little"); o += 4 + n
    def opt(fn):
        nonlocal o
        t = d[o]; o += 1
        return None if t == 0 else fn()
    def rl():
        nonlocal o
        x = (int.from_bytes(d[o:o + 8], "little"), int.from_bytes(d[o + 8:o + 16], "little"), int.from_bytes(d[o + 16:o + 24], "little")); o += 40
        return x
    out = opt(rl); inb = opt(rl); fee = opt(lambda: int.from_bytes(d[o:o + 2], "little"))
    return peer, out, inb, fee
def read_solana():
    if not SOLANA_RPC:
        print("solana: SOLANA_RPC not set; skipped"); return True
    want = json.loads((HERE / "solana.json").read_text())
    prog = want["program"]["address"]; program = b58d(prog)
    pa = solana_acct(prog); pd_pub = b58e(pa[1][4:36]); pd = solana_acct(pd_pub)
    problems = []
    if (b58e(pd[1][13:45]) if pd[1][12] else None) != want["program"]["upgrade_authority"]:
        problems.append("program upgrade authority changed")
    for sym, t in want["tokens"].items():
        store = t["solana_oft_store"]; a = solana_acct(store); raw = a[1]
        o = 8; typ = raw[o]; o += 1
        ld2sd = int.from_bytes(raw[o:o + 8], "little"); o += 8
        mint = b58e(raw[o:o + 32]); o += 32
        escrow = b58e(raw[o:o + 32]); o += 32
        o += 32 + 1
        tvl = int.from_bytes(raw[o:o + 8], "little"); o += 8
        admin = b58e(raw[o:o + 32]); o += 32
        fee = int.from_bytes(raw[o:o + 2], "little"); o += 2
        paused = bool(raw[o]); o += 1
        pf = raw[o]; o += 1; pauser = b58e(raw[o:o + 32]) if pf else None; o += 32
        uf = raw[o]; o += 1; unpauser = b58e(raw[o:o + 32]) if uf else None; o += 32
        esc = solana_acct(escrow); esc_amt = int.from_bytes(esc[1][64:72], "little")
        checks = {"oft_type": "Adapter" if typ == 1 else "Native", "ld2sd_rate": ld2sd, "token_mint": mint,
                  "token_escrow": escrow, "escrow_balance_raw": str(esc_amt), "tvl_ld_raw": str(tvl),
                  "admin": admin, "paused": paused, "pauser": pauser, "unpauser": unpauser,
                  "escrow_mint_matches": b58e(esc[1][:32]) == mint, "escrow_owner_is_store": b58e(esc[1][32:64]) == store}
        for eid in (30101, 30102, 30184, 30416):
            pda = b58e(find_pda(b"Peer" + b58d(store) + eid.to_bytes(4, "big"), program))
            pc = solana_acct(pda)
            key = f"peer_{eid}"
            if pc:
                peer, outrl, inrl, pcfee = decode_pc(pc[1])
                checks[key] = peer; checks[f"inbound_{eid}"] = inrl; checks[f"outbound_{eid}"] = outrl; checks[f"fee_{eid}"] = pcfee
            else:
                checks[key] = None
        for k, v in checks.items():
            if k in t and str(v) != str(t[k]):
                problems.append(f"{sym}.{k}: {v} != {t[k]}")
    print("solana:", "ok" if not problems else "DIFFERS", f"({len(want['tokens'])} stores)")
    for p in problems: print(" ", p)
    return not problems
def read_eth():
    url = os.environ.get("ETH_RPC_URL")
    if not url:
        print("eth: ETH_RPC_URL not set; skipped"); return True
    want = json.loads((HERE / "send-home.json").read_text()); block = hex(want["block"]); ok = True
    for name, c in want["calls"].items():
        for kind in ("quote", "send"):
            tx = {"to": c[kind]["to"], "from": c[kind]["from"], "data": c[kind]["data"]}
            if kind == "send": tx["value"] = hex(c[kind]["value"])
            r = rpc(url, "eth_call", [tx, block]); same = r.get("result") == c[kind]["result"]; ok = ok and same
            print(f"eth {name} {kind}:", "ok" if same else f"DIFFERS {str(r)[:120]}")
    return ok
def read_bnb():
    url = os.environ.get("BNB_RPC")
    if not url:
        print("bnb: BNB_RPC not set; skipped"); return True
    want = json.loads((HERE / "send-home.json").read_text()); ok = True
    for name, c in want["bnb_calls"].items():
        for kind in ("quote", "send"):
            tx = {"to": c[kind]["to"], "from": c[kind]["from"], "data": c[kind]["data"]}
            if kind == "send": tx["value"] = hex(c[kind]["value"])
            params = [tx, "latest"] + ([c[kind]["state_override"]] if kind == "send" else [])
            r = rpc(url, "eth_call", params); same = r.get("result") == c[kind]["result"]; ok = ok and same
            print(f"bnb {name} {kind}:", "ok" if same else f"DIFFERS {str(r)[:120]}")
    return ok
if __name__ == "__main__":
    good = read_solana() and read_eth() and read_bnb()
    sys.exit(0 if good else 1)
