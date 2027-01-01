"""Build the #7165 probe runs: from each forged key's address, every admin function present in the contract's
code (and its implementation's), plus membership reads. Needs /tmp/s7165/code/<addr>.hex from code7165.py."""
import json, subprocess, os
S = "0x7165000000000000000000000000000000007165"  # a test address in the attacker's place when the forged thing is not an account
ADMIN = [("unpause()", []), ("setPaused(bool)", ["false"]), ("pause(bool)", ["false"]), ("ALpause(bool)", ["false"]),
         ("transferOwnership(address)", ["A"]), ("acceptOwnership()", []), ("setOwner(address)", ["A"]),
         ("changeAdmin(address)", ["A"]), ("setAdmin(address)", ["A"]), ("grantRole(bytes32,address)", ["0x" + "00" * 32, "A"]),
         ("revokeRole(bytes32,address)", ["0x" + "00" * 32, "A"]), ("setPauser(address)", ["A"]), ("transferPauser(address)", ["A"]),
         ("setGuardian(address)", ["A"]), ("upgradeTo(address)", ["A"]), ("upgradeToAndCall(address,bytes)", ["A", "0x"]),
         ("setSigner(address)", ["A"]), ("setSigner(address,bool)", ["A", "true"]), ("setValidater(address)", ["A"]),
         ("changeAccountLevelsAddr(address)", ["A"]), ("setController(address)", ["A"]), ("rely(address)", ["A"]), ("deny(address)", ["A"]),
         ("start()", []), ("resetToNormalOperation()", []), ("setLegionAddress(bytes32,address)", ["0x" + "00" * 32, "A"]),
         ("adminUnpauseTransfers()", []), ("unpauseBridge()", []), ("setOperator(address)", ["A"]), ("addOwner(address)", ["A"]),
         ("setAuthority(address)", ["A"]), ("unfreezeRoute(bytes4)", ["0x00000000"]), ("addRoute(address)", ["A"]),
         ("setValidators(address[3])", ["[A,A,A]"]), ("addAuthority(address)", ["A"]), ("setValidator(address,bool)", ["A", "true"]),
         ("setAttesters(address[],uint256)", ["[A]", 1]), ("updateDataBridge(address)", ["A"]), ("setEmergencyPausers(address[])", ["[A]"]), ("setPause(bool)", ["false"]),
         ("changeGuardian(address)", ["A"]), ("claimGuardian()", [])]
def sel(sig):
    return subprocess.check_output(["cast", "sig", sig], text=True).strip()[2:]
def code(a):
    p = f"/tmp/s7165/code/{a.lower()}.hex"
    return open(p).read() if os.path.exists(p) else None
def clone_target(a):
    c = code(a) or ""
    return "0x" + c[24:64] if len(c) == 90 and c.startswith("0x3d3d3d3d363d3d37363d73") else None
def present(addrs):
    addrs = list(addrs) + [clone_target(a) for a in addrs if a and clone_target(a)]
    cs = [code(a) for a in addrs if a]
    if any(c is None for c in cs):
        return None
    return [(s, args) for s, args in ADMIN if any("63" + sel(s) in c for c in cs)]
cases = json.load(open("/tmp/s7165/probe-cases.json"))
runs, missing = [], []
for c in cases:
    fns = present([c["contract"], c.get("impl")])
    if fns is None:
        missing.append(c["card"]); continue
    for a in c["attackers"]:
        for s, args in fns:
            args = [(x.replace("A", a) if isinstance(x, str) and "A" in x and not x.startswith("0x00") else x) for x in args]
            runs.append(dict(id=f"{c['card']}|{a[:10]}|{s.split('(')[0]}", card=c["card"], block=c["block"], to=c["contract"], **{"from": a},
                             sig=s, args=args, expect="revert", note="a forged key's address calls an admin function"))
    for m in c.get("reads", []):
        runs.append(dict(id=f"{c['card']}|read|{m['sig'].split('(')[0]}|{str(m.get('args', ''))[:24]}", card=c["card"], block=c["block"],
                         to=m.get("to", c["contract"]), sig=m["sig"], args=m.get("args", []), expect=m.get("expect", "ok"), note=m.get("note", "")))
json.dump(runs, open("/tmp/s7165/runs/probe.json", "w"), indent=0)
print(len(runs), "runs; missing code for", missing)
