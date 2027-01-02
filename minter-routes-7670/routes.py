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
    "aeonoft": "0xa46818964e4fe610f377fa46546e9f595201a849",
    "cethremoteoft": "0x2c46d3428b858167c040e7bc6314ced1e4addf56",
    "creatorshareoft": "0xe7e44b29e966e3f77ef491fef0f663573fd74626",
    "fusddirect": "0x45ca451066e9c9d8434cc1f11588ef34d70f11e7",
    "gomeoft": "0xa9ad92b1116cc8dfc8f3fc0f7bdc27f00bfacbfe",
    "omnidragon": "0x69ccc6724ee86868986c8605f286895ce7777777",
    "onemoneymintburnoftadapter": "0x82745c4c9810ccd5ba83d77c983670363d21b4b1",
    "sefosoft": "0xb984cddb5ed31e9e30b033726cd6602e87a6279f",
    "shareoft": "0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345",
    "vaulttoken": "0xd3441df8f6400f00ddea78e5d34dd32e3850438e",
    "wbtcoft": "0x545f0c651652f202a61c156e5a0845dead138d4e",
    "zeitfishareoft": "0xead3dde48c04ccc32dc8d0b74dc961ce237b3ca1",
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
