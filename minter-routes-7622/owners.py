# Reads who can change each app's verifiers: owner() and the endpoint's delegate, whether each is a contract or a
# plain account, its transaction count, a Safe's threshold, owners and their nonces, and a setConfig call from the
# delegate and from another account (and a setDelegate call from the owner where the owner is not the delegate).
# Writes owners.json. Usage: ETH_RPC_URL=<node> python3 owners.py BLOCK routes.json > owners.json
import json, os, sys, time, urllib.request
from eth_abi import decode, encode
from Crypto.Hash import keccak

RPC = os.environ["ETH_RPC_URL"]
ENDPOINT = "0x1a44076050125825900e736c501f859c50fe728c"
OTHER = "0x1111111111111111111111111111111111111111"
SEL = lambda s: "0x" + keccak.new(digest_bits=256, data=s.encode()).hexdigest()[:8]


def rpc(method, params, tries=4):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for k in range(tries):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(RPC, body, {"content-type": "application/json"}), timeout=120).read())
            if "error" in r:
                raise RuntimeError(r["error"])
            return r["result"]
        except RuntimeError as e:
            if k == tries - 1:
                return {"error": str(e)}
            time.sleep(1)
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(1)


def call(to, data, fr=None, block=None):
    tx = {"to": to, "data": data}
    if fr:
        tx["from"] = fr
    r = rpc("eth_call", [tx, block])
    return r


def addr(x):
    return "0x" + x[-40:].lower() if isinstance(x, str) and len(x) >= 66 else None


def u(x):
    return int(x, 16) if isinstance(x, str) and x.startswith("0x") and x != "0x" else None


def addrs(x):
    if not isinstance(x, str) or x == "0x":
        return None
    b = bytes.fromhex(x[2:])
    off = int.from_bytes(b[:32], "big")
    ln = int.from_bytes(b[off:off + 32], "big")
    return ["0x" + b[off + 32 + 32 * i + 12:off + 32 + 32 * i + 32].hex() for i in range(ln)]


_INFO = {}


def info(who, block):
    if not who:
        return None
    if who in _INFO:
        return _INFO[who]
    code = rpc("eth_getCode", [who, block])
    code_len = len(bytes.fromhex(code[2:])) if isinstance(code, str) else None
    d = {"address": who, "code_len": code_len, "nonce": u(rpc("eth_getTransactionCount", [who, block]))}
    if code_len:
        oo = call(who, SEL("owner()"), block=block)
        d["owner"] = addr(oo) if isinstance(oo, str) else None
        th = call(who, SEL("getThreshold()"), block=block)
        d["threshold"] = u(th) if isinstance(th, str) else None
        ow = call(who, SEL("getOwners()"), block=block)
        d["owners"] = addrs(ow) if isinstance(ow, str) else None
        if d["owners"]:
            d["owner_nonces"] = {o: u(rpc("eth_getTransactionCount", [o, block])) for o in d["owners"]}
            nested = {}
            for o in d["owners"]:
                c = rpc("eth_getCode", [o, block])
                if isinstance(c, str) and len(c) > 2:
                    n = {"code_len": len(bytes.fromhex(c[2:])), "nonce": u(rpc("eth_getTransactionCount", [o, block]))}
                    t = call(o, SEL("getThreshold()"), block=block)
                    if isinstance(t, str):
                        n["threshold"] = u(t)
                        no = call(o, SEL("getOwners()"), block=block)
                        n["owners"] = addrs(no) if isinstance(no, str) else None
                        if n["owners"]:
                            n["owner_nonces"] = {x: u(rpc("eth_getTransactionCount", [x, block])) for x in n["owners"]}
                    nested[o] = n
            if nested:
                d["nested"] = nested
    _INFO[who] = d
    return d


def main():
    block = hex(int(sys.argv[1]))
    routes = json.load(open(sys.argv[2]))
    out = {}
    for slug, v in routes.items():
        app = v["address"]
        owner = addr(call(app, SEL("owner()"), block=block))
        deleg = addr(call(ENDPOINT, SEL("delegates(address)") + app[2:].rjust(64, "0"), block=block))
        d = {"address": app, "owner": owner, "delegate": deleg, "owner_info": info(owner, block), "delegate_info": info(deleg, block)}
        eid, r = sorted(v["routes"].items(), key=lambda kv: int(kv[0]))[0]
        cfg = call(r["lib"], "0x43ea4fa9" + app[2:].rjust(64, "0") + int(eid).to_bytes(32, "big").hex(), block=block)
        if isinstance(cfg, str) and len(cfg) > 130:
            config = bytes.fromhex(cfg[2:])
            data = "0x6dbd9f90" + encode(["address", "address", "(uint32,uint32,bytes)[]"],
                                         [app, r["lib"], [(int(eid), 2, config)]]).hex()
            sw = {"eid": int(eid), "data": data}
            for who in (deleg, OTHER):
                res = call(ENDPOINT, data, fr=who, block=block)
                sw[("from_delegate" if who == deleg else "from_other")] = ("0x" if res == "0x" else res if isinstance(res, dict) else res)
            d["switch"] = sw
        if owner and deleg and owner != deleg and owner not in ("0x" + "0" * 40, "0x" + "0" * 36 + "dead") and d["owner_info"] and not d["owner_info"]["code_len"]:
            data = "0xca5eb5e1" + encode(["address"], [owner]).hex()
            od = {"data": data}
            for who in (owner, OTHER):
                res = call(app, data, fr=who, block=block)
                od[("from_owner" if who == owner else "from_other")] = ("0x" if res == "0x" else res if isinstance(res, dict) else res)
            d["owner_setdelegate"] = od
        # proxy admin for a transparent proxy
        admin = rpc("eth_getStorageAt", [app, "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc", block])
        if admin and int(admin, 16) != 0:
            adm = "0x" + rpc("eth_getStorageAt", [app, "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103", block])[-40:]
            d["proxy_admin"] = adm
            d["proxy_admin_info"] = info(adm, block)
        out[slug] = d
        print(slug, owner, deleg, "switch", d.get("switch", {}).get("from_delegate"), "other", d.get("switch", {}).get("from_other"),
              "ownset", d.get("owner_setdelegate", {}).get("from_owner"), flush=True, file=sys.stderr)
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
