---
id: safe-c24f0e54-owner-ecdsa-keys
format: 2
title: "Four forged owner keys can empty this 4-of-7 Safe"
status: candidate
severity: MEDIUM
justification: "Four forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1624992
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes,bytes)."
evidence_level: executed
checks:
- id: checked
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 172
  has: checkSignatures(txHash, txHashData, signatures);
  says: execTransaction checks the owners' signatures before it executes
  for: [what, justification]
- id: exec
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 203
  has: success = execute(to, value, data, operation,
  says: execTransaction then executes any call with any value
  for: [what, justification]
- id: ecdsa
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 329
  has: currentOwner = ecrecover(dataHash, v, r, s);
  says: an ordinary signature slot is recovered with ECDSA
  for: [what, evidence-1, justification]
- id: owner-match
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 331
  has: owners[currentOwner] != address(0)
  says: the recovered address only has to be a current owner; the owner's account is not asked
  for: [what, evidence-1, justification]
- id: legacy-1271
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 315
  has: ISignatureValidator(currentOwner).isValidSignature(data, contractSignature) == EIP1271_MAGIC_VALUE
  says: a contract owner is asked through isValidSignature(bytes,bytes)
  for: [action, justification, notes]
- id: legacy-magic
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/interfaces/ISignatureValidator.sol
  line: 6
  has: bytes4 internal constant EIP1271_MAGIC_VALUE = 0x20c13b0b;
  says: the answer expected is the legacy magic 0x20c13b0b
  for: [action, notes]
- id: legacy-bytecode
  bytecode: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  has: 6320c13b0b
  says: the singleton pushes the legacy selector 0x20c13b0b
  for: [action, notes]
- id: no-final-1271
  bytecode: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  has: 1626ba7e
  absent: true
  says: the final ERC-1271 selector 0x1626ba7e is not in the singleton
  for: [action, notes]
- id: swap
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/base/OwnerManager.sol
  line: 99
  has: function swapOwner(address prevOwner, address oldOwner, address newOwner) public authorized
  says: swapOwner replaces an owner, through a call by the Safe itself
  for: [action, justification]
- id: swap-set
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/base/OwnerManager.sol
  lines:
  - 107
  - 109
  has: owners[prevOwner] = newOwner;
  says: swapOwner puts the new owner in the old one's place and removes the old one
  for: [action]
- id: self-call
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/common/SelfAuthorized.sol
  line: 10
  has: require(msg.sender == address(this), "GS031");
  says: owner changes need a Safe transaction, so its owners have to approve them
  for: [action, justification]
- id: threshold
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  fn: "getThreshold()(uint256)"
  is: 4
  says: "four owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  fn: "getOwners()(address[])"
  is: ["0x9934c979ebb79b0705f7497cd8c67165e8f6fda7", "0x0b29e5c7a2d37237f9e05074ea58466bed4d2cc2", "0xe9ed3bbac9884ca6f080a2dd7ef95c6c3c592f6d", "0x8c7cc2d36d798bb196f0aa5add304fc70459f59e", "0xc57d410de0bdee7060bea55686da66b6c479d594", "0x21790e5e1f1749fd548ce1be42009c8e40e0e259", "0x4976b809f880a0c020f79889a0236d161116d248"]
  says: "the seven owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x9934c979ebb79b0705f7497cd8c67165e8f6fda7"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0x0b29e5c7a2d37237f9e05074ea58466bed4d2cc2"
  is: delegation
  says: "this owner has an EIP-7702 delegation; its ECDSA key still signs here"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0xe9ed3bbac9884ca6f080a2dd7ef95c6c3c592f6d"
  is: delegation
  says: "this owner has an EIP-7702 delegation; its ECDSA key still signs here"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0x8c7cc2d36d798bb196f0aa5add304fc70459f59e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0xc57d410de0bdee7060bea55686da66b6c479d594"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-6
  code: "0x21790e5e1f1749fd548ce1be42009c8e40e0e259"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-7
  code: "0x4976b809f880a0c020f79889a0236d161116d248"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x03668409c32c08a39189f3dbc5451832303758539f1ba5ac3145cc25881e9dbe000000000000000000000000000000000000000000000000000000000000001bc3219f4da4d8cd198d272bca89bc8ebdd09eebe9eddb3c00d5665b1a7bf9c1a44fed6e6d13047ac037f4a9042b29f200ab90f64e46b5ffdf63373e661c41a870"
  is: "0x0000000000000000000000009934c979ebb79b0705f7497cd8c67165e8f6fda7"
  says: "this owner's signature in a transaction the Safe ran, 0x401b2825, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-2-sent
  nonce: "0x0b29e5c7a2d37237f9e05074ea58466bed4d2cc2"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0xe9ed3bbac9884ca6f080a2dd7ef95c6c3c592f6d"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xb4c49c492be969d54d8de53146885b7b0dac24420e433ac27277989d9bfb3eb3000000000000000000000000000000000000000000000000000000000000001bcf5089f5eca9698534d865f0021153dd4db4521ceab590222d88f7fa4063e26a2fde897b59ffc7559621c95715aa5f8acad0f614076ccf8e34c7cf469a2d1749"
  is: "0x0000000000000000000000008c7cc2d36d798bb196f0aa5add304fc70459f59e"
  says: "this owner's signature in a transaction the Safe ran, 0xf542aa6a, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-5-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x7f1d74bddfeedcdbab916c5bcaa5551903ba28cab8b127923363a48edfec8a1f000000000000000000000000000000000000000000000000000000000000001c28f44216faaf77121161c7b8f42c0fd9001097fb58c126b54df011cb66ae50c403d50d0efeb0103073fed8fb93a51a930dad55af44ba7ef0d7cbf48e1d9dac9d"
  is: "0x000000000000000000000000c57d410de0bdee7060bea55686da66b6c479d594"
  says: "this owner's signature in a transaction the Safe ran, 0x680f1c42, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-6-sent
  nonce: "0x21790e5e1f1749fd548ce1be42009c8e40e0e259"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-7-sent
  nonce: "0x4976b809f880a0c020f79889a0236d161116d248"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  fn: "nonce()(uint256)"
  is: 35
  says: "the Safe has run 35 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
  fn: "balanceOf(address)(uint256)"
  args: ["0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"]
  is: 1309826641258
  says: "the Safe holds 1,309,827 USDC"
  for: [what, evidence-3]
- id: taken
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000000000000130f7c06d6a0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001040af4259c173a843eedc7560bbdb117c9f29d9ea5530d81855d31cbfdb9607ece05dd5307587e7172a5ba197a0a9f4f69ea75e6378ae852df8aa1d075eac32c2e1c7d9027989ee4903868ed8d9097d56badd152239a078f5ee258fbbb689e81a0f27a34933b9735c997c131ce13702730f877944c529c9ed466aa8826dcb3e99eff1c84de97d2f16eea08784a1646d57c84593ee57be3c45f5e1e9659e96b7f38acb61ea40ca2d99882c2dfae5a6b6a2377c2ad16b14625df55fad2cc83966d8a55ed1cd2f30627feb76f5013ef6f2d4af149607e870ab1b5ab8eff93e54bbfc518ce2c6fe27c625d362a8c159e48b6c2c01a68187450a4a3fa6a5b5a2421dc4594cab91b00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x3dcd3d8d235c2798021d4b970a213f5ca99bb58d6f6db310de2f6515454131c7": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with four test keys set as owners, their signatures send all of the USDC to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000000000000130f7c06d6a0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001040af4259c173a843eedc7560bbdb117c9f29d9ea5530d81855d31cbfdb9607ece05dd5307587e7172a5ba197a0a9f4f69ea75e6378ae852df8aa1d075eac32c2e1c7d9027989ee4903868ed8d9097d56badd152239a078f5ee258fbbb689e81a0f27a34933b9735c997c131ce13702730f877944c529c9ed466aa8826dcb3e99eff1c84de97d2f16eea08784a1646d57c84593ee57be3c45f5e1e9659e96b7f38acb61ea40ca2d99882c2dfae5a6b6a2377c2ad16b14625df55fad2cc83966d8a55ed1cd2f30627feb76f5013ef6f2d4af149607e870ab1b5ab8eff93e54bbfc518ce2c6fe27c625d362a8c159e48b6c2c01a68187450a4a3fa6a5b5a2421dc4594cab91b00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000000000000130f7c06d6a0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001040af4259c173a843eedc7560bbdb117c9f29d9ea5530d81855d31cbfdb9607ece05dd5307587e7172a5ba197a0a9f4f69ea75e6378ae852df8aa1d075eac32c2e1c7d9027989ee4903868ed8d9097d56badd152239a078f5ee258fbbb689e81a0f27a34933b9735c997c131ce13702730f877944c529c9ed466aa8826dcb3e99eff1c84de97d2f16eea08784a1646d57c84593ee57be3c45f5e1e9659e96b7f38acb61ea40ca2d99882c2dfae5a6b6a2377c2ad16b14625df55fad2cc83966d8a55ed1cd2f30627feb76f5013ef6f2d4af149607e870ab1b5ab8eff93e54bbfc518ce2c6fe27c625d362a8c159e48b6c2c01a68187450a4a3fa6a5b5a2421dc4594cab91b00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000009934c979ebb79b0705f7497cd8c67165e8f6fda7000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000009934c979ebb79b0705f7497cd8c67165e8f6fda7000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: who-paid
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/30186d36471fe76ff11c40c33bec2211969de880/safe-cards/whose/group-b3.md"
  says: "who paid in and took out, and the owners' share of what it holds today"
  for: [notes]
sources:
- who: "parithosh:01a25a43-beea, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: []
---

## What happens

This Safe runs any transaction that four of its seven owners sign. All seven owners are ECDSA keys. A quantum attacker who derives four of them can take all it holds, above all 1,309,827 USDC.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0x41675c099f32341bf84bfc5382af534df5c7461a#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c#readProxyContract) needs four of its seven owners; two of them carry an EIP-7702 delegation.
- In a simulation, four test keys in the owners' places make the Safe send all its [USDC](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48?a=0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 4 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify and Etherscan (a Similar Match only) for 0xc24f0e54648fa1424a15bbeaca14551e9a8b5c2c: not verified; Etherscan shows only a Similar Match of 0xbe6e7581935360ae1a562d4702c318e0978c932f, a lead
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 33.90 ETH + 10 priced tokens = $1,624,992, of it $10 on deposit, net of debt
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: USDC $1.31M, USDT $174k, WBTC $62k, ETH $52k, AAVE $11k, LINK $7k. `value.usd` doesn't count USDY $103k. That price is DefiLlama's for the time of block 26,740,000 (2026-12-30 02:00 UTC).
- Known keys: seven of the seven owners have signed on chain by the block, three of them only in a transaction of this Safe. Four are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. 0xee16e20f paid in $19k, and gave an owner most of its ETH before that owner ran the Safe. One former owner counts as owner. Of what it holds today, under 1% is shown to be the owners'. The rest came from other accounts, the most from 0x6bed3f00 ($917k), 0xbd745fb0 ($202k), 0x8d54f6f6 ($152k). Nothing shows whose that is.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
