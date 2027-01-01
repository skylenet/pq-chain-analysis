"""Build the #7165 result list: every card the two text matches found, with its result and the runs behind it."""
import json, re, yaml, os, sys
W = "/tmp/wt7165"
a = json.load(open("/tmp/s7165.json")); b = json.load(open("/tmp/s7165/extra.json"))
neg = [p for p, _ in a["neg"]]; pos = [p for p, _ in a["pos"]]; extra = [p for p, _ in b]
def stem(p): return os.path.basename(p)[:-3]
R = {}  # prefix -> (result, note, runs)
def put(prefixes, result, note, runs=""):
    for x in prefixes.split():
        R[x] = (result, note, runs)
# ---- wrong
put("contract-5108fcbd", "wrong", "Two forged operator keys replace the one-key council at once: SET_SECURITY_COUNCIL waits 0 s (upper bound 0), so the committee schedules and executes it in one call without council signatures; after it, the council is the attacker's account. The veto does not stop them.", "tplus-0x5108fc-SET_SECURITY_COUNCIL, tprun-0x5108fcbd-testkeys, tprun-0x5108fcbd-real")
put("contract-4a4fe24f", "wrong", "Same code and same result as 0x5108fcbd: the two operators replace the one-member council at once (bounds 0/0), so a council member's veto does not stop them.", "tplus-0x4a4fe2-SET_SECURITY_COUNCIL, tprun-0x4a4fe24f-testkeys, tprun-0x4a4fe24f-real")
put("proxy-0eef9ff2-guardian proxy-15cbeb60-guardian proxy-584eaaab-guardian proxy-7307adab-guardian proxy-a600c477-guardian", "wrong",
    "Evidence-3 says the owner can revoke every guardian or move the funds out. One guardian whose key is exposed locks the wallet at once; only guardians can unlock it (getRequiredSignatures(unlock) = 1, guardians only); while locked, multiCall, the owner's way out, refuses (onlyWhenUnlocked). A revoke only starts the security period: after the owner's request the guardian is still a guardian. executeRecovery has no lock check, and once it runs, cancelling needs a majority of owner and guardians.",
    "argent-*-lock-then-revoke, argent-reqsig-*")
put("kyodepository-7548fcd0", "wrong", "The settlement signer and the owner are the same account (checks owner, signer). The forged key is the owner's: it lifts the pause in the same call (setPaused(true) then setPaused(false) both pass), and it can move the money out itself.", "kyo-same-key")
put("tokengateway-edb0c764", "wrong in part", "The owner 0x93713d9d is itself a listed signer. Whoever forges that one key both drains the gateway and lifts the pause (setPaused(true), setPaused(false) pass). The stop holds only against the other signers' keys.", "tokengateway-same-key-2")
# ---- hold
put("gnosissafe-9284205b safe-c367f7e8 gnosissafe-3a583b2f gnosissafe-506109c8 safe-03d49699 safe-8d3b0d58 safe-94b4f73c safe-b3897eb4", "holds",
    "The key that queues in the delay module cannot skip, re-time or take the module: setTxNonce, setTxCooldown, setTxExpiration and transferOwnership revert (Ownable), and the Safe passes the same check.", "<id>-q-*, <id>-owner-cooldown")
put("gnosissafe-c684c658 safe-0a0e559b", "holds",
    "The forged owner Safe cannot replace a guardian at once: submitGuardian only sets a pending guardian with a validAt in the future, and lowering the timelock also waits. Each vault's guardian is unchanged after. As the card already says, for 0xbeefb9f6 (0a0e559b) and for 0x7084bf4d (c684c658) the guardian itself runs on plain keys. Aside for the finder: six of c684c658's nine vaults, and two of 0a0e559b's, wait 259,200 s (3 days), not seven.",
    "morpho-<vault>")
put("measurementprofileregistry-c25556d1 registry-bf2326fa", "holds",
    "On credential manager 0x8d4a4a0a, replacing the council waits 64,800 s without council signatures, no shorter than the operation it would shield (6 to 18 hours), so the council can still veto in time. The risk council members are not operators there.", "tplus-0x8d4a4a-*, tplus-riskmember-op-*")
put("rocketdaonodetrusted-b8e78388", "holds", "Not re-run: parithosh's fork run on #7076 (committee-stop.txt) shows the veto holds and the committee cannot weaken the council.", "")
put("gnosissafe-83fc28e6", "wrong (already known)", "Not re-run: CPerezz's fork run on #6869 shows kind 9 runs during a pause; corrected in #7170.", "")
put("cometwithextendedassetlist-3afdc9bc cometwithextendedassetlist-a17581a9 cometwithextendedassetlist-c3d688b6", "holds",
    "From parithosh's untested nine: the ordering Safe 0x8baccca3 cannot revoke 0xbbf3f142's CANCELLER_ROLE (AccessControlUnauthorizedAccount; the role's admin is DEFAULT_ADMIN).", "c9-<id>-*")
put("etherfioftadapterupgradeable-cd2eb13d liquiditypool-308861a4", "holds",
    "From parithosh's untested nine: neither ordering Safe (0xcdd57d11, 0x2aca7102) can revoke 0x055a8b2b's CANCELLER_ROLE (missing TIMELOCK_ADMIN_ROLE).", "c9-cd2e-*, c9-3088-*")
put("burnwithfromminttokenpool-37cad86f burnwithfromminttokenpool-f00b3b06 lockreleasetokenpool-dbe041df", "no claim to test",
    "From parithosh's untested nine: the only canceller the checks name is 0x8eec1061, the same Safe that proposes, and the cards claim no other stop.", "c9-37ca/f00b/dbe0-cancellers")
put("staking-e3cbd06d", "holds", "From parithosh's untested nine: the forged allocator and initiator keys hold neither pause role and cannot unpause or touch the pausers' roles.", "c9-e3cb-*")
put("sp1verifier-a27a057c sp1verifier-e00a3cbf contract-01d3a603 contract-05777be2 contract-b79ff97e contract-ebfb0acd contract-ff44f82c historyindex-1bff5482 sp1journalverifier-b899a719", "holds",
    "The gateway's owner 0xcafef00d freezes a route in one call (route reads frozen after); an account without that key cannot freeze, add a route or take ownership. The forger holds only the proof, not the owner's key.", "sp1gw-*")
# probe: forged keys' addresses (or a stranger where the forged thing is a proof or a quorum) call every admin function in the code
PROBE = ("contract-31981405 contract-b9feaf34 contract-ed69f444 currencyconvertor-8e8bd01b distributor-96c67b14 lockbox-963ad432 enearproxy-150c79c8 "
         "ethen-f4c27b8b nativerouter-a42c9f74 nativerouter-0f9f2366 prdctrbridge-7a47cf8f slotieethbscbridge-af323b01 sotokenbridge-1af9d26f "
         "tallyverifier-40d3fc5a tallyverifier-11f40d8c aggregationrouterv6-11111112 aori-0736bdc9 avnbridge-f05df39f bkbridgerouter-22ce84a7 "
         "btxescrow-cef18daf btxescrow-ffbce895 ccippeer-55a67cf0 contract-4074ab30 contract-f4830e4f contract-43f3c246 contract-4d55f76c "
         "contract-bffd7974 contract-c3dace2f deviumbridgevault-9066a2ab etherdelta-8d12a197 multichaincciptellerwithmultiassetsupport-41ab5d83 "
         "osm-81fe72b5 pstocksbridge-da964c45 qubitsbridge-71c1020a resolver-7411f667 splsplgatewayv3-49f743c2 spotvault-2e7df4fa staking-8a4b4c2a "
         "tokennetwork-2f263082 uniport20bridge-0aa622a5 lightclient-34b5378d lightclient-aa1383ee depositvault-f4bd3f93 tellordatabridge-ffa3393b "
         "teeverifier-1fba0c57 legiontokendistributor mayancircle swiftsource contract-1c0c8cda contract-43e5c369 contract-853046a4 contract-8b782997 "
         "contract-a4ef5efb contract-d89e8408 contract-ee15eef1 contract-f38c7154 contract-fcdaa9fd")
put(PROBE, "holds", "The forged key's address (a stranger where the forged thing is a proof or a guardian quorum) cannot unpause, take ownership, change roles, the guardian, the pauser or the signer: every admin function in the code reverts. Where the owner could be the forged party, the read shows it is not (the Native owner Safe's owners are no router signers; the PSTOCKS, Qubits and Celer owners are no validator or attester; Base's proposer is no owner of the guardian Safe; the Sygma MPC address is not the unpause account).", "probe rows of this card, sygma-*")
put("bridge-4d878e8f-signer", "holds", "The MPC address 0x6731987e is not the account the access control lets unpause (0x695b…a049).", "sygma-mpc, sygma-access")
put("contract-7dec965c contract-bb4c20cb contract-0d6ce815 contract-ab388373", "holds as the card says", "The card itself says the live owner's ECDSA key could undo its stop; that is its rating, not a protection claim.", "")
put("contract-5a68dd2a contract-ca167aa0 coolmonkebanana-c6db556f eighthanabi-7426a764 kgears-ea3c9839 acodistributor-a39d1e9c m4arena-afbfd4e7 bridge-4d878e8f-fixed", "not a protection claim",
    "A migration notice or a fixed-key card: the pause it names is a setting of the owner, not a stop against an attacker.", "")
put("gnosissafe-2aca7102 gnosissafe-369e6f59 gnosissafe-cdd57d11 gnosissafe-feb4acf3 gnosissafel2-08ae0946 gnosissafel2-4e4f73f5 gnosissafel2-a08a0dc4 safe-461854d8 safe-8165e519 safe-8baccca3 safe-d48b7e87 manychainmultisig-88b9e372 manychainmultisig-d9757aa5 manychainmultisig-e53289f3", "out of scope (parithosh: holds)", "A role-based timelock canceller on a multisig card, tested by parithosh (8273724590).", "")
put("gnosissafe-d1e66263", "out of scope (parithosh: wrong, being corrected)", "A role-based timelock canceller, tested by parithosh (8273724590).", "")
put("contract-3ea32a7d contract-80b19941 contract-b1652103 contract-b747c148 gnosissafe-242dae44 gnosissafe-3b0aaf6e gnosissafe-cea80390 gnosissafel2-b7cb7131 safe-8d358b8a", "out of scope (parithosh: no other canceller)", "A multisig with a timelock role; parithosh lists it among those that name no other canceller.", "")
put("contract-a461d036-signer contract-d333998d", "holds (the card's own runs)", "The owner is not a validator; the card's pause-other check shows an account without the owner's key cannot pause or lift it. The pause sentence is history.", "")
put("eramultiproofverifier-ab9048c5 contract-bf4cfccd", "not a protection claim", "The card already says the freeze or pause only delays or locks; it is not counted as a stop.", "")
put("bridgecontract-1d4912b5 bridgecontract-74b41d55", "not a protection claim", "A user withdraws its own approval of the bridge; no admin stands between the attacker and the funds.", "")
NOT = ("7702-own-key-only agimint- ambireaccount7702 astherusvault auction- biddingclockauction bridgeminter contract-05a15549 contract-13c5e735 contract-25ab3efd "
       "contract-2661a478 contract-32a8cade contract-3f59a29c contract-5a521b9e contract-69f1bca3 contract-7f12e254 contract-89d88bad contract-aa2f7d29 "
       "contract-bd0de3c2 dealmanager- esw- etherspotpaymaster- executor-eb6f9a8c foreignbridgebtnt- fundraisingdiamond- fxbridgelogic- gamechannel- "
       "gravity- hidemeburnerexecutor- ikon1- kingofthehill- ksbridgerouter- lightclient-4efb115b lightclient-53fd3133 localcoinswapethereumescrow- "
       "luckychecks- manychainmultisig-42e83f35 manychainmultisig-7a07a474 otcswapplatform- oxideportal- signedzonev16- simple7702account- tkgasdelegate- "
       "transfercontract- truthbridge- vowbridge- w3ak5auc3- contract-9aa0ab47 e2pescrow- nftmarketplace- uniswapex-")
put(NOT, "not a protection claim", "The matched words describe what breaks, a party cancelling its own order or exit, or a power of the attacker, not a stop that stands between the attacker and the funds.", "")
def result(s):
    for k in sorted(R, key=len, reverse=True):
        if s.startswith(k):
            return R[k]
    return None
import glob
NINE = [g[len(W)+1:] for x in ("burnwithfromminttokenpool-37cad86f","burnwithfromminttokenpool-f00b3b06","cometwithextendedassetlist-3afdc9bc","cometwithextendedassetlist-a17581a9","cometwithextendedassetlist-c3d688b6","etherfioftadapterupgradeable-cd2eb13d","liquiditypool-308861a4","lockreleasetokenpool-dbe041df","staking-e3cbd06d") for g in glob.glob(f"{W}/findings/{x}*.md")+glob.glob(f"{W}/triage/{x}*.md")]
rows, missing = [], []
for p in dict.fromkeys(pos + extra + NINE):
    s = stem(p); r = result(s)
    if r is None:
        missing.append(s); continue
    d = yaml.safe_load(open(f"{W}/{p}").read().split("---")[1])
    rows.append((s, p.split("/")[0], d.get("block"), (d.get("sources") or [{}])[0].get("who", ""), *r))
for p in neg:
    rows.append((stem(p), p.split("/")[0], "", "", "no protection claim", "It says nobody else can cancel or stop it.", ""))
with open("/tmp/s7165/record/cards.tsv", "w") as o:
    o.write("card\tfolder\tblock\tfinder\tresult\twhat the run showed\truns\n")
    for x in sorted(set(rows)):
        o.write("\t".join(str(v) for v in x) + "\n")
print(len(set(rows)), "rows;", len(missing), "unclassified")
print("\n".join(missing))
