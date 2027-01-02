# Reads the Solana peers of routes.json: an OFT Store (type, mint, escrow, tvl, admin, paused, pauser, unpauser),
# its escrow token balance, the mint, the program and its upgrade authority, and its PeerConfig for every route eid
# and for Ethereum (30101). Writes solana.json.
# Endpoint: SOLANA_RPC. Usage: SOLANA_RPC=<url> python3 nonevm.py routes.json > solana.json
import base64, hashlib, json, os, struct, sys, urllib.request

ALPH = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58e(b):
    n = int.from_bytes(b, "big")
    s = ""
    while n:
        n, r = divmod(n, 58)
        s = ALPH[r] + s
    return "1" * (len(b) - len(b.lstrip(b"\x00"))) + s


def b58d(s):
    n = 0
    for c in s:
        n = n * 58 + ALPH.index(c)
    b = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    return b"\x00" * (len(s) - len(s.lstrip("1"))) + b


def post(url, body, timeout=30):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"content-type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read())


P = 2 ** 255 - 19
D = (-121665 * pow(121666, P - 2, P)) % P


def on_curve(comp):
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
        if not on_curve(h):
            return h


def sol(url, method, params, tries=4):
    for k in range(tries):
        try:
            r = post(url, {"jsonrpc": "2.0", "id": 1, "method": method, "params": params})
            if "error" in r:
                raise RuntimeError(r["error"])
            return r["result"]
        except Exception:
            if k == tries - 1:
                raise


def acct(url, pub):
    r = sol(url, "getAccountInfo", [pub, {"encoding": "base64", "commitment": "finalized"}])["value"]
    return None if r is None else (r["owner"], base64.b64decode(r["data"][0]))


def main():
    url = os.environ["SOLANA_RPC"]
    routes = json.load(open(sys.argv[1]))
    out = {}
    for app, v in routes.items():
        for eid, r in sorted(v["routes"].items(), key=lambda kv: int(kv[0])):
            if r["chainType"] != "solana":
                continue
            store = b58e(bytes.fromhex(r["peer"][2:]))
            a = acct(url, store)
            s = {"store": store, "eid": int(eid)}
            if a:
                s["program"] = a[0]
                raw = a[1]
                o = 8
                s["oft_type"] = raw[o]; o += 1
                s["ld2sd"] = struct.unpack("<Q", raw[o:o + 8])[0]; o += 8
                s["token_mint"] = b58e(raw[o:o + 32]); o += 32
                s["token_escrow"] = b58e(raw[o:o + 32]); o += 32
                s["endpoint"] = b58e(raw[o:o + 32]); o += 32
                o += 1
                s["tvl_ld"] = struct.unpack("<Q", raw[o:o + 8])[0]; o += 8
                s["admin"] = b58e(raw[o:o + 32]); o += 32
                s["fee_bps"] = struct.unpack("<H", raw[o:o + 2])[0]; o += 2
                s["paused"] = bool(raw[o]); o += 1
                f = raw[o]; o += 1
                s["pauser"] = b58e(raw[o:o + 32]) if f else None; o += 32
                f = raw[o]; o += 1
                s["unpauser"] = b58e(raw[o:o + 32]) if f else None; o += 32
                esc = acct(url, s["token_escrow"])
                s["escrow_owner"] = esc[0] if esc else None
                s["escrow_mint"] = b58e(esc[1][:32]) if esc else None
                s["escrow_balance"] = int.from_bytes(esc[1][64:72], "little") if esc else None
                mint = acct(url, s["token_mint"])
                if mint:
                    s["mint_authority"] = b58e(mint[1][4:36])
                    s["mint_supply"] = int.from_bytes(mint[1][36:44], "little")
                    s["mint_decimals"] = mint[1][44]
                adm = acct(url, s["admin"])
                s["admin_account"] = None if adm is None else {"owner": adm[0], "len": len(adm[1])}
                prog = acct(url, s["program"])
                s["program_owner"] = prog[0] if prog else None
                if prog and prog[0] == "BPFLoaderUpgradeab1e11111111111111111111111":
                    pdata = b58e(prog[1][4:36])
                    pd = acct(url, pdata)
                    s["programdata"] = pdata
                    if pd:
                        s["programdata_len"] = len(pd[1])
                        s["upgrade_authority"] = b58e(pd[1][13:45]) if pd[1][12] else None
                program = b58d(s["program"])
                pcs = {}
                for e in [30101] + [int(x) for x in routes[app]["routes"]]:
                    pda = find_pda(b"Peer" + b58d(store) + e.to_bytes(4, "big"), program)
                    pc = acct(url, b58e(pda))
                    pcs[str(e)] = ("0x" + pc[1][8:40].hex()) if pc else None
                s["peerconfigs"] = pcs
                s["peer_30101"] = pcs["30101"]
                s["peer_30101_is_eth"] = pcs["30101"] == "0x" + "00" * 12 + v["address"][2:]
            out[app] = s
            print(app, json.dumps(s)[:400], flush=True, file=sys.stderr)
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
