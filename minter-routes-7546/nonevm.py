# Reads the non-EVM peers of routes.json: a Solana OFT Store (type, mint, escrow, tvl, admin, paused,
# pauser, unpauser) and its escrow token balance; a TON jetton wallet for the peer; a Sui OApp object.
# Endpoints: SOLANA_RPC, TON_API and SUI_GRAPHQL from the environment.
# Usage: python3 nonevm.py ROUTES_JSON
import base64, json, os, struct, sys, urllib.request

ALPH = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58e(b):
    n = int.from_bytes(b, "big")
    s = ""
    while n:
        n, r = divmod(n, 58)
        s = ALPH[r] + s
    return "1" * (len(b) - len(b.lstrip(b"\x00"))) + s


def post(url, body, timeout=30):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"content-type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read())


def solana(url, store_hex):
    store = b58e(bytes.fromhex(store_hex))
    r = post(url, {"jsonrpc": "2.0", "id": 1, "method": "getAccountInfo",
                   "params": [store, {"encoding": "base64"}]})["result"]["value"]
    d = base64.b64decode(r["data"][0])
    o = 8
    typ = d[o]; o += 1
    ld2sd = struct.unpack("<Q", d[o:o + 8])[0]; o += 8
    mint = b58e(d[o:o + 32]); o += 32
    escrow = b58e(d[o:o + 32]); o += 32
    endpoint = b58e(d[o:o + 32]); o += 32
    bump = d[o]; o += 1
    tvl = struct.unpack("<Q", d[o:o + 8])[0]; o += 8
    admin = b58e(d[o:o + 32]); o += 32
    fee = struct.unpack("<H", d[o:o + 2])[0]; o += 2
    paused = d[o]; o += 1
    t = d[o]; o += 1
    pauser = None if t == 0 else b58e(d[o:o + 32])
    if t:
        o += 32
    t = d[o]; o += 1
    unpauser = None if t == 0 else b58e(d[o:o + 32])
    try:
        v = post(url, {"jsonrpc": "2.0", "id": 1, "method": "getTokenAccountBalance",
                       "params": [escrow]})["result"]["value"]
        bal = f"{v['uiAmountString']} ({v['amount']})"
    except Exception:
        bal = "no token account"
    adm = post(url, {"jsonrpc": "2.0", "id": 1, "method": "getAccountInfo",
                     "params": [admin, {"encoding": "base64"}]})["result"]["value"]
    admdesc = "no account" if adm is None else f"owner {adm['owner']}, len {len(base64.b64decode(adm['data'][0]))}"
    print(f"  solana store {store} program {r['owner']} type {'Adapter' if typ else 'Native'} ld2sd {ld2sd} "
          f"mint {mint} escrow {escrow} tvl_ld {tvl} escrow_balance {bal} "
          f"admin {admin} ({admdesc}) paused {paused} pauser {pauser} unpauser {unpauser}")


def ton(api, peer_hex):
    owner = "0:" + peer_hex.upper()
    req = urllib.request.Request(f"{api}/jetton/wallets?owner_address={owner}&limit=10",
                                 headers={"user-agent": "curl/8"})
    r = json.load(urllib.request.urlopen(req, timeout=30))
    for w in r.get("jetton_wallets", []):
        meta = r.get("metadata", {}).get(w["jetton"], {}).get("token_info", [{}])[0]
        print(f"  ton jetton wallet {w['address']} balance {w['balance']} jetton {w['jetton']} "
              f"name {meta.get('name')} symbol {meta.get('symbol')}")


def sui(url, obj_hex):
    q = ('query($a: SuiAddress!) { object(address: $a) { address asMoveObject { contents { type { repr } '
         'json } } } }')
    r = post(url, {"query": q, "variables": {"a": "0x" + obj_hex}})["data"]["object"]["asMoveObject"]["contents"]
    j = r["json"]
    print(f"  sui object {obj_hex} type {r['type']['repr']} admin_cap {j.get('admin_cap')} "
          f"peers {j.get('peer', {}).get('peers', {}).get('size')} options {j.get('enforced_options', {}).get('options', {}).get('size')}")


def main():
    routes = json.load(open(sys.argv[1]))
    for app, rs in routes.items():
        print("==", app)
        for eid, r in sorted(rs.items(), key=lambda kv: int(kv[0])):
            e = int(eid)
            peer = r["peer"][2:]
            if e == 30168:
                solana(os.environ["SOLANA_RPC"], peer)
            elif e == 30343:
                ton(os.environ["TON_API"], peer)
            elif e == 30378:
                sui(os.environ["SUI_GRAPHQL"], peer)


if __name__ == "__main__":
    main()
