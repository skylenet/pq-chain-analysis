---
id: gnosissafe-fcf069d5-owner-ecdsa-keys
format: 2
title: "Three forged owner keys can empty this 3-of-7 Safe"
status: confirmed
severity: MEDIUM
justification: "Three forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xfcf069d51559c68e34ed47e3cc15cb18792f115e#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1724091
  whose: mixed
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes,bytes)."
evidence_level: executed
checks:
- id: exec
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 145
  has: checkSignatures(txHash, txHashData, signatures);
  says: execTransaction checks the owners' signatures before it executes
  for: [what, justification]
- id: execute
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 176
  has: success = execute(to, value, data, operation
  says: then it executes the signed call or delegatecall
  for: [what, justification]
- id: legacy1271
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 285
  has: require(ISignatureValidator(currentOwner).isValidSignature(data, contractSignature) == EIP1271_MAGIC_VALUE,
    "GS024");
  says: a contract signature (v == 0) is checked by the owner's isValidSignature(bytes,bytes)
  for: [action, justification, notes]
- id: magic
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/interfaces/ISignatureValidator.sol
  line: 6
  has: bytes4 internal constant EIP1271_MAGIC_VALUE = 0x20c13b0b;
  says: the magic value is the legacy one of isValidSignature(bytes,bytes)
  for: [action, notes]
- id: approved
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 291
  has: require(msg.sender == currentOwner || approvedHashes[currentOwner][dataHash] != 0, "GS025");
  says: v == 1 accepts an owner that sends the transaction or approved the hash on-chain
  for: [notes]
- id: ethsign
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 295
  has: currentOwner = ecrecover(keccak256(abi.encodePacked(
  says: v > 30 recovers an eth_sign signature with ecrecover
  for: [evidence-1, notes]
- id: ecdsa
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 299
  has: currentOwner = ecrecover(dataHash, v, r, s);
  says: otherwise the owner is recovered with ecrecover from the transaction hash
  for: [what, evidence-1, justification]
- id: member
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 301
  has: require(currentOwner > lastOwner && owners[currentOwner] != address(0) && currentOwner != SENTINEL_OWNERS,
    "GS026");
  says: the recovered or named address only has to be an owner
  for: [what, evidence-1, justification]
- id: sel-legacy
  selector: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  fn: isValidSignature(bytes,bytes)
  says: the singleton's code holds the legacy selector 0x20c13b0b
  for: [action, notes]
- id: sel-final
  selector: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  fn: isValidSignature(bytes32,bytes)
  absent: true
  says: the final ERC-1271 selector 0x1626ba7e is not in the singleton's code
  for: [action, notes]
- id: swap
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/base/OwnerManager.sol
  lines:
  - 94
  - 98
  has: function swapOwner( address prevOwner, address oldOwner, address newOwner ) public authorized {
  says: swapOwner replaces an owner and is authorized only
  for: [action, justification]
- id: selfauth
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/common/SelfAuthorized.sol
  line: 8
  has: require(msg.sender == address(this), "GS031");
  says: authorized means a call from the Safe itself
  for: [action, justification]
- id: threshold
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  fn: "getOwners()(address[])"
  is: ["0x22035d5b22af93b78ffcc1b00a92ccbd6110fd34", "0x521fe3e33ec436d66b3dafbd853ec277ccea9506", "0x576a264422adabf33ad5600ed0f405f141f0de9b", "0x165f0a4af4cf9b5533b409a9dd60a0a2aa3b29cb", "0x6d95510b4a18ed52c4caf0c200f6079a9a48051a", "0x0f3082898250cb01a25aaaff237f496257fb2da4", "0x2ed2c72292ce22b0e9f2903d3637b43b0d1797e4"]
  says: "the seven owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x22035d5b22af93b78ffcc1b00a92ccbd6110fd34"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0x521fe3e33ec436d66b3dafbd853ec277ccea9506"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x576a264422adabf33ad5600ed0f405f141f0de9b"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0x165f0a4af4cf9b5533b409a9dd60a0a2aa3b29cb"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0x6d95510b4a18ed52c4caf0c200f6079a9a48051a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-6
  code: "0x0f3082898250cb01a25aaaff237f496257fb2da4"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-7
  code: "0x2ed2c72292ce22b0e9f2903d3637b43b0d1797e4"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x41521d91af0bdcaabdd14f16cc55a3a8f861a3f2b2719e2598d83d0ca2ec39b1000000000000000000000000000000000000000000000000000000000000001c241f0e381815c8a6f9ac813613fa96dd3163b766507e6c65a4ee5c3fa3a0e3ef32860dc84f32565f86003b336060bb7bbc396148e2c92cf21e8dde6eb1096afb"
  is: "0x000000000000000000000000576a264422adabf33ad5600ed0f405f141f0de9b"
  says: "this owner's signature in a transaction the Safe ran, 0x27e73a6a, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-4-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x41521d91af0bdcaabdd14f16cc55a3a8f861a3f2b2719e2598d83d0ca2ec39b1000000000000000000000000000000000000000000000000000000000000001c024fec6495a2615b7d1b69b007009ead56c16f61d9b03080d71c71c80c5f7ff633ba1ee9242cf798cbdf3b7360695e9dd69622a22a9ed4c3418ac05a56d6323e"
  is: "0x000000000000000000000000165f0a4af4cf9b5533b409a9dd60a0a2aa3b29cb"
  says: "this owner's signature in a transaction the Safe ran, 0x27e73a6a, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0x6d95510b4a18ed52c4caf0c200f6079a9a48051a"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-6-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xa622fa5556b1dfcebf4ce51fc59158b158bdf6595db34ef29c68f7bd04ec0866000000000000000000000000000000000000000000000000000000000000001bf10cb4bbed3931df0bb383068fe399ad4e7d18bab5fd4e81c55ea409490bbe1968340d6fc6aec96529897cffcde1306d384f9b9bceb71c593d38c608f15d04c5"
  is: "0x0000000000000000000000000f3082898250cb01a25aaaff237f496257fb2da4"
  says: "this owner's signature in a transaction the Safe ran, 0x37f7c5db, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-7-sent
  nonce: "0x2ed2c72292ce22b0e9f2903d3637b43b0d1797e4"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  fn: "nonce()(uint256)"
  is: 201
  says: "the Safe has run 201 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2"
  fn: "balanceOf(address)(uint256)"
  args: ["0xfcf069d51559c68e34ed47e3cc15cb18792f115e"]
  is: 394057499808231483384
  says: "the Safe holds 394 WETH"
  for: [what, evidence-3]
- id: taken
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  data: "0x6a761202000000000000000000000000c02aaa39b223fe8d0a0e5c4f27ead9083c756cc20000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000155ca57844fc3267f80000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c305cd8f96803ac81a957d115e3ceaa6c1acb4d65c005876b4d0cd3738dbd83a504cf2d51dc9a842bdb1f25126de1e38d48ac9ff281558d0e0fe6bb4559bf858f41c770cfdfc34f678f4c016e2f58798f8d485e3b97f81d215b34a4214a39965b845283698347323f700e532a820f9556afff000d4a9bf7cad0133413f18f91cb6f81b27e6b39206d28c12b4b7b81684b7fb2c55ffe6f6e1a1a0387b6dc5ccd31c32cb02e99d235a5469903806dbdee98912b7bcf1994dd2f6ced367de51d5549f67a31c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xfcf069d51559c68e34ed47e3cc15cb18792f115e":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their signatures send all of the WETH to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  data: "0x6a761202000000000000000000000000c02aaa39b223fe8d0a0e5c4f27ead9083c756cc20000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000155ca57844fc3267f80000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c305cd8f96803ac81a957d115e3ceaa6c1acb4d65c005876b4d0cd3738dbd83a504cf2d51dc9a842bdb1f25126de1e38d48ac9ff281558d0e0fe6bb4559bf858f41c770cfdfc34f678f4c016e2f58798f8d485e3b97f81d215b34a4214a39965b845283698347323f700e532a820f9556afff000d4a9bf7cad0133413f18f91cb6f81b27e6b39206d28c12b4b7b81684b7fb2c55ffe6f6e1a1a0387b6dc5ccd31c32cb02e99d235a5469903806dbdee98912b7bcf1994dd2f6ced367de51d5549f67a31c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  data: "0x6a761202000000000000000000000000c02aaa39b223fe8d0a0e5c4f27ead9083c756cc20000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000155ca57844fc3267f80000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c305cd8f96803ac81a957d115e3ceaa6c1acb4d65c005876b4d0cd3738dbd83a504cf2d51dc9a842bdb1f25126de1e38d48ac9ff281558d0e0fe6bb4559bf858f41c770cfdfc34f678f4c016e2f58798f8d485e3b97f81d215b34a4214a39965b845283698347323f700e532a820f9556afff000d4a9bf7cad0133413f18f91cb6f81b27e6b39206d28c12b4b7b81684b7fb2c55ffe6f6e1a1a0387b6dc5ccd31c32cb02e99d235a5469903806dbdee98912b7bcf1994dd2f6ced367de51d5549f67a31c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xfcf069d51559c68e34ed47e3cc15cb18792f115e":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000022035d5b22af93b78ffcc1b00a92ccbd6110fd34000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xfcf069d51559c68e34ed47e3cc15cb18792f115e"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000022035d5b22af93b78ffcc1b00a92ccbd6110fd34000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: who-paid
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/30186d36471fe76ff11c40c33bec2211969de880/safe-cards/whose/group-b3.md"
  says: "who paid in and took out, and the owners' share of what it holds today"
  for: [whose, notes]
sources:
- who: "parithosh:01a25a43-beea, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews:
- who: "CPerezz:census-01a28342-ConfirmB, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: 3 of 7, all seven code-empty; five exposed (nonces on owners 5 and 7, ecrecover on 3, 4 and 6), at least the three needed; value $1,724,091 = tool; owners' 71-83%, rest untied: mixed fits."
  claims: "dacdce0c54993a5a4496b2119b97de35df1074abc6c3559d83a6a6f7dd203dd5"
related: []
---

## What happens

This Safe runs any transaction that three of its seven owners sign. All seven owners are ECDSA keys. A quantum attacker who derives three of them can take all it holds, above all 394 WETH.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0xd9db270c1b5e3bd161e8c8503c55ceabee709552#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0xfcf069d51559c68e34ed47e3cc15cb18792f115e#readProxyContract) needs three of its seven owners, none with code.
- In a simulation, three test keys in the owners' places make the Safe send all its [WETH](https://etherscan.io/address/0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2?a=0xfcf069d51559c68e34ed47e3cc15cb18792f115e) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 3 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0xfcf069d51559c68e34ed47e3cc15cb18792f115e: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 332.71 ETH + 9 priced tokens = $1,724,091
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: WETH $607k, USDT $559k, ETH $512k, USDC $44k, wstETH $2k.
- Known keys: five of the seven owners have signed on chain by the block, three of them only in a transaction of this Safe. Three are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). Two owners paid in $2.7M and took out $144k, 0x2ed2c722 the most. 0xa43fa122, a wallet contract tied to the owners, paid in $174k; where that came from isn't read, so it doesn't count as theirs. One former owner counts as owner. Of what it holds today, 71 to 83% is the owners' by three ways of counting. The rest came from other accounts, the most from 0x56eddb7a ($390k), 0xf89d7b9c ($201k), 0xa43fa122 ($174k); nothing shows whose it is. So part is the owners' own and part isn't shown to be.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
