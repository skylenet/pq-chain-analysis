# On Ethereum, gives a test account the token balance and fee (state override), quotes and sends to the home chain.
# Usage: ETH_RPC_URL=<node> python3 sendcheck.py BLOCK
import json, os, sys, urllib.request
from eth_abi import encode
from Crypto.Hash import keccak

RPC = os.environ["ETH_RPC_URL"]
X = "0x00000000000000000000000000000000c7379001"
APPS = [
    ("BsuOFT", "0x5243c4961917c33d71f1c1765f2e87e9def2f741", 30102, 28000000388872845037),
    ("GlvToken_OFT", "0x0bc5ab50fd581b34681a9be180179b1ef0b238c7", 30110, 106496159316000000000000),
    ("MyOFT (TU)", "0xbc9130608e553acee30e2d0d00963de43ae3c1e0", 30102, 120041699416504341400000000000000),
    ("MyOFT (vTAO)", "0xe9f6d9898f9269b519e1435e6ebaff766c7f46bf", 30374, 86830055000000000000),
    ("RMNEREthereum", "0x4fd67c2d9e8c4fdd9c66954bafe124ca50fc1819", 30266, 559902013712000000000000),
    ("YOTSUBA", "0x00000000f52d11a5f2a51f6641d7f06dcb710404", 30168, 42650412977673000000000000),
]


def kecc(s):
    return keccak.new(digest_bits=256, data=s.encode()).digest()


def cd(sig, *v):
    i = sig.index("(")
    parts, depth, cur = [], 0, ""
    for ch in sig[i + 1:-1]:
        if ch == "," and depth == 0:
            parts.append(cur); cur = ""; continue
        depth += (ch == "(") - (ch == ")")
        cur += ch
    if cur:
        parts.append(cur)
    return "0x" + (kecc(sig)[:4] + encode(parts, list(v))).hex()


def slot_key(addr, slot):
    return "0x" + keccak.new(digest_bits=256, data=bytes.fromhex(addr[2:].rjust(64, "0") + hex(slot)[2:].rjust(64, "0"))).hexdigest()


def call(block, to, data, over=None, fr=None, value=0):
    o = {"to": to, "data": data}
    if fr:
        o["from"] = fr
    if value:
        o["value"] = hex(value)
    p = [o, block] if over is None else [o, block, over]
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": p}).encode()
    r = json.loads(urllib.request.urlopen(urllib.request.Request(RPC, body, {"content-type": "application/json"}), timeout=120).read())
    return r.get("result"), r.get("error")


def main():
    block = hex(int(sys.argv[1]))
    for name, app, eid, locked in APPS:
        slot = None
        for s in range(16):
            r, _ = call(block, app, cd("balanceOf(address)", X), over={app: {"stateDiff": {slot_key(X, s): "0x" + hex(123456789)[2:].rjust(64, "0")}}})
            if r and r != "0x" and int(r, 16) == 123456789:
                slot = s
                break
        if slot is None:
            print(name, "no balance slot found"); continue
        dec = int(call(block, app, cd("decimals()"))[0], 16)
        sd = int(call(block, app, cd("sharedDecimals()"))[0], 16)
        sup = int(call(block, app, cd("totalSupply()"))[0], 16)
        rate = 10 ** (dec - sd)
        amts = [locked]
        alt = min(locked, sup * 9 // 10 // rate * rate)
        if 0 < alt != locked:
            amts.append(alt)
        out = []
        for am in amts:
            over = {app: {"stateDiff": {slot_key(X, slot): "0x" + hex(am)[2:].rjust(64, "0")}}, X: {"balance": hex(10 ** 21)}}
            sp = (eid, bytes.fromhex(X[2:].rjust(64, "0")), am, 0, b"", b"", b"")
            q, e = call(block, app, cd("quoteSend((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),bool)", sp, False), over=over, fr=X)
            if not q or q == "0x":
                out.append((am / 10 ** dec, "quote", str(e)[:110])); continue
            fee = int(q[2:66], 16)
            r, e = call(block, app, cd("send((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),(uint256,uint256),address)", sp, (fee, 0), X), over=over, fr=X, value=fee)
            out.append((am / 10 ** dec, fee / 1e18, "SENT" if r is not None else str(e)[:120]))
        print(f"{name} eid {eid} slot {slot} supply {sup / 10 ** dec} out {out}", flush=True)


if __name__ == "__main__":
    main()
