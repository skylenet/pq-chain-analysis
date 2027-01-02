#!/usr/bin/env python3
"""Read every open route, its verifiers and quorums, the delegate and owner of each card at block 26,740,000 (routes.json)."""
import json
import os
import time
import urllib.request

from eth_abi import encode, decode
from Crypto.Hash import keccak

BLOCK = 26740000
RPC = os.environ["ETH_RPC_URL"]
import pathlib
EIDS = json.load(open(pathlib.Path(__file__).parent / "eids.txt"))
MC = "0xcA11bde05977b3631167028862bE2a173976CA11"
ENDPOINT = "0x1a44076050125825900e736c501f859c50fe728c"

CONTRACTS = {
    "ct-e3d89986": "0xe3d89986cfedd75b428ff318a64afc4bd26d5308",
    "hardoft-63fe3eb2": "0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c",
    "mellowoft-1e6b0ff8": "0x1e6b0ff883378bf8ecb6b8d3a292933f6859384f",
    "memeticoft-d8e24640": "0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677",
    "midaslzmintburnoftadapter-55b40c5e": "0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6",
    "myoft-f7b4358d": "0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754",
    "ofttoken9seeded-c2908db3": "0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b",
    "pharosoft-200108fc": "0x200108fc3179fd7b8607f714a17139665472fc59",
    "s88-e9c2c9be": "0xe9c2c9be78ad0a06151295192549bf7789aa4114",
    "sershtoken-cdc9ad7f": "0xcdc9ad7f29b1f40d8e4b6d90fd9596fbd3733155",
    "shareoft-0c0104e3": "0x0c0104e35a101de9af2e0cb307a15e1175580bd5",
    "silenciotestoft-c14c3513": "0xc14c3513e0f1df5221a74fc831cbf474c950dcbe",
    "yieldxyzoft-01e2bc28": "0x01e2bc28b91bff88f98951779ce6674d95ce2cba",
    "zgeth-oft-b6a3ad99": "0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c",
}


def sel(sig: str) -> bytes:
    k = keccak.new(digest_bits=256)
    k.update(sig.encode())
    return bytes.fromhex(k.hexdigest()[:8])


def rpc(method, params):
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for attempt in range(4):
        try:
            req = urllib.request.Request(RPC, data=payload, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=180) as r:
                out = json.loads(r.read())
            if "result" in out:
                return out["result"]
            raise RuntimeError(out.get("error"))
        except Exception:  # noqa: BLE001
            if attempt == 3:
                raise
            time.sleep(1 + attempt)


def eth_call(to, data):
    try:
        r = rpc("eth_call", [{"to": to, "data": "0x" + data.hex()}, hex(BLOCK)])
        return bytes.fromhex(r[2:]) if r and r != "0x" else b""
    except Exception as e:  # noqa: BLE001
        return b"ERR:" + str(e).encode()[:120]


def multicall(calls):
    """calls: [(target, allowFailure, calldata)] -> [(ok, bytes)]"""
    out = []
    for i in range(0, len(calls), 120):
        chunk = calls[i:i + 120]
        data = sel("aggregate3((address,bool,bytes)[])") + encode(["(address,bool,bytes)[]"], [chunk])
        res = eth_call(MC, data)
        if res.startswith(b"ERR:"):
            out.extend([(False, res)] * len(chunk))
            continue
        dec = decode(["(bool,bytes)[]"], res)[0]
        out.extend(dec)
    return out


def addr_from(b):
    return "0x" + b[-20:].hex()


def main():
    out = {}
    # 1. peers
    peer_calls = []
    peer_map = []
    for name, app in CONTRACTS.items():
        for eid in EIDS:
            peer_calls.append((app, True, sel("peers(uint32)") + encode(["uint32"], [eid])))
            peer_map.append((name, app, eid))
    peer_res = multicall(peer_calls)
    peers = {name: {} for name in CONTRACTS}
    for (name, app, eid), (ok, b) in zip(peer_map, peer_res):
        if ok and len(b) == 32 and int.from_bytes(b, "big") != 0:
            peers[name][eid] = "0x" + b.hex()
    for name, p in peers.items():
        print("PEERS", name, len(p), p, flush=True)

    # 2. receive libraries
    lib_calls, lib_map = [], []
    for name, app in CONTRACTS.items():
        for eid in peers[name]:
            lib_calls.append((ENDPOINT, True, sel("getReceiveLibrary(address,uint32)") + encode(["address", "uint32"], [app, eid])))
            lib_map.append((name, eid))
    lib_res = multicall(lib_calls)
    libs = {}
    for (name, eid), (ok, b) in zip(lib_map, lib_res):
        if ok and len(b) >= 64:
            lib, isdef = decode(["address", "bool"], b)
            libs[(name, eid)] = {"lib": lib, "default": isdef}
        else:
            libs[(name, eid)] = {"lib": None, "default": None, "err": b[:80].hex() if isinstance(b, bytes) else b}
    for k, v in libs.items():
        print("LIB", k, v, flush=True)

    # 3. uln configs
    uln_calls, uln_map = [], []
    for (name, eid), v in libs.items():
        if v["lib"]:
            app = CONTRACTS[name]
            uln_calls.append((v["lib"], True, bytes.fromhex("43ea4fa9") + encode(["address", "uint32"], [app, eid])))
            uln_map.append((name, eid))
    uln_res = multicall(uln_calls)
    configs = {}
    for (name, eid), (ok, b) in zip(uln_map, uln_res):
        if ok and len(b) >= 32:
            try:
                dec = decode(["(uint64,uint8,uint8,uint8,address[],address[])"], b)[0]
                configs[(name, eid)] = {
                    "confirmations": dec[0], "req_n": dec[1], "opt_n": dec[2], "opt_t": dec[3],
                    "req": list(dec[4]), "opt": list(dec[5]),
                }
            except Exception as e:  # noqa: BLE001
                configs[(name, eid)] = {"err": str(e), "raw": b.hex()[:200]}
        else:
            configs[(name, eid)] = {"err": "call failed", "raw": b[:80].hex() if isinstance(b, bytes) else str(b)}
    for k, v in sorted(configs.items()):
        print("ULN", k, json.dumps(v), flush=True)

    # 4. app facts: owner, delegate, token, symbol, supply, localSupply, decimals, sharedDecimals
    facts = {}
    fact_calls, fact_map = [], []
    sigs = [
        ("owner", "owner()", []),
        ("token", "token()", []),
        ("symbol", "symbol()", []),
        ("totalSupply", "totalSupply()", []),
        ("localSupply", "localSupply()", []),
        ("decimals", "decimals()", []),
        ("sharedDecimals", "sharedDecimals()", []),
    ]
    for name, app in CONTRACTS.items():
        fact_calls.append((ENDPOINT, True, sel("delegates(address)") + encode(["address"], [app])))
        fact_map.append((name, "delegate"))
        for key, sig, args in sigs:
            fact_calls.append((app, True, sel(sig) + encode([], [])))
            fact_map.append((name, key))
    fres = multicall(fact_calls)
    for (name, key), (ok, b) in zip(fact_map, fres):
        facts.setdefault(name, {})[key] = (ok, b)
    for name in CONTRACTS:
        d = facts[name]
        print("FACT", name, {k: (ok, (addr_from(b) if k in ("owner", "delegate", "token") and ok and len(b) == 32 else (b.hex()[:80] if isinstance(b, bytes) else str(b)))) for k, (ok, b) in d.items()}, flush=True)

    # 5. DVN facts
    dvns = sorted({d for c in configs.values() if isinstance(c, dict) and "req" in c for d in (c["req"] + c["opt"])})
    dvn_calls, dvn_map = [], []
    for d in dvns:
        for key, sig in [("quorum", "quorum()"), ("signerSize", "signerSize()"), ("vid", "vid()")]:
            dvn_calls.append((d, True, sel(sig) + encode([], [])))
            dvn_map.append((d, key))
    dres = multicall(dvn_calls)
    dvnfacts = {}
    for (d, key), (ok, b) in zip(dvn_map, dres):
        dvnfacts.setdefault(d, {})[key] = (ok, int.from_bytes(b, "big") if ok and b else None)
    for d, v in sorted(dvnfacts.items()):
        print("DVN", d, v, flush=True)

    json.dump({
        "peers": peers,
        "libs": {f"{k[0]}|{k[1]}": v for k, v in libs.items()},
        "configs": {f"{k[0]}|{k[1]}": v for k, v in configs.items()},
        "facts": {n: {k: (ok, b.hex() if isinstance(b, bytes) else str(b)) for k, (ok, b) in d.items()} for n, d in facts.items()},
        "dvns": dvnfacts,
    }, open("routes.json", "w"), indent=1)


if __name__ == "__main__":
    main()
