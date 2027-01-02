"""Every peer the four Ethereum contracts have set, at block 26,740,000 (reads ETH_RPC_URL)."""
import json, os, urllib.request
from Crypto.Hash import keccak
from eth_abi import encode

U = os.environ["ETH_RPC_URL"]; B = hex(26740000)
A = json.load(open("addr.json"))


def sel(sig):
    h = keccak.new(digest_bits=256); h.update(sig.encode()); return "0x" + h.hexdigest()[:8]


def rpc(m, p):
    req = urllib.request.Request(U, data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": m, "params": p}).encode(),
                                 headers={"content-type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=120).read())


def batch(calls):
    body = [{"jsonrpc": "2.0", "id": i, "method": "eth_call", "params": [{"to": t, "data": d}, B]}
            for i, (t, d) in enumerate(calls)]
    req = urllib.request.Request(U, data=json.dumps(body).encode(), headers={"content-type": "application/json"})
    out = json.loads(urllib.request.urlopen(req, timeout=120).read())
    return {x["id"]: x.get("result") for x in out}


meta = json.load(urllib.request.urlopen("https://metadata.layerzero-api.com/v1/metadata/deployments", timeout=60))
eids = {}
for k, v in meta.items():
    for d in v.get("deployments") or []:
        if str(d.get("version")) == "2" and d.get("eid") and 30000 < int(d["eid"]) < 40000 \
                and d.get("stage", "mainnet") == "mainnet":
            eids[int(d["eid"])] = k

s = sel("peers(uint32)")
for name, card in A["cards"].items():
    found = []
    el = sorted(eids)
    for i in range(0, len(el), 40):
        chunk = el[i:i + 40]
        res = batch([(card["eth_app"], s + encode(["uint32"], [e]).hex()) for e in chunk])
        for j, e in enumerate(chunk):
            r = res.get(j)
            if r and int(r, 16) != 0:
                found.append((e, eids[e], "0x" + r[-40:]))
    print(name, found, flush=True)
