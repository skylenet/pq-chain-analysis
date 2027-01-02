# Reads each EVM peer of the apps given: token(), the token's balance of the peer and localSupply().
# Public RPCs come from LayerZero's metadata. Non-EVM peers are read by nonevm.py.
# Usage: python3 peerscan.py ROUTES_JSON APP...
# ROUTES_JSON is {"app": {"eid": {"peer": "0x..."}}} as lz2routes.py reads.
import json, os, sys, time, urllib.request
from pathlib import Path
from eth_abi import decode

HERE = Path(__file__).resolve().parent
META = json.load(open(os.environ.get("LZ_META", HERE / "lzmeta.json")))
RP = {}
for key, v in META.items():
    for dep in v.get("deployments", []) or []:
        if str(dep.get("version")) == "2" and dep.get("eid"):
            RP[int(dep["eid"])] = (key, v.get("chainDetails", {}).get("chainType"),
                                   [r["url"] for r in v.get("rpcs", []) if r.get("url", "").startswith("https")])


def rpc(url, calls, timeout=25):
    body = json.dumps([{"jsonrpc": "2.0", "id": i, "method": m, "params": p} for i, (m, p) in enumerate(calls)]).encode()
    req = urllib.request.Request(url, body, {"content-type": "application/json", "user-agent": "curl/8"})
    out = json.load(urllib.request.urlopen(req, timeout=timeout))
    out = out if isinstance(out, list) else [out]
    return [r.get("result") for r in sorted(out, key=lambda r: r.get("id", 0))]


def call(to, data, tag="latest"):
    return ("eth_call", [{"to": to, "data": data}, tag])


def w(x):
    return x[2:].rjust(64, "0")


def main():
    routes = json.load(open(sys.argv[1]))
    for app in sys.argv[2:]:
        print("==", app)
        for eid, r in sorted(routes[app].items(), key=lambda kv: int(kv[0])):
            e = int(eid)
            name, ctype, rpcs = RP.get(e, (str(e), "?", []))
            peer32 = r["peer"]
            if ctype != "evm":
                print(f"  {name} ({e}) peer {peer32}: not an EVM chain")
                continue
            peer = "0x" + peer32[-40:]
            got = None
            for url in rpcs[:8]:
                try:
                    t, code = rpc(url, [call(peer, "0xfc0c546a"), ("eth_getCode", [peer, "latest"])])
                    if t is None or len(t) < 66:
                        got = (url, None, None, None); break
                    tok = "0x" + t[-40:]
                    bal, ls = rpc(url, [call(tok, "0x70a08231" + w(peer)), call(peer, "0x1b06ce92")])
                    got = (url, tok, int(bal, 16) if bal and bal != "0x" else None, int(ls, 16) if ls and ls != "0x" else None)
                    break
                except Exception:
                    time.sleep(0.3)
            if not got:
                print(f"  {name} ({e}) peer {peer}: no public RPC answered")
                continue
            _, tok, bal, ls = got
            if tok is None:
                print(f"  {name} ({e}) peer {peer}: no contract code")
                continue
            kind = "burns and mints (token() is the peer itself)" if tok == peer else ("lockbox: holds the token" if bal else "another token, balance 0")
            print(f"  {name} ({e}) peer {peer} token {tok} balance {bal} localSupply {ls}: {kind}")


if __name__ == "__main__":
    main()
