"""Read every LayerZero v2 route of the given cards at block 26,740,000 on Ethereum.

    ETH_RPC_URL=<node> uv run --with eth-abi --with pycryptodome python read.py <card.md> ...

Writes routes.json and prints one block per card: delegate, owner, and every chain with a peer set,
sorted by the fewest keys its verifiers need (closed routes last). eids.json maps each LayerZero v2
endpoint id to its chain name (LayerZero's published deployments metadata). Each route reads
peers(uint32) at the token, the endpoint's delegates(address), the token's owner(), the endpoint's
getReceiveLibrary(address,uint32), the library's getUlnConfig and getAppUlnConfig, and each
verifier's quorum(). A route is closed when its receive library is zero, it takes no verifiers, or a
required verifier has no code or no quorum.
"""
import json, os, re, sys, time, urllib.request
from eth_abi import encode, decode
from Crypto.Hash import keccak

NODE = os.environ["ETH_RPC_URL"]
BLOCK = hex(26740000)
EP = "0x1a44076050125825900e736c501f859c50fe728c"
MC = "0xca11bde05977b3631167028862be2a173976ca11"

def sel(sig):
    k = keccak.new(digest_bits=256); k.update(sig.encode()); return k.digest()[:4]

def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(NODE, body, {"Content-Type": "application/json"})
    for i in range(4):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180))
            if "error" in r: raise RuntimeError(str(r["error"])[:200])
            return r["result"]
        except Exception:
            if i == 3: raise
            time.sleep(1)

def ins_of(sig):
    i = sig.index("("); d = 0
    for j in range(i, len(sig)):
        if sig[j] == "(":
            d += 1
            if d == 1: start = j + 1
        elif sig[j] == ")":
            d -= 1
            if d == 0: return sig[start:j]
    raise ValueError(sig)

def enc(sig, args=()):
    ins = ins_of(sig)
    base = sig[:sig.index("(") + 1] + ins + ")"
    return sel(base) + (encode(ins.split(",") if ins else [], list(args)) if ins else b"")

def call(to, sig, args=(), block=BLOCK):
    return rpc("eth_call", [{"to": to, "data": "0x" + enc(sig, args).hex()}, block])

def dec(t, h):
    return decode([t], bytes.fromhex(h[2:]))[0]

def mc3(calls, block=BLOCK):
    arr = [(to, True, enc(sig, args)) for to, sig, args in calls]
    data = "0x" + (sel("aggregate3((address,bool,bytes)[])") + encode(["(address,bool,bytes)[]"], [arr])).hex()
    out = rpc("eth_call", [{"to": MC, "data": data}, block])
    return decode(["(bool,bytes)[]"], bytes.fromhex(out[2:]))[0]

def main():
    eids = {int(k): v for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "eids.json"))).items()}
    eid_list = sorted(eids)
    out = {}
    for c in sys.argv[1:]:
        s = open(c).read()
        addr = re.search(r'address: "(0x[0-9a-f]{40})"', s)[1]
        cid = re.search(r'^id: (\S+)', s, re.M)[1]
        calls = [(addr, "peers(uint32)(bytes32)", (e,)) for e in eid_list]
        res = mc3(calls)
        peers = {}
        for e, (ok, b) in zip(eid_list, res):
            if ok and len(b) == 32 and int.from_bytes(b, "big"):
                peers[e] = "0x" + b.hex()
        try:
            dl = call(EP, "delegates(address)(address)", (addr,))
            delegate = "0x" + dl[-40:] if len(dl) >= 42 else None
        except Exception:
            delegate = None
        try:
            ow = call(addr, "owner()(address)")
            owner = "0x" + ow[-40:] if len(ow) >= 42 else None
        except Exception:
            owner = None
        routes = []
        libs = mc3([(EP, "getReceiveLibrary(address,uint32)(address,bool)", (addr, e)) for e in peers])
        for e, (ok, b) in zip(sorted(peers), libs):
            lib, isdef = decode(["address", "bool"], b)
            if int(lib, 16) == 0:
                routes.append({"eid": e, "chain": eids.get(e), "peer": peers[e], "lib": None})
                continue
            u = call(lib, "getUlnConfig(address,uint32)((uint64,uint8,uint8,uint8,address[],address[]))", (addr, e))
            conf, rc, oc, ot, req, opt = dec("(uint64,uint8,uint8,uint8,address[],address[])", u)
            app = call(lib, "getAppUlnConfig(address,uint32)((uint64,uint8,uint8,uint8,address[],address[]))", (addr, e))
            appcfg = dec("(uint64,uint8,uint8,uint8,address[],address[])", app)
            dvns = list(req) + list(opt)
            qs = {}
            if dvns:
                qres = mc3([(d, "quorum()(uint64)", ()) for d in dvns])
                for d, (okq, bq) in zip(dvns, qres):
                    qs[d.lower()] = int.from_bytes(bq, "big") if okq else None
            rq = [(d.lower(), qs.get(d.lower())) for d in req]
            oq = [(d.lower(), qs.get(d.lower())) for d in opt]
            def dead(d, q):
                if q is None: return True
                if q == 0:
                    try: return rpc("eth_getCode", [d, BLOCK]) == "0x"
                    except Exception: return True
                return False
            closed = (int(lib, 16) == 0) or (rc == 0 and ot == 0) or any(dead(d, qs.get(d.lower())) for d in req)
            if closed:
                minkeys = None
            else:
                oqs = [q if (q is not None and not dead(d, q)) else 99 for d, q in oq]
                minkeys = sum(q if q is not None else 99 for _, q in rq) + sum(sorted(oqs)[:ot])
            routes.append({"eid": e, "chain": eids.get(e), "peer": peers[e], "lib": lib, "lib_isDefault": isdef,
                           "config": {"confirmations": conf, "requiredCount": rc, "optionalCount": oc, "optionalThreshold": ot,
                                      "required": rq, "optional": oq},
                           "app_config": {"confirmations": appcfg[0], "requiredCount": appcfg[1], "optionalCount": appcfg[2],
                                          "optionalThreshold": appcfg[3], "required": [x.lower() for x in appcfg[4]],
                                          "optional": [x.lower() for x in appcfg[5]]},
                           "min_keys": minkeys, "closed": closed})
        routes.sort(key=lambda r: (r["closed"], r["min_keys"] if r["min_keys"] is not None else 10**6))
        out[cid] = {"address": addr, "delegate": delegate, "owner": owner, "peers": peers, "routes": routes}
        weak = min((r["min_keys"] for r in routes if r.get("min_keys") is not None), default=None)
        print(cid, addr, "delegate", delegate, "owner", owner, "routes", len(routes), "weakest", weak, flush=True)
        for r in routes:
            print("  ", r["eid"], r["chain"], r["peer"], "lib", r.get("lib"), "min", r.get("min_keys"), "closed" if r.get("closed") else "open",
                  "cfg", r.get("config", {}).get("requiredCount"), r.get("config", {}).get("optionalCount"),
                  r.get("config", {}).get("optionalThreshold"),
                  "req", r.get("config", {}).get("required"), "opt", r.get("config", {}).get("optional"), flush=True)
    json.dump(out, open("routes.json", "w"), indent=1)

if __name__ == "__main__":
    main()
