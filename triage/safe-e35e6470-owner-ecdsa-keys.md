---
id: safe-e35e6470-owner-ecdsa-keys
format: 2
title: "Three forged owner keys can empty this 3-of-5 Safe"
status: candidate
severity: MEDIUM
justification: "Three forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xe35e64702535f37a1fff99468228786585c47cdd"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe35e64702535f37a1fff99468228786585c47cdd#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1998760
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
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  fn: "getOwners()(address[])"
  is: ["0x0dc61d10c338db2b863521045b8e369fea6ba20f", "0x101829513abaf060d3f1a7cb51d0e70b61fc54f1", "0x4c7674b8ff8b08af4d0cb50b8cf91a0b493c0dd3", "0x26d4ef26bf13d66da0213776f5a327933c2fd18b", "0x4209a1877c5443c4c00ef6a08e61cb1d90375f8c"]
  says: "the five owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x0dc61d10c338db2b863521045b8e369fea6ba20f"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0x101829513abaf060d3f1a7cb51d0e70b61fc54f1"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x4c7674b8ff8b08af4d0cb50b8cf91a0b493c0dd3"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0x26d4ef26bf13d66da0213776f5a327933c2fd18b"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0x4209a1877c5443c4c00ef6a08e61cb1d90375f8c"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-sent
  nonce: "0x0dc61d10c338db2b863521045b8e369fea6ba20f"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x76fb21e23156b60b325f588bd69db18168588b5682e4a846ba8aa5389c2c1ebd000000000000000000000000000000000000000000000000000000000000001c5c64804d9f277a2c478feeff2e669cf2e0f663b40f48a340a2fc6da6d10c0f3348d19aace5c5c692f0d84e99d9d541677f7ba1aa14b85c4a106cb2036a4a5b25"
  is: "0x00000000000000000000000026d4ef26bf13d66da0213776f5a327933c2fd18b"
  says: "this owner's signature in a transaction the Safe ran, 0xdb01575f, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-5-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x76fb21e23156b60b325f588bd69db18168588b5682e4a846ba8aa5389c2c1ebd000000000000000000000000000000000000000000000000000000000000001ca94c79fe4fe8f56e2cbefe89524baf825faee70a728730e2929f7dd850790f38691897a293f40a55b102f6231348e6f303fe9b0dce97303436b57a2c10894eb9"
  is: "0x0000000000000000000000004209a1877c5443c4c00ef6a08e61cb1d90375f8c"
  says: "this owner's signature in a transaction the Safe ran, 0xdb01575f, shows its public key"
  for: [what, evidence-2, notes]
- id: version
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0xe35e64702535f37a1fff99468228786585c47cdd"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  fn: "nonce()(uint256)"
  is: 1
  says: "the Safe has run 1 transaction, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xe35e64702535f37a1fff99468228786585c47cdd"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
  fn: "balanceOf(address)(uint256)"
  args: ["0xe35e64702535f37a1fff99468228786585c47cdd"]
  is: 1000000000000
  says: "the Safe holds 1,000,000 USDC"
  for: [what, evidence-3]
- id: taken
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000e8d4a510000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3c11ecd731888c849be976c937aba7a079c9d2b11819fbbaf39f78722322a95fa1e9e23c527701b13897fc2d46fce1073352db353f676af2639a47a0fc6dc86e41c350650db86b145ca378284142d1f336d2c9f48e77a5c720dadfa756b3cb6646442e0fcc608324a681a3bf534689601c008d3ff0e8fe031b0998f079e7291bb921cb4c2ac93ae3d4f8e4bb60735b5906117df07ea7ac2615da399bd40636d92bfa21656e81605b98bf9595d3566d251d607e783c00d28858da41cb83fe5ea92a1b11c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xe35e64702535f37a1fff99468228786585c47cdd":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their signatures send all of the USDC to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000e8d4a510000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3c11ecd731888c849be976c937aba7a079c9d2b11819fbbaf39f78722322a95fa1e9e23c527701b13897fc2d46fce1073352db353f676af2639a47a0fc6dc86e41c350650db86b145ca378284142d1f336d2c9f48e77a5c720dadfa756b3cb6646442e0fcc608324a681a3bf534689601c008d3ff0e8fe031b0998f079e7291bb921cb4c2ac93ae3d4f8e4bb60735b5906117df07ea7ac2615da399bd40636d92bfa21656e81605b98bf9595d3566d251d607e783c00d28858da41cb83fe5ea92a1b11c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000e8d4a510000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3c11ecd731888c849be976c937aba7a079c9d2b11819fbbaf39f78722322a95fa1e9e23c527701b13897fc2d46fce1073352db353f676af2639a47a0fc6dc86e41c350650db86b145ca378284142d1f336d2c9f48e77a5c720dadfa756b3cb6646442e0fcc608324a681a3bf534689601c008d3ff0e8fe031b0998f079e7291bb921cb4c2ac93ae3d4f8e4bb60735b5906117df07ea7ac2615da399bd40636d92bfa21656e81605b98bf9595d3566d251d607e783c00d28858da41cb83fe5ea92a1b11c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xe35e64702535f37a1fff99468228786585c47cdd":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000dc61d10c338db2b863521045b8e369fea6ba20f000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xe35e64702535f37a1fff99468228786585c47cdd"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xe35e64702535f37a1fff99468228786585c47cdd"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000dc61d10c338db2b863521045b8e369fea6ba20f000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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

This Safe runs any transaction that three of its five owners sign. All five owners are ECDSA keys. A quantum attacker who derives three of them can take all it holds, above all 1,000,000 USDC.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0x41675c099f32341bf84bfc5382af534df5c7461a#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0xe35e64702535f37a1fff99468228786585c47cdd#readProxyContract) needs three of its five owners, none with code.
- In a simulation, three test keys in the owners' places make the Safe send all its [USDC](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48?a=0xe35e64702535f37a1fff99468228786585c47cdd) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 3 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0xe35e64702535f37a1fff99468228786585c47cdd: verified, name SafeProxy
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.00 ETH + 2 priced tokens = $1,998,760
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: USDC $1.00M, USDT $999k.
- Known keys: three of the five owners have signed on chain by the block, two of them only in a transaction of this Safe. Three are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. No owner was ever removed. Of what it holds today, none is shown to be the owners'. The rest came from other accounts, the most from 0x151c3a60 ($1.0M), 0x9c4e3458 ($999k). Nothing shows whose that is.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
