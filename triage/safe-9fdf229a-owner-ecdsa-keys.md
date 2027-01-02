---
id: safe-9fdf229a-owner-ecdsa-keys
format: 2
title: "Three forged owner keys can empty this 3-of-8 Safe"
status: candidate
severity: MEDIUM
justification: "Three forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1352025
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
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  fn: "getOwners()(address[])"
  is: ["0x618b19acd5423599143957316a4d8ac3f460202e", "0x1dff3991baf6470ee8ee423d62a8f5a5a25de150", "0x2d8b3b2931fbdb0d4a20c65a0641820f2feb4440", "0xf1261ee8bada7b3c284a7a8ec120dfdb5df7baf7", "0xcedc0a3ca49c40a9b5bd585bf214d0bb198a9ede", "0x9afeab44502c468f88b627dbd005fe4055e7cb92", "0x4da627d2ea6d8f474be8cb571e28a33c94a6ecae", "0x6d65a688e9a326a631be0b8e7290f0918c729687"]
  says: "the eight owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x618b19acd5423599143957316a4d8ac3f460202e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0x1dff3991baf6470ee8ee423d62a8f5a5a25de150"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x2d8b3b2931fbdb0d4a20c65a0641820f2feb4440"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0xf1261ee8bada7b3c284a7a8ec120dfdb5df7baf7"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0xcedc0a3ca49c40a9b5bd585bf214d0bb198a9ede"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-6
  code: "0x9afeab44502c468f88b627dbd005fe4055e7cb92"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-7
  code: "0x4da627d2ea6d8f474be8cb571e28a33c94a6ecae"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-8
  code: "0x6d65a688e9a326a631be0b8e7290f0918c729687"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-sent
  nonce: "0x618b19acd5423599143957316a4d8ac3f460202e"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-2-sent
  nonce: "0x1dff3991baf6470ee8ee423d62a8f5a5a25de150"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0x2d8b3b2931fbdb0d4a20c65a0641820f2feb4440"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-sent
  nonce: "0xf1261ee8bada7b3c284a7a8ec120dfdb5df7baf7"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xb2bea8d824b08f5e8ddf2aa9c98044c7245ff44ac472ca4f86f8675093527793000000000000000000000000000000000000000000000000000000000000001c97d7c4e71e575bed2d3c34ad4fd19699248dcdc42bc826c358d5e2d1e7997fb5218de83e827105ea16147ef27d8a66b4dddbc5f25c2c85f644901e579cf0ea90"
  is: "0x000000000000000000000000cedc0a3ca49c40a9b5bd585bf214d0bb198a9ede"
  says: "this owner's signature in a transaction the Safe ran, 0xd8f4f00c, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-6-sent
  nonce: "0x9afeab44502c468f88b627dbd005fe4055e7cb92"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-7-sent
  nonce: "0x4da627d2ea6d8f474be8cb571e28a33c94a6ecae"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-8-sent
  nonce: "0x6d65a688e9a326a631be0b8e7290f0918c729687"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  fn: "nonce()(uint256)"
  is: 392
  says: "the Safe has run 392 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  fn: "balanceOf(address)(uint256)"
  args: ["0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"]
  is: 830002262176
  says: "the Safe holds 830,002 USDT"
  for: [what, evidence-3]
- id: taken
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  data: "0x6a761202000000000000000000000000dac17f958d2ee523a2206206994597c13d831ec70000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000c13ffd70a00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c32422346610d974a50906f8f20574f38f2ee4a199ea4508416ab5eef36a7888867d57aa498fa4d1ad3910149cce2e5c8b30b5756c6822348baac0a849e1bdc10d1ca6af1a4e45fa9e4aa1f26d2af2329e5b928ac4b165fe9bf46080169ce4a884262a1442a421b229f945d8650756739fadcc68eefdfc63cd23535b544f8bdbaab91c19b1c4d0a5626904ea131482e456f98b62a1c4c065c3e6a1ab53de3dabf194961b011bb5425dc32868c08f90a7b8e6a8991667dca437127669a6a80c3de0d0ca1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their signatures send all of the USDT to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  data: "0x6a761202000000000000000000000000dac17f958d2ee523a2206206994597c13d831ec70000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000c13ffd70a00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c32422346610d974a50906f8f20574f38f2ee4a199ea4508416ab5eef36a7888867d57aa498fa4d1ad3910149cce2e5c8b30b5756c6822348baac0a849e1bdc10d1ca6af1a4e45fa9e4aa1f26d2af2329e5b928ac4b165fe9bf46080169ce4a884262a1442a421b229f945d8650756739fadcc68eefdfc63cd23535b544f8bdbaab91c19b1c4d0a5626904ea131482e456f98b62a1c4c065c3e6a1ab53de3dabf194961b011bb5425dc32868c08f90a7b8e6a8991667dca437127669a6a80c3de0d0ca1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  data: "0x6a761202000000000000000000000000dac17f958d2ee523a2206206994597c13d831ec70000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000c13ffd70a00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c32422346610d974a50906f8f20574f38f2ee4a199ea4508416ab5eef36a7888867d57aa498fa4d1ad3910149cce2e5c8b30b5756c6822348baac0a849e1bdc10d1ca6af1a4e45fa9e4aa1f26d2af2329e5b928ac4b165fe9bf46080169ce4a884262a1442a421b229f945d8650756739fadcc68eefdfc63cd23535b544f8bdbaab91c19b1c4d0a5626904ea131482e456f98b62a1c4c065c3e6a1ab53de3dabf194961b011bb5425dc32868c08f90a7b8e6a8991667dca437127669a6a80c3de0d0ca1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000618b19acd5423599143957316a4d8ac3f460202e000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000618b19acd5423599143957316a4d8ac3f460202e000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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

This Safe runs any transaction that three of its eight owners sign. All eight owners are ECDSA keys. A quantum attacker who derives three of them can take all it holds, above all 830,002 USDT.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0x41675c099f32341bf84bfc5382af534df5c7461a#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f#readProxyContract) needs three of its eight owners, none with code.
- In a simulation, three test keys in the owners' places make the Safe send all its [USDT](https://etherscan.io/address/0xdac17f958d2ee523a2206206994597c13d831ec7?a=0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 3 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify and Etherscan (a Similar Match only) for 0x9fdf229a8138a3eb5af10336a4d207f6a47aac9f: not verified; Etherscan shows only a Similar Match of 0xbe6e7581935360ae1a562d4702c318e0978c932f, a lead
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.06 ETH + 3 priced tokens = $1,352,025
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: USDT $829k, USDC $523k.
- Known keys: eight of the eight owners have signed on chain by the block, one of them only in a transaction of this Safe. Three are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. Eight former owners count as owners. Of what it holds today, none is shown to be the owners'. The rest came from other accounts, the most from 0xa0e6ebf7 ($5.8M), 0x1cc9b9b7 ($4.3M), 0x601df4f5 ($4.2M). Nothing shows whose that is.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
