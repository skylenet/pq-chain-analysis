---
id: safe-ab05c0db-owner-ecdsa-keys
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
  address: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  name: "Safe"
  project: nara
  label:
  code: verified
  code_url: https://etherscan.io/address/0xab05c0db9d26e96a9dcedcafca23341316f6fe6f#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 333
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
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  fn: "getOwners()(address[])"
  is: ["0xea2ea7bd42650ac14f9b84b2571c51f23db341e2", "0x3beaab5e79e2588d575cfba48a74d59a9e94c4fa", "0x087e45aac127d340941dc63d6df51e80d4f382fd", "0x3e31a6b41a72ad4bab9bd8bd4a377b548d83b06b", "0x5c1c4a72ee79ff3a43e71be1b80200d7942dc830"]
  says: "the five owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0xea2ea7bd42650ac14f9b84b2571c51f23db341e2"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0x3beaab5e79e2588d575cfba48a74d59a9e94c4fa"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x087e45aac127d340941dc63d6df51e80d4f382fd"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0x3e31a6b41a72ad4bab9bd8bd4a377b548d83b06b"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0x5c1c4a72ee79ff3a43e71be1b80200d7942dc830"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-sent
  nonce: "0xea2ea7bd42650ac14f9b84b2571c51f23db341e2"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-2-sent
  nonce: "0x3beaab5e79e2588d575cfba48a74d59a9e94c4fa"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0x087e45aac127d340941dc63d6df51e80d4f382fd"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-sent
  nonce: "0x3e31a6b41a72ad4bab9bd8bd4a377b548d83b06b"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0x5c1c4a72ee79ff3a43e71be1b80200d7942dc830"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  fn: "nonce()(uint256)"
  is: 230
  says: "the Safe has run 230 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0x1dd91a111606382b77a917633ed90feaf25e0f76"
  fn: "balanceOf(address)(uint256)"
  args: ["0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"]
  is: 2475612571805102000000000
  says: "the Safe holds 2,475,613 mGLO"
  for: [what, evidence-3]
- id: taken
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  data: "0x6a7612020000000000000000000000001dd91a111606382b77a917633ed90feaf25e0f760000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000020c3b39f7433171674c000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c330fce822d5eaa332ceaf47e342d32217fd748047af58890064a4e19b4bb017fd79748c0c073752dbb135efb7ddc1512b7b5c2b4ad4deb6569fd2a1c83387cd7e1c74ead78ebe651e8bb5493692d08fb931673c33eebd313b23a627c28db39676fd12de6e27ec0ba55a881bd86751d110eeb659483d89c95875834a3ba9250bc6291c56a89cd2e1ec179ed817ea4125c3b94c00bca970e33e72b3bf2c58ce75802e575c4cd724307c42e57a30f5410752f274afc731de356370ef48494bea715cb7211c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their signatures send all of the mGLO to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  data: "0x6a7612020000000000000000000000001dd91a111606382b77a917633ed90feaf25e0f760000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000020c3b39f7433171674c000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c330fce822d5eaa332ceaf47e342d32217fd748047af58890064a4e19b4bb017fd79748c0c073752dbb135efb7ddc1512b7b5c2b4ad4deb6569fd2a1c83387cd7e1c74ead78ebe651e8bb5493692d08fb931673c33eebd313b23a627c28db39676fd12de6e27ec0ba55a881bd86751d110eeb659483d89c95875834a3ba9250bc6291c56a89cd2e1ec179ed817ea4125c3b94c00bca970e33e72b3bf2c58ce75802e575c4cd724307c42e57a30f5410752f274afc731de356370ef48494bea715cb7211c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  data: "0x6a7612020000000000000000000000001dd91a111606382b77a917633ed90feaf25e0f760000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000020c3b39f7433171674c000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c330fce822d5eaa332ceaf47e342d32217fd748047af58890064a4e19b4bb017fd79748c0c073752dbb135efb7ddc1512b7b5c2b4ad4deb6569fd2a1c83387cd7e1c74ead78ebe651e8bb5493692d08fb931673c33eebd313b23a627c28db39676fd12de6e27ec0ba55a881bd86751d110eeb659483d89c95875834a3ba9250bc6291c56a89cd2e1ec179ed817ea4125c3b94c00bca970e33e72b3bf2c58ce75802e575c4cd724307c42e57a30f5410752f274afc731de356370ef48494bea715cb7211c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000ea2ea7bd42650ac14f9b84b2571c51f23db341e2000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xab05c0db9d26e96a9dcedcafca23341316f6fe6f"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000ea2ea7bd42650ac14f9b84b2571c51f23db341e2000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: who-paid
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/30186d36471fe76ff11c40c33bec2211969de880/safe-cards/whose/group-b3.md"
  says: "who paid in and took out, and the owners' share of what it holds today"
  for: [notes]
- id: named-by
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/0fdfe091c515aceb389e43cb4a55b95e3a1b3bdc/money-owners/named-safes.md"
  says: "Nara's code names this Safe as its Investments wallet"
  for: [project, notes]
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

This Safe runs any transaction that three of its five owners sign. All five owners are ECDSA keys. A quantum attacker who derives three of them can take all it holds, above all 2,475,613 mGLO.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0x41675c099f32341bf84bfc5382af534df5c7461a#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0xab05c0db9d26e96a9dcedcafca23341316f6fe6f#readProxyContract) needs three of its five owners, none with code.
- In a simulation, three test keys in the owners' places make the Safe send all its [mGLO](https://etherscan.io/address/0x1dd91a111606382b77a917633ed90feaf25e0f76?a=0xab05c0db9d26e96a9dcedcafca23341316f6fe6f) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 3 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0xab05c0db9d26e96a9dcedcafca23341316f6fe6f: verified, name SafeProxy
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.00 ETH + 2 priced tokens = $333
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: mGLO $2.53M, USTB $1.35M. `value.usd` counts none of these: our tool has no price for them. Those prices are DefiLlama's for the time of block 26,740,000 (2026-12-30 02:00 UTC).
- Known keys: five of the five owners have signed on chain by the block. Three are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. No owner was ever removed. Nara's own code names this Safe "Investments", beside a reserve fund (check named-by). It doesn't say whose the money is, so that stays open.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
