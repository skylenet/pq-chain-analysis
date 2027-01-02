"""Sending each token home from Ethereum at block 26,740,000, with a balance written in for a stranger (reads ETH_RPC_URL)."""
import json, os, urllib.request
from Crypto.Hash import keccak
from eth_abi import encode

U = os.environ["ETH_RPC_URL"]; B = hex(26740000); X = "0x9999999999999999999999999999999999999999"
A = json.load(open("addr.json"))


def sel(sig):
    s = sig.split(")(")[0] + ")" if ")(" in sig else sig
    h = keccak.new(digest_bits=256); h.update(s.encode()); return "0x" + h.hexdigest()[:8]


def kh(b):
    h = keccak.new(digest_bits=256); h.update(b); return h.digest()


def rpc(m, p):
    req = urllib.request.Request(U, data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": m, "params": p}).encode(),
                                 headers={"content-type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=120).read())


def call(to, data, ov=None, fr=X, val=0):
    p = [{"to": to, "from": fr, "data": data, "value": hex(val)}, B]
    if ov is not None:
        p.append(ov)
    r = rpc("eth_call", p); return r.get("result"), r.get("error")


def b32(a): return bytes.fromhex(a[2:].rjust(64, "0"))


for name, card in A["cards"].items():
    token, app = card["eth_token"], card["eth_app"]
    eid = card["eid"]
    peer = next(p["peer"] for p in A["peers"] if p["card"] == name and p["eid"] == eid)
    sup = int(call(token, sel("totalSupply()"))[0], 16)
    bslot = None
    for s in range(0, 61):
        key = "0x" + kh(bytes.fromhex(encode(["address", "uint256"], [X, s]).hex())).hex()
        ov = {token: {"stateDiff": {key: "0x" + f"{sup:064x}"}}}
        r, _ = call(token, sel("balanceOf(address)") + encode(["address"], [X]).hex(), ov)
        if r and int(r, 16) == sup:
            bslot = s; break
    if bslot is None:
        print(name, "balance slot not found"); continue
    bkey = "0x" + kh(bytes.fromhex(encode(["address", "uint256"], [X, bslot]).hex())).hex()
    ov = {token: {"stateDiff": {bkey: "0x" + f"{sup:064x}"}}, X: {"balance": hex(10 ** 20)}}
    if token != app:  # TwinBridgeAdapter transfers from the sender before burning: allowance written in too
        aslot = None
        for s in range(0, 61):
            inner = kh(bytes.fromhex(encode(["address", "uint256"], [X, s]).hex()))
            outer = "0x" + kh(bytes.fromhex(encode(["address", "bytes32"], [app, inner]).hex())).hex()
            ov2 = {token: {"stateDiff": {outer: "0x" + "f" * 64}}}
            r, _ = call(token, sel("allowance(address,address)") + encode(["address", "address"], [X, app]).hex(), ov2)
            if r and int(r, 16) == 2 ** 256 - 1:
                aslot = s; break
        if aslot is None:
            print(name, "allowance slot not found"); continue
        inner = kh(bytes.fromhex(encode(["address", "uint256"], [X, aslot]).hex()))
        outer = "0x" + kh(bytes.fromhex(encode(["address", "bytes32"], [app, inner]).hex())).hex()
        ov[token]["stateDiff"][outer] = "0x" + "f" * 64
    sh = 10 ** 12; am = sup // sh * sh
    opt = bytes.fromhex("0003010011010000000000000000000000000003d090")
    sp = (eid, b32(peer), am, 0, opt, b"", b"")
    q, er = call(app, sel("quoteSend((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),bool)") + encode(
        ["(uint32,bytes32,uint256,uint256,bytes,bytes,bytes)", "bool"], [sp, False]).hex(), ov)
    if not q:
        print(name, "quote ERR", er); continue
    fee = int(q[2:66], 16)
    r, er = call(app, sel("send((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),(uint256,uint256),address)") + encode(
        ["(uint32,bytes32,uint256,uint256,bytes,bytes,bytes)", "(uint256,uint256)", "address"],
        [sp, (fee, 0), X]).hex(), ov, val=fee)
    print(name, "token", token, "app", app, "eid", eid, "peer", peer, "balance slot", bslot,
          "amount", am / 10 ** 18, "fee wei", fee, "->", "SENT" if r else "refused " + str(er)[:120], flush=True)
