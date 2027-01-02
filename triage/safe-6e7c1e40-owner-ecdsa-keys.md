---
id: safe-6e7c1e40-owner-ecdsa-keys
format: 2
title: "Three forged owner keys can empty this 3-of-6 Safe"
status: candidate
severity: MEDIUM
justification: "Three forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x6e7c1e40420de8d2d03b643c42419e7568895cbc#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1331047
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
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  fn: "getOwners()(address[])"
  is: ["0xda5ae43e179987a66b9831f92223567e1f38be7d", "0xac1c699a35e541307b92c7c0b97f8d337c3d2c11", "0x8a3d66a2bd7f3e2d09c9608fbd16ce3ff99388a8", "0x81015dba94ccedd076e43e60be3ac6a1568093ef", "0x9fb32a80045d58d6bbe66c03c79650c21b72af48", "0xd5dea6048465d4d4786d149eae1967273783c163"]
  says: "the six owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0xda5ae43e179987a66b9831f92223567e1f38be7d"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0xac1c699a35e541307b92c7c0b97f8d337c3d2c11"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x8a3d66a2bd7f3e2d09c9608fbd16ce3ff99388a8"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0x81015dba94ccedd076e43e60be3ac6a1568093ef"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0x9fb32a80045d58d6bbe66c03c79650c21b72af48"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-6
  code: "0xd5dea6048465d4d4786d149eae1967273783c163"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-sent
  nonce: "0xda5ae43e179987a66b9831f92223567e1f38be7d"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-2-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xffa985ec8f6c32e2ed3e251ef9ec47bf697451dae3cf88e6987efd11c3d7bfac000000000000000000000000000000000000000000000000000000000000001b77f242861445629292d551119d6af677bf9dfb51643ae5a11834088a8a72c16705ba26f325697611338360193eb10f318dcb113d38f73bea647ce3fdd8379881"
  is: "0x000000000000000000000000ac1c699a35e541307b92c7c0b97f8d337c3d2c11"
  says: "this owner's signature in a transaction the Safe ran, 0x3946c360, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0x8a3d66a2bd7f3e2d09c9608fbd16ce3ff99388a8"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-sent
  nonce: "0x81015dba94ccedd076e43e60be3ac6a1568093ef"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0x9fb32a80045d58d6bbe66c03c79650c21b72af48"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-6-sent
  nonce: "0xd5dea6048465d4d4786d149eae1967273783c163"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  fn: "nonce()(uint256)"
  is: 58
  says: "the Safe has run 58 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0x1abaea1f7c830bd89acc67ec4af516284b1bc33c"
  fn: "balanceOf(address)(uint256)"
  args: ["0x6e7c1e40420de8d2d03b643c42419e7568895cbc"]
  is: 478787189209
  says: "the Safe holds 478,787 EURC"
  for: [what, evidence-3]
- id: taken
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  data: "0x6a7612020000000000000000000000001abaea1f7c830bd89acc67ec4af516284b1bc33c0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000000000006f79f0b9d90000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3aaf48aee68ff9defb639409115505f25f5e56fc5f0ba846f8a37a801fc5b0718430a362ae7067e488add4a7790ced1deecdca773e1d72663ba41b143e31e49731b0368ba68b4d651d483f6a3c218909322cac8fa4d0c9f0c054bf570393dcbc92e3f545a4f5219ba7ae7bb4ef46de2201e3900f02a4316414ff312f25aaf83397f1b65dd964d0b226f628935d68d852234a796847f7c3b448b7ed91228f6b8977bbf1f2f9bf16bd298e84c05acd8ed8c95f8610bda1b54b17700ef5d89707091e9dc1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x6e7c1e40420de8d2d03b643c42419e7568895cbc":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their signatures send all of the EURC to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  data: "0x6a7612020000000000000000000000001abaea1f7c830bd89acc67ec4af516284b1bc33c0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000000000006f79f0b9d90000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3aaf48aee68ff9defb639409115505f25f5e56fc5f0ba846f8a37a801fc5b0718430a362ae7067e488add4a7790ced1deecdca773e1d72663ba41b143e31e49731b0368ba68b4d651d483f6a3c218909322cac8fa4d0c9f0c054bf570393dcbc92e3f545a4f5219ba7ae7bb4ef46de2201e3900f02a4316414ff312f25aaf83397f1b65dd964d0b226f628935d68d852234a796847f7c3b448b7ed91228f6b8977bbf1f2f9bf16bd298e84c05acd8ed8c95f8610bda1b54b17700ef5d89707091e9dc1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  data: "0x6a7612020000000000000000000000001abaea1f7c830bd89acc67ec4af516284b1bc33c0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000000000006f79f0b9d90000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3aaf48aee68ff9defb639409115505f25f5e56fc5f0ba846f8a37a801fc5b0718430a362ae7067e488add4a7790ced1deecdca773e1d72663ba41b143e31e49731b0368ba68b4d651d483f6a3c218909322cac8fa4d0c9f0c054bf570393dcbc92e3f545a4f5219ba7ae7bb4ef46de2201e3900f02a4316414ff312f25aaf83397f1b65dd964d0b226f628935d68d852234a796847f7c3b448b7ed91228f6b8977bbf1f2f9bf16bd298e84c05acd8ed8c95f8610bda1b54b17700ef5d89707091e9dc1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x6e7c1e40420de8d2d03b643c42419e7568895cbc":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000da5ae43e179987a66b9831f92223567e1f38be7d000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x6e7c1e40420de8d2d03b643c42419e7568895cbc"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000da5ae43e179987a66b9831f92223567e1f38be7d000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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

This Safe runs any transaction that three of its six owners sign. All six owners are ECDSA keys. A quantum attacker who derives three of them can take all it holds, above all 478,787 EURC.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0x41675c099f32341bf84bfc5382af534df5c7461a#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0x6e7c1e40420de8d2d03b643c42419e7568895cbc#readProxyContract) needs three of its six owners, none with code.
- In a simulation, three test keys in the owners' places make the Safe send all its [EURC](https://etherscan.io/address/0x1abaea1f7c830bd89acc67ec4af516284b1bc33c?a=0x6e7c1e40420de8d2d03b643c42419e7568895cbc) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 3 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify and Etherscan (a Similar Match only) for 0x6e7c1e40420de8d2d03b643c42419e7568895cbc: not verified; Etherscan shows only a Similar Match of 0xbe6e7581935360ae1a562d4702c318e0978c932f, a lead
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 136.68 ETH + 4 priced tokens = $1,331,047
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: EURC $509k, USDT $309k, wstETH $302k, ETH $210k. `value.usd` doesn't count osETH $10k. That price is DefiLlama's for the time of block 26,740,000 (2026-12-30 02:00 UTC).
- Known keys: six of the six owners have signed on chain by the block, one of them only in a transaction of this Safe. Three are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. 0x5762face, a wallet contract tied to the owners, paid in $415k; where that came from isn't read, so it doesn't count as theirs. One former owner counts as owner. Of what it holds today, none is shown to be the owners'. The rest came from other accounts, the most from 0x76720ac2 ($1.9M), 0x5762face ($415k). Nothing shows whose that is.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
