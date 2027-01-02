# Every open route of the LayerZero v2 apps given: every v2 mainnet eid in LayerZero's metadata with a peer set at
# the block, its receive library, its ULN config and the fewest keys its verifiers need.
# Usage: ETH_RPC_URL=<node> python3 lz2routes.py BLOCK ADDRESS... > routes.txt
# Needs lzmeta.json beside this file (LayerZero's metadata, https://metadata.layerzero-api.com/v1/metadata).
import json, os, sys, time, urllib.request
from pathlib import Path
from eth_abi import decode
from Crypto.Hash import keccak

HERE = Path(__file__).resolve().parent
META = json.load(open(os.environ.get("LZ_META", HERE / "lzmeta.json")))
RPC = os.environ["ETH_RPC_URL"]
SEL = lambda s: "0x" + keccak.new(digest_bits=256, data=s.encode()).hexdigest()[:8]
CHAINS = {}
for key, v in META.items():
    for dep in v.get("deployments", []) or []:
        if dep.get("version") == 2 and dep.get("stage") == "mainnet" and dep.get("eid"):
            CHAINS[int(dep["eid"])] = (key, v.get("chainDetails", {}).get("chainType"))
EIDS = sorted(e for e in CHAINS if e < 40000 and e != 30101)


def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for attempt in range(3):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(RPC, body, {"content-type": "application/json"}), timeout=120).read())
            if "error" in r:
                raise RuntimeError(r["error"])
            return r["result"]
        except RuntimeError:
            raise
        except Exception:
            if attempt == 2:
                raise
            time.sleep(1)


def call(to, data, block):
    try:
        return rpc("eth_call", [{"to": to, "data": data}, block])
    except RuntimeError:
        return None


def pad_addr(a):
    return "0" * 24 + a[2:].lower()


def pad_u32(n):
    return hex(n)[2:].zfill(64)


def main():
    block = hex(int(sys.argv[1]))
    endpoint = "0x1a44076050125825900e736c501f859c50fe728c"
    for app in [a.lower() for a in sys.argv[2:]]:
        rows = []
        for eid in EIDS:
            peer = call(app, SEL("peers(uint32)") + pad_u32(eid), block)
            if not peer or peer == "0x" + "0" * 64:
                continue
            libret = call(endpoint, SEL("getReceiveLibrary(address,uint32)") + pad_addr(app) + pad_u32(eid), block)
            if not libret or len(libret) < 130:
                continue
            lib = "0x" + libret[26:66]
            cfg = call(lib, "0x43ea4fa9" + pad_addr(app) + pad_u32(eid), block)
            if not cfg or len(cfg) <= 130:
                continue
            conf, rc, oc, ot, req, opt = decode(["uint64", "uint8", "uint8", "uint8", "address[]", "address[]"], bytes.fromhex(cfg[2 + 64:]))
            q = {}
            for dvn in list(req) + list(opt):
                r = call(dvn, SEL("quorum()"), block)
                q[dvn] = int(r, 16) if r and r.startswith("0x") and r != "0x" else 99
            keys = sum(q[d] for d in req) + sum(sorted(q[d] for d in opt)[:ot]) if ot <= len(opt) else 99
            rows.append((keys, eid, "0x" + peer[-64:], conf, rc, oc, ot, req, opt, q))
        print(f"== {app}")
        for keys, eid, peer, conf, rc, oc, ot, req, opt, q in sorted(rows):
            chain, ctype = CHAINS.get(eid, (str(eid), "?"))
            rs = ", ".join(f"{d[:10]} q{q[d]}" for d in req)
            os_ = ", ".join(f"{d[:10]} q{q[d]}" for d in opt)
            print(f"  keys {keys} eid {eid} {chain} ({ctype}) peer {peer} conf {conf} required {rc} [{rs}] optional {ot}/{oc} [{os_}]")


if __name__ == "__main__":
    main()
