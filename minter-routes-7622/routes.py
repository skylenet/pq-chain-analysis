# Every open route of the LayerZero v2 apps given: every v2 mainnet eid in LayerZero's metadata with a peer set at
# the block, its receive library, its ULN config and the fewest keys its verifiers need. Writes routes.json.
# Usage: ETH_RPC_URL=<node> python3 routes.py BLOCK > routes.json
# Needs lzmeta.json beside this file (LayerZero's metadata, https://metadata.layerzero-api.com/v1/metadata).
# Reads go through Multicall3, one eth_call per batch.
import json, os, sys, time, urllib.request
from pathlib import Path
from eth_abi import decode, encode
from Crypto.Hash import keccak

HERE = Path(__file__).resolve().parent
META = json.load(open(os.environ.get("LZ_META", HERE / "lzmeta.json")))
RPC = os.environ["ETH_RPC_URL"]
SEL = lambda s: "0x" + keccak.new(digest_bits=256, data=s.encode()).hexdigest()[:8]
MC = "0xcA11bde05977b3631167028862bE2a173976CA11"
ENDPOINT = "0x1a44076050125825900e736c501f859c50fe728c"
CHAINS = {}
for key, v in META.items():
    for dep in v.get("deployments", []) or []:
        if dep.get("version") == 2 and dep.get("stage") == "mainnet" and dep.get("eid"):
            CHAINS[int(dep["eid"])] = (key, v.get("chainDetails", {}).get("chainType"))
EIDS = sorted(e for e in CHAINS if e < 40000 and e != 30101)
APPS = {
    "baseoft": "0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34",
    "cdcsol": "0xa5fad32b0cd62a5d211c556399ff51d09891f54f",
    "heliocoin": "0xf08796ebaae828a0131ddcc90488064c77dca749",
    "lsd": "0x7e5ed3c8b3b58e963a2c1871aa950cad1b357d7b",
    "mellowoft-57a013ac": "0x57a013ac2a8790d3133f151f22a16ff2ac68627f",
    "mellowoft-f85932ac": "0xf85932ace734e3cf04b5c2a6cb7b10f44014ecb9",
    "midaslzmintburnoftadapter": "0xb97e7987b38c360ea5613c26d999304ddfc8d417",
    "novacrossassit": "0xb081f7e880ccd4988fe415b7d79fdf03972328b8",
    "oftburnmint": "0xb2e605d64d3a5c7aca48d98c9da7965b98172837",
    "pharosoft": "0xed11b975352072379416d307ec26cb90917163b2",
    "stonebtclayerzeroadapter": "0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d",
    "tipstokenoft": "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b",
    "undead": "0x349e08c9ef98ba3e1398c19a469bc6942f64a32f",
    "xombol": "0xc064a35898d69f2c84d0094c603985ba1490a52b",
}


def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for attempt in range(4):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(RPC, body, {"content-type": "application/json"}), timeout=180).read())
            if "error" in r:
                raise RuntimeError(r["error"])
            return r["result"]
        except RuntimeError:
            raise
        except Exception:
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))


def mc(calls, block):
    """calls: [(to, data)] -> [(ok, ret)]"""
    data = SEL("aggregate3((address,bool,bytes)[])") + encode(["(address,bool,bytes)[]"], [[(t, True, bytes.fromhex(d.removeprefix("0x"))) for t, d in calls]]).hex()
    r = rpc("eth_call", [{"to": MC, "data": data}, block])
    return decode(["(bool,bytes)[]"], bytes.fromhex(r[2:]))[0]


def pad_addr(a):
    return "0" * 24 + a[2:].lower()


def pad_u32(n):
    return hex(n)[2:].zfill(64)


def main():
    block = hex(int(sys.argv[1]))
    out = {}
    for slug, app in APPS.items():
        calls = [(app, SEL("peers(uint32)") + pad_u32(eid)) for eid in EIDS]
        res = mc(calls, block)
        routes = {}
        for eid, (ok, ret) in zip(EIDS, res):
            if ok and len(ret) >= 32 and int.from_bytes(ret, "big") != 0:
                routes[eid] = {"eid": eid, "peer": "0x" + ret[-32:].hex()}
        calls = [(ENDPOINT, SEL("getReceiveLibrary(address,uint32)") + pad_addr(app) + pad_u32(eid)) for eid in routes]
        res = mc(calls, block)
        for eid, (ok, ret) in zip(list(routes), res):
            if ok and len(ret) >= 64:
                routes[eid]["lib"] = "0x" + ret[12:32].hex()
                routes[eid]["isDefault"] = bool(int.from_bytes(ret[32:64], "big"))
            else:
                routes[eid]["lib"] = None
        calls = [(r["lib"], "0x43ea4fa9" + pad_addr(app) + pad_u32(eid)) for eid, r in routes.items() if r["lib"]]
        order = [eid for eid, r in routes.items() if r["lib"]]
        res = mc(calls, block)
        dvns = set()
        for eid, (ok, ret) in zip(order, res):
            r = routes[eid]
            if ok and len(ret) > 0:
                conf, rc, oc, ot, req, opt = decode(["uint64", "uint8", "uint8", "uint8", "address[]", "address[]"], ret[32:])
                r.update({"confirmations": conf, "requiredCount": rc, "optionalCount": oc, "optionalThreshold": ot,
                          "required": [a.lower() for a in req], "optional": [a.lower() for a in opt]})
                dvns.update(a.lower() for a in list(req) + list(opt))
        dvns = sorted(dvns)
        res = mc([(d, SEL("quorum()")) for d in dvns], block)
        q = {}
        for d, (ok, ret) in zip(dvns, res):
            q[d] = {"quorum": int.from_bytes(ret, "big") if ok and len(ret) >= 32 else 99}
        keep = {}
        for eid, r in routes.items():
            if "required" not in r:
                continue
            req, opt, ot = r["required"], r["optional"], r["optionalThreshold"]
            keys = sum(q[d]["quorum"] for d in req) + sum(sorted(q[d]["quorum"] for d in opt)[:ot]) if ot <= len(opt) else 99
            chain, ctype = CHAINS.get(eid, (str(eid), "?"))
            keep[str(eid)] = {
                "eid": eid, "chain": chain, "chainType": ctype, "peer": r["peer"], "lib": r["lib"],
                "isDefault": r["isDefault"], "confirmations": r["confirmations"],
                "requiredCount": r["requiredCount"], "optionalCount": r["optionalCount"],
                "optionalThreshold": ot, "required": req, "optional": opt,
                "dvns": [{"dvn": d, **q[d]} for d in req + opt], "min_keys": keys,
            }
        out[slug] = {"address": app, "routes": keep}
        print(slug, len(keep), "routes", flush=True, file=sys.stderr)
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
