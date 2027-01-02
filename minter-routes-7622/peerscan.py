# Reads each EVM peer in routes.json: its code, token(), that token's symbol and decimals, the peer's balance of the
# token, totalSupply() and localSupply(). Writes peers.json.
# Public RPCs come from LayerZero's metadata. Non-EVM peers are read by nonevm.py.
# Usage: LZ_META=lzmeta.json python3 peerscan.py routes.json > peers.json
import json, os, sys, time, urllib.request
from pathlib import Path
from eth_abi import decode

HERE = Path(__file__).resolve().parent
META = json.load(open(os.environ.get("LZ_META", HERE / "lzmeta.json")))
RP = {}
for key, v in META.items():
    for dep in v.get("deployments", []) or []:
        if str(dep.get("version")) == "2" and dep.get("stage") == "mainnet" and dep.get("eid"):
            RP[int(dep["eid"])] = (key, v.get("chainDetails", {}).get("chainType"),
                                   [r["url"] for r in v.get("rpcs", []) if r.get("url", "").startswith("https")])
SEL = {"token": "0xfc0c546a", "symbol": "0x95d89b41", "decimals": "0x313ce567", "totalSupply": "0x18160ddd",
       "localSupply": "0x1b06ce92", "balanceOf": "0x70a08231"}


def rpc(url, calls, timeout=25):
    body = json.dumps([{"jsonrpc": "2.0", "id": i, "method": m, "params": p} for i, (m, p) in enumerate(calls)]).encode()
    req = urllib.request.Request(url, body, {"content-type": "application/json", "user-agent": "curl/8"})
    out = json.load(urllib.request.urlopen(req, timeout=timeout))
    out = out if isinstance(out, list) else [out]
    return [r.get("result") for r in sorted(out, key=lambda r: r.get("id", 0))]


def call(to, data):
    return ("eth_call", [{"to": to, "data": data}, "latest"])


def addr(x):
    return "0x" + x[-40:].lower() if x and len(x) >= 66 else None


def num(x):
    return int(x, 16) if x and x != "0x" else None


def text(x):
    if not x or x == "0x" or len(x) < 130:
        return None
    b = bytes.fromhex(x[2:])
    off = int.from_bytes(b[:32], "big")
    ln = int.from_bytes(b[off:off + 32], "big")
    return b[off + 32:off + 32 + ln].decode("utf8", "replace")


def main():
    routes = json.load(open(sys.argv[1]))
    out = {}
    for slug, v in routes.items():
        peers = {}
        for eid, r in sorted(v["routes"].items(), key=lambda kv: int(kv[0])):
            name, ctype, rpcs = RP.get(int(eid), (str(eid), "?", []))
            if ctype != "evm":
                peers[eid] = {"chain": name, "chainType": ctype, "peer": "0x" + r["peer"][-40:]}
                continue
            peer = "0x" + r["peer"][-40:]
            got = None
            for url in rpcs[:12]:
                try:
                    tok, code = rpc(url, [call(peer, SEL["token"]), ("eth_getCode", [peer, "latest"])])
                    if code in (None, "0x"):
                        got = {"no_code": True}
                        break
                    if not tok or len(tok) < 66:
                        got = {"no_token": True}
                        break
                    tok = addr(tok)
                    if tok == peer:
                        res = rpc(url, [call(tok, SEL["symbol"]), call(tok, SEL["decimals"]), call(tok, SEL["totalSupply"]),
                                        call(tok, SEL["balanceOf"] + peer[2:].rjust(64, "0")), call(tok, SEL["localSupply"])])
                        got = {"peer": peer, "token": tok, "self": True, "code_len": len(code) // 2 - 1,
                               "symbol": text(res[0]), "decimals": num(res[1]), "total_supply": num(res[2]),
                               "peer_balance": num(res[3]), "local_supply": num(res[4])}
                    else:
                        res = rpc(url, [call(tok, SEL["symbol"]), call(tok, SEL["decimals"]), call(tok, SEL["totalSupply"]),
                                        call(tok, SEL["balanceOf"] + peer[2:].rjust(64, "0")), call(peer, SEL["localSupply"])])
                        got = {"peer": peer, "token": tok, "self": False, "code_len": len(code) // 2 - 1,
                               "symbol": text(res[0]), "decimals": num(res[1]), "total_supply": num(res[2]),
                               "peer_balance": num(res[3]), "local_supply": num(res[4])}
                    break
                except Exception:
                    time.sleep(0.3)
            peers[eid] = got or {"error": "no public RPC answered"}
            print(slug, eid, name, peers[eid], flush=True, file=sys.stderr)
        out[slug] = peers
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
