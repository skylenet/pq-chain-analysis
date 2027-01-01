"""Write /tmp/s7165/probe-cases.json: per card, the contract probed, the forged keys' addresses and membership reads."""
import json, glob, yaml
S = "0x7165000000000000000000000000000000007165"
def card(pfx):
    f = sorted(glob.glob(f"/tmp/wt7165/findings/{pfx}*.md") + glob.glob(f"/tmp/wt7165/triage/{pfx}*.md"))[0]
    d = yaml.safe_load(open(f).read().split("---")[1])
    return f.split("/")[-1][:-3], d["block"], d["contract"]["address"].lower(), (d["contract"].get("proxy_of") or "").lower() or None
NATIVE_SAFE_OWNERS = ["0x3f1dc467a002504030c0402e1b544a447be9d1e1", "0x6044eef7179034319e2c8636ea885b37cbfa9aba", "0xb3e1859e64a0001f7812017652f7ca0087398621",
                      "0x861c373ea4e04b1736e2aeadf68cd42fc0af28ee", "0x011c99220db1b61d535e4615710cacf158f9911f", "0x83fc28e6962e41e38f7854308eff827e3f6b906b"]
BFF = ["0x389c95530a6a663c12e221298e35deee1cf1731b", "0x541417de330b4fc54b7fa6076b13bbe9f324fed7", "0x384b26a5415750ef2940cafa5577efb6430f0141"]
spec = [
    ("contract-31981405", [S], None, []),
    ("contract-b9feaf34", ["0xf45d0520e8593be50a43c29916be40e43d2078a1"], None, []),
    ("contract-ed69f444", ["0xdb8455a49c0e9251c2eba2bfc3cd2cb26938484c"], None, []),
    ("currencyconvertor-8e8bd01b", [S], None, []),
    ("distributor-96c67b14", [S], None, [dict(sig="signer()")]),
    ("lockbox-963ad432-guardian", [S], None, []),
    ("enearproxy-150c79c8-near", [S], None, []),
    ("ethen-f4c27b8b", ["0xf2c24291897fbe28fed3c65cf6cf5a1c1b4e484e"], None, []),
    ("nativerouter-a42c9f74", [S], None, [dict(sig="owner()")] + [dict(sig="signers(address)", args=[o], note="is this owner of the owner Safe a router signer") for o in NATIVE_SAFE_OWNERS]),
    ("nativerouter-0f9f2366", [S], None, [dict(sig="owner()")] + [dict(sig="signers(address)", args=[o], note="is this owner of the owner Safe a router signer") for o in NATIVE_SAFE_OWNERS]),
    ("prdctrbridge-7a47cf8f-signer", [S], None, [dict(sig="owner()")]),
    ("slotieethbscbridge-af323b01", [S], None, [dict(sig="signer()"), dict(sig="owner()")]),
    ("sotokenbridge-1af9d26f-guardian", [S], None, []),
    ("tallyverifier-40d3fc5a", ["0xb265ea1b2d7a7a85bf7d60244922da384687a2cb"], None, []),
    ("tallyverifier-11f40d8c", ["0xb265ea1b2d7a7a85bf7d60244922da384687a2cb", "0x8899d7f5d4237cedd58edf59a4e4cc9e4e9819ba"], None, []),
    ("aggregationrouterv6", [S], None, []),
    ("aori-0736bdc9", [S], None, []),
    ("avnbridge-f05df39f", [S], None, []),
    ("bkbridgerouter", [S], None, [dict(sig="signer()")]),
    ("btxescrow-cef18daf", ["0x0ef8e3bcbaccee8b8b8ef898e9c51543c1eca1ab"], None, []),
    ("btxescrow-ffbce895", ["0x0ef8e3bcbaccee8b8b8ef898e9c51543c1eca1ab"], None, []),
    ("ccippeer-55a67cf0", [S], None, [dict(to="0x9251fd3d79522bb2243a58fff1db43e25a495aab", sig="getThreshold()", expect="any", note="is the pause-lifter a Safe"),
                                     dict(to="0x9251fd3d79522bb2243a58fff1db43e25a495aab", sig="owner()", expect="any", note="or an owned contract")]),
    ("contract-4074ab30-guardian", [S], None, []),
    ("contract-f4830e4f-guardian", [S], None, []),
    ("contract-43f3c246", ["0x8bd4a0c911e065d747ef522f0c7338afa8a25c3b"], None, []),
    ("contract-4d55f76c", [S], None, []),
    ("contract-bffd7974", BFF, None, [dict(to="0xfde0790a0e0ebcc816657746d4220fabdbe92cb9", sig="signers()", expect="any", note="the admin contract's signers, against the validators")]),
    ("contract-c3dace2f", [S], "0x3175dd6cf68f98837eaff53ae8e30fd877679baa", []),
    ("deviumbridgevault-9066a2ab", BFF, None, []),
    ("etherdelta-8d12a197", [S], None, []),
    ("multichaincciptellerwithmultiassetsupport-41ab5d83", [S], None, []),
    ("osm-81fe72b5", [S], None, []),
    ("pstocksbridge-da964c45", [S], None, [dict(sig="isValidator(address)", args=["0x315f93b9037ccfbbc5f35d92e930f6560713e9df"], note="is the owner a validator")]),
    ("qubitsbridge-71c1020a", [S], None, [dict(sig="isAttester(address)", args=["0x5cc95f47da9606bdd023adaf821b72262bf98942"], note="is the owner an attester")]),
    ("resolver-7411f667", ["0x6034a515bea3505e56cb8c0d062fb119df58762c"], None, []),
    ("splsplgatewayv3-49f743c2", ["0xaf1d50904a05ebe26ecb17333161be2971eb4a69"], None, [dict(sig="owner()")]),
    ("spotvault-2e7df4fa", ["0x000000c88c2c8a7f8317783f2268eb2b9b41257e"], "0x7c743d79c9c595ce332314503d84cbbb4e85fa63", []),
    ("staking-8a4b4c2a", [S], None, [dict(sig="signerVals(address)", args=["0xf380166f8490f24af32bf47d1aa217fba62b6575"], expect="any", note="is the owner a validator's signer")]),
    ("tokennetwork-2f263082", [S], None, []),
    ("uniport20bridge-0aa622a5", ["0x26b88977be3f5bbe1471522b2d8d24eb988541e5", "0x6cec7333029e1c2c23dccbc4322c703d4aaed591"], None, [dict(sig="owner()")]),
    ("lightclient-34b5378d", [S], "0x41ea857c32c8cb42eefa00af67862ecff4eb795a", []),
    ("lightclient-aa1383ee", [S], "0x41ea857c32c8cb42eefa00af67862ecff4eb795a", []),
    ("depositvault-f4bd3f93-guardian", [S], None, []),
    ("tellordatabridge-ffa3393b", [S], "0x6ec401744008f4b018ed9a36f76e6629799ee50e", []),
    ("teeverifier-1fba0c57", ["0xc1366fabe614d42d367a1ece61821238a1d31cf5"], "0x49048044d57e1c92a77f79988d21fa8faf74e97e",
     [dict(to="0x7bb41c3008b3f03fe483b28b8db90e19cf07595c", sig="isOwner(address)", args=["0xc1366fabe614d42d367a1ece61821238a1d31cf5"], note="is the proposer an owner of the guardian Safe")]),
]
for i in range(6):
    pass
LEG = ["legiontokendistributor-1883a4c5", "legiontokendistributor-2d3d95f3", "legiontokendistributor-434c5622", "legiontokendistributor-ed3148df",
       "legiontokendistributor-f4ba771a", "legiontokendistributor-f9b03154"]
spec += [(l, ["0x18eafffa3238251e5cdd1293e61218849fd64916"], None, []) for l in LEG]
spec += [("legiontokendistributor-1883a4c5", ["0x18eafffa3238251e5cdd1293e61218849fd64916"], "0x58ddd0816120cab3e646dd57b9722b016552aed7", [])]
MAYAN = [f.split("/")[-1][:-3] for e in ("contract-1c0c8cda", "contract-43e5c369", "contract-853046a4", "contract-8b782997", "contract-a4ef5efb",
         "contract-d89e8408", "contract-ee15eef1", "contract-f38c7154", "contract-fcdaa9fd", "mayancircle-", "swiftsource-")
         for f in glob.glob(f"/tmp/wt7165/findings/{e}*.md")]
spec += [(m, [S], None, []) for m in MAYAN]
cases, seen = [], set()
for pfx, att, target, reads in spec:
    name, block, contract, impl = card(pfx)
    to = target or contract
    key = (name, to)
    if key in seen:
        continue
    seen.add(key)
    cases.append(dict(card=name, block=block, contract=to, impl=impl if not target else None, attackers=att, reads=reads))
json.dump(cases, open("/tmp/s7165/probe-cases.json", "w"), indent=1)
extra = sorted({(c["contract"], c["block"]) for c in cases} | {(c["impl"], c["block"]) for c in cases if c["impl"]})
have = {a for a, _ in json.load(open("/tmp/s7165/codepairs.json"))}
json.dump([list(x) for x in extra if x[0] not in have], open("/tmp/s7165/codepairs2.json", "w"))
print(len(cases), "cases;", len([x for x in extra if x[0] not in have]), "more codes to read")
