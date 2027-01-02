---
id: safeproxy-c3bfc8c2-owner-ecdsa-keys
format: 2
title: "Three forged owner keys can empty this 3-of-5 Safe"
status: confirmed
severity: MEDIUM
justification: "Three forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  name: "SafeProxy"
  project: decentraland
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c#code
  proxy_of: "0xff51a5898e281db6dfc7855790607438df2ca44b"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1757926
  whose: operator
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
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  fn: "getOwners()(address[])"
  is: ["0x7a7280e299b79b7bd14d7501e3a03a0b77541622", "0x8dd060ad7f867ad890490fd87657c1b7e63c622f", "0xd6eff8f07caf3443a1178407d3de4129149d6ef6", "0x5b5cc427c1d81db4f94de4d51d85ce122d63e244", "0x3f6b1d01b6823ab235fc343069b62b6472774cd1"]
  says: "the five owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x7a7280e299b79b7bd14d7501e3a03a0b77541622"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0x8dd060ad7f867ad890490fd87657c1b7e63c622f"
  is: delegation
  says: "this owner has an EIP-7702 delegation; its ECDSA key still signs here"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0xd6eff8f07caf3443a1178407d3de4129149d6ef6"
  is: delegation
  says: "this owner has an EIP-7702 delegation; its ECDSA key still signs here"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0x5b5cc427c1d81db4f94de4d51d85ce122d63e244"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0x3f6b1d01b6823ab235fc343069b62b6472774cd1"
  is: delegation
  says: "this owner has an EIP-7702 delegation; its ECDSA key still signs here"
  for: [what, evidence-2, justification, notes]
- id: owner-1-sent
  nonce: "0x7a7280e299b79b7bd14d7501e3a03a0b77541622"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-2-sent
  nonce: "0x8dd060ad7f867ad890490fd87657c1b7e63c622f"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0xd6eff8f07caf3443a1178407d3de4129149d6ef6"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-sent
  nonce: "0x5b5cc427c1d81db4f94de4d51d85ce122d63e244"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0x3f6b1d01b6823ab235fc343069b62b6472774cd1"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  fn: "VERSION()(string)"
  is: "1.5.0"
  says: "the Safe runs version 1.5.0"
  for: [notes]
- id: singleton
  storage: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  slot: "0x0"
  is: "0x000000000000000000000000ff51a5898e281db6dfc7855790607438df2ca44b"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  fn: "nonce()(uint256)"
  is: 2
  says: "the Safe has run 2 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xca11bde05977b3631167028862be2a173976ca11"
  fn: "getEthBalance(address)(uint256)"
  args: ["0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"]
  is: 552928479553966402735
  says: "the Safe holds 553 ETH"
  for: [what, evidence-3]
- id: taken
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  data: "0x6a761202000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000001df96c929d1b016caf00000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000160000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3cb45d224d6be85485b66a45c3a3dc987b04f5672854cc715760af25c2e7f6ea512f59652d6872cd62eb6578c10ec3088dda81819975ae79f21e87d721cdb2deb1b8984fa908a9c0d55befdf289b97066e6a9f5c65a17f64bb4b298f0d4eeaa259553156f291749e79782f96a54ca3323b478d92556e14eb726f8c776e8225b0fb11bfe193b100dd9f270861f9faa03ee70e0a018dd9e6e613cae513a67ddff284cb204fc42114e3cec7f02c0c97e60896e776508050aa29ff215df284cac07c9c9831c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their signatures send all of the ETH to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  data: "0x6a761202000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000001df96c929d1b016caf00000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000160000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3cb45d224d6be85485b66a45c3a3dc987b04f5672854cc715760af25c2e7f6ea512f59652d6872cd62eb6578c10ec3088dda81819975ae79f21e87d721cdb2deb1b8984fa908a9c0d55befdf289b97066e6a9f5c65a17f64bb4b298f0d4eeaa259553156f291749e79782f96a54ca3323b478d92556e14eb726f8c776e8225b0fb11bfe193b100dd9f270861f9faa03ee70e0a018dd9e6e613cae513a67ddff284cb204fc42114e3cec7f02c0c97e60896e776508050aa29ff215df284cac07c9c9831c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  data: "0x6a761202000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000001df96c929d1b016caf00000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000160000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3cb45d224d6be85485b66a45c3a3dc987b04f5672854cc715760af25c2e7f6ea512f59652d6872cd62eb6578c10ec3088dda81819975ae79f21e87d721cdb2deb1b8984fa908a9c0d55befdf289b97066e6a9f5c65a17f64bb4b298f0d4eeaa259553156f291749e79782f96a54ca3323b478d92556e14eb726f8c776e8225b0fb11bfe193b100dd9f270861f9faa03ee70e0a018dd9e6e613cae513a67ddff284cb204fc42114e3cec7f02c0c97e60896e776508050aa29ff215df284cac07c9c9831c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000007a7280e299b79b7bd14d7501e3a03a0b77541622000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000007a7280e299b79b7bd14d7501e3a03a0b77541622000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: who-paid
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/30186d36471fe76ff11c40c33bec2211969de880/safe-cards/whose/group-b3.md"
  says: "who paid in and took out, and the owners' share of what it holds today"
  for: [whose, notes]
- id: named-by
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/0fdfe091c515aceb389e43cb4a55b95e3a1b3bdc/money-owners/named-safes.md"
  says: "Decentraland's documentation names this Safe as its DAO's treasury wallet"
  for: [project, whose, notes]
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
  note: "tools/verify_card.py, another model, from --prepare: Safe 1.5.0, 3 of 5, all five owners with nonce above 0; owners' share 0% in all three; Decentraland's doc names it the DAO treasury multisig, so operator and project hold; value.usd equals the tool."
  claims: "ea73e2d5e41c86ccbe2631aadbfd30cb9c6ab044d8644be1c9d1c321db3d8881"
related: []
---

## What happens

This Safe runs any transaction that three of its five owners sign. All five owners are ECDSA keys. A quantum attacker who derives three of them can take all it holds, above all 553 ETH.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0xff51a5898e281db6dfc7855790607438df2ca44b#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c#readProxyContract) needs three of its five owners; three of them carry an EIP-7702 delegation.
- In a simulation, three test keys in the owners' places make the Safe send all its [ETH](https://etherscan.io/address/0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 3 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes32,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 123 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0xc3bfc8c27e69ade0b852de1524ae1e9d2019303c: verified, name SafeProxy
- value at block 26,740,000: 552.93 ETH + 5 priced tokens = $1,757,926, of it $223,420 on deposit, net of debt
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: ETH $851k, stETH $524k, steakUSDC $223k, cbBTC $85k, DAI $71k, USDT $4k. `value.usd` doesn't count MANA $679k. That price is DefiLlama's for the time of block 26,740,000 (2026-12-30 02:00 UTC).
- Known keys: five of the five owners have signed on chain by the block. Three are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. No owner was ever removed. Decentraland's own documentation names this Safe as the DAO's treasury wallet (check named-by). So the money is read as the DAO's own.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
