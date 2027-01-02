---
id: safeproxy-a43dd771-owner-ecdsa-keys
format: 2
title: "Two forged owner keys can empty this 2-of-3 Safe"
status: confirmed
severity: MEDIUM
justification: "Two forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  name: "SafeProxy"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d#code
  proxy_of: "0xff51a5898e281db6dfc7855790607438df2ca44b"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1330048
  whose: mixed
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes32,bytes)."
evidence_level: executed
checks:
- id: exec
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 147
  has: checkSignatures(msg.sender, txHash, signatures);
  says: execTransaction checks the owners' signatures over the transaction hash
  for: [what, justification]
- id: exec-call
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 180
  has: success = execute(to, value, data, operation,
  says: then it executes whatever call or delegatecall the owners signed
  for: [what, justification]
- id: ecdsa
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 336
  has: currentOwner = ecrecover(dataHash, uint8(v), r, s);
  says: an owner's signature is recovered with ECDSA
  for: [what, evidence-1, justification]
- id: ethsign
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 332
  has: currentOwner = ecrecover(keccak256(abi.encodePacked(
  says: an eth_sign signature is recovered with ECDSA too
  for: [evidence-1, notes]
- id: isowner
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 338
  has: owners[currentOwner] == address(0)
  says: each recovered or named address must be an owner
  for: [what, evidence-1, justification]
- id: approve
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 328
  has: if (executor != currentOwner && approvedHashes[currentOwner][dataHash] == 0)
  says: an owner also counts if it sends the transaction or approved the hash on-chain
  for: [notes]
- id: erc1271
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 270
  has: ISignatureValidator(owner).isValidSignature(dataHash, contractSignature) != EIP1271_MAGIC_VALUE
  says: a contract owner is asked through isValidSignature(bytes32,bytes) with the full signature
  for: [action, justification, notes]
- id: magic
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/interfaces/ISignatureValidator.sol
  line: 7
  has: bytes4 internal constant EIP1271_MAGIC_VALUE = 0x1626ba7e;
  says: the answer it wants is the final ERC-1271 magic value
  for: [action, notes]
- id: magic-code
  bytecode: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  has: 631626ba7e
  says: the singleton's code holds the final ERC-1271 selector
  for: [action, notes]
- id: legacy-absent
  bytecode: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  has: 20c13b0b
  absent: true
  says: the singleton's code does not hold the legacy isValidSignature(bytes,bytes) value
  for: [action, notes]
- id: swap
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/base/OwnerManager.sol
  lines:
  - 90
  - 102
  has: owners[newOwner] = owners[oldOwner]; owners[prevOwner] = newOwner; owners[oldOwner] = address(0);
  says: swapOwner puts a new owner in place of an old one
  for: [action, justification]
- id: swap-auth
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/base/OwnerManager.sol
  line: 90
  has: function swapOwner(address prevOwner, address oldOwner, address newOwner) public override authorized
  says: swapOwner is authorized only
  for: [action]
- id: self
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/common/SelfAuthorized.sol
  line: 12
  has: if (msg.sender != address(this)) revertWithError("GS031");
  says: authorized functions run only when the Safe calls itself, that is through an owner-approved transaction
  for: [action, justification]
- id: threshold
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  fn: "getOwners()(address[])"
  is: ["0xf50ec5668242c332be99a495d0d0c2bfb3dc21ea", "0x4ec9904c6d4ebcf205271e74d80f5b462231aab2", "0x68b3924e379c2bad243aac9a47265854cdc3d8c3"]
  says: "the three owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0xf50ec5668242c332be99a495d0d0c2bfb3dc21ea"
  is: delegation
  says: "this owner has an EIP-7702 delegation; its ECDSA key still signs here"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0x4ec9904c6d4ebcf205271e74d80f5b462231aab2"
  is: delegation
  says: "this owner has an EIP-7702 delegation; its ECDSA key still signs here"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x68b3924e379c2bad243aac9a47265854cdc3d8c3"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-sent
  nonce: "0xf50ec5668242c332be99a495d0d0c2bfb3dc21ea"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-2-sent
  nonce: "0x4ec9904c6d4ebcf205271e74d80f5b462231aab2"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  fn: "VERSION()(string)"
  is: "1.5.0"
  says: "the Safe runs version 1.5.0"
  for: [notes]
- id: singleton
  storage: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  slot: "0x0"
  is: "0x000000000000000000000000ff51a5898e281db6dfc7855790607438df2ca44b"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  fn: "nonce()(uint256)"
  is: 2
  says: "the Safe has run 2 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xca11bde05977b3631167028862be2a173976ca11"
  fn: "getEthBalance(address)(uint256)"
  args: ["0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"]
  is: 863956185028338532438
  says: "the Safe holds 864 ETH"
  for: [what, evidence-3]
- id: taken
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  data: "0x6a761202000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000002ed5ccf4d8e3c640560000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000016000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082c13ec05fe115e8129c36fc95ad12f65523f5ec0bb5fbee35e612d0b475572d271d7037eb82cfb46008312c5e5614558fab0fa652e4b9c83c393439f82ee19e771bbcfa7bd0a6df33e774f33790af46cf9d80fc2e63e811abba1a691295de05809d2d97af9b74531eceef6aa53e63da28a62880509f9746ca83881b0862aaded8151b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their signatures send all of the ETH to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  data: "0x6a761202000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000002ed5ccf4d8e3c640560000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000016000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082c13ec05fe115e8129c36fc95ad12f65523f5ec0bb5fbee35e612d0b475572d271d7037eb82cfb46008312c5e5614558fab0fa652e4b9c83c393439f82ee19e771bbcfa7bd0a6df33e774f33790af46cf9d80fc2e63e811abba1a691295de05809d2d97af9b74531eceef6aa53e63da28a62880509f9746ca83881b0862aaded8151b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  data: "0x6a761202000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000002ed5ccf4d8e3c640560000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000016000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082c13ec05fe115e8129c36fc95ad12f65523f5ec0bb5fbee35e612d0b475572d271d7037eb82cfb46008312c5e5614558fab0fa652e4b9c83c393439f82ee19e771bbcfa7bd0a6df33e774f33790af46cf9d80fc2e63e811abba1a691295de05809d2d97af9b74531eceef6aa53e63da28a62880509f9746ca83881b0862aaded8151b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000f50ec5668242c332be99a495d0d0c2bfb3dc21ea000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000f50ec5668242c332be99a495d0d0c2bfb3dc21ea000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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
- who: "CPerezz:census-01a28342-StampD, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Safe 1.5.0, 2 of 3 plain keys; two owners have nonce 6 and 2 (7702-delegated, key still signs); owners' share 98.9% in all three leaves 1.1% untied, so mixed holds; value.usd equals the tool."
  claims: "38e7796912f064b4176d3444c2739cc8212f1b2a5288115fa788e4cce8514b15"
related: []
---

## What happens

This Safe runs any transaction that two of its three owners sign. All three owners are ECDSA keys. A quantum attacker who derives two of them can take all it holds, above all 864 ETH.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0xff51a5898e281db6dfc7855790607438df2ca44b#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d#readProxyContract) needs two of its three owners; two of them carry an EIP-7702 delegation.
- In a simulation, two test keys in the owners' places make the Safe send all its [ETH](https://etherscan.io/address/0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 2 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes32,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 123 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0xa43dd7715c4c318da6fa76847a4d9b5518fa3d4d: verified, name SafeProxy
- value at block 26,740,000: 863.96 ETH + 0 priced tokens = $1,330,048
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: ETH $1.33M.
- Known keys: two of the three owners have signed on chain by the block. Two are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). The owner 0xf50ec566 paid in $1.3M; the owners took out $2k. No owner was ever removed. Of what it holds today, about 99% is the owners' by three ways of counting. The rest came from other accounts, the most from 0x316e96d6 ($16k); nothing shows whose it is. So part is the owners' own and part isn't shown to be.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
