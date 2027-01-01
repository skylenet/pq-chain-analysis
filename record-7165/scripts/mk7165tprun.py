"""Tplus: two test keys in the operator seats schedule SET_SECURITY_COUNCIL and execute it at once (bounds 0/0)."""
import json, subprocess
def sh(*a): return subprocess.check_output(list(a), text=True).strip()
def k(s): return sh("cast", "keccak", s)
def pad(x): return x[2:].lower().rjust(64, "0")
S = "0x7165000000000000000000000000000000007165"
K0, A0 = "0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80", "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266"
K1, A1 = "0x59c6995e998f97a5a0044966f0945389dc9e86dae88c7a8412f4603b6b78690d", "0x70997970c51812dc3a010c7d01b50e0d17dc79c8"
code = sh("forge", "inspect", "TplusRun", "deployedBytecode")
OP = k("CredentialManager.SET_SECURITY_COUNCIL")
TYPE = k("Schedule(bytes32 opType,bytes32 key,bytes32 paramsHash,uint256 nonce,uint256 deadline)")
DEADLINE = 2**40
params = sh("cast", "abi-encode", "f(address[],uint256)", f"[{S}]", "1")
base = int(k("0x" + "00" * 31 + "05"), 16)
runs = []
for card, hub, blk, dom, last in (("contract-5108fcbd-committee-signatures", "0x5108fcbdd62b56d6b383ed9145b9594c0539d23e", 26590000,
                                   "0xd68c484055ba65fde3e5b1d0e1b7016c184f0689348b31b3fbfd8aa5859cdc54", 10),
                                  ("contract-4a4fe24f-signer-quorum", "0x4a4fe24fa148a78d534edb4332c6e88f8ec9ab20", 26700000,
                                   "0xaf1028bd68718b1bb4aa14203626e25a711ef4a55f80346441fcadd2d954dfca", 7)):
    nonce = last + 1
    struct = k(sh("cast", "abi-encode", "f(bytes32,bytes32,bytes32,bytes32,uint256,uint256)", TYPE, OP, OP, k(params), str(nonce), str(DEADLINE)))
    digest = k("0x1901" + dom[2:] + struct[2:])
    s1 = sh("cast", "wallet", "sign", "--no-hash", "--private-key", K1, digest)
    s0 = sh("cast", "wallet", "sign", "--no-hash", "--private-key", K0, digest)
    args = [hub, OP, params, str(nonce), str(DEADLINE), f"[{A1},{A0}]", f"[{s1},{s0}]"]
    diff = {hex(base)[:2] + hex(base)[2:].rjust(64, "0"): "0x" + pad(A1), "0x" + hex(base + 1)[2:].rjust(64, "0"): "0x" + pad(A0),
            k("0x" + pad(A1) + pad("0x06")): "0x" + "00" * 31 + "01", k("0x" + pad(A0) + pad("0x06")): "0x" + "00" * 31 + "01"}
    ov = {S: {"code": code}, hub: {"stateDiff": diff}, A0: {"code": "0x"}, A1: {"code": "0x"}}
    sig = "go(address,bytes32,bytes,uint256,uint256,address[],bytes[])"
    runs.append(dict(id=f"tprun-{hub[:10]}-testkeys", card=card, block=blk, to=S, **{"from": S}, sig=sig, args=args, expect="ok", override=ov,
                     note="test keys in the two operator seats schedule a new one-member council and execute it at once, without council signatures"))
    runs.append(dict(id=f"tprun-{hub[:10]}-real", card=card, block=blk, to=S, **{"from": S}, sig=sig, args=args, expect="revert", override={S: {"code": code}},
                     note="the same signatures against the real operators are refused"))
    print(hub, "slots", list(diff)[:2], list(diff)[2:])
json.dump(runs, open("/tmp/s7165/runs/tprun.json", "w"), indent=0)
print(len(runs))
