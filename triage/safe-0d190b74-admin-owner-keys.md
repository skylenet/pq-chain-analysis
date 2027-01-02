---
id: safe-0d190b74-admin-owner-keys
format: 2
title: "Three forged keys can mint the dollar token USD1 without limit"
status: candidate
severity: MEDIUM
justification: "Three forged keys mint USD1 at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x0d190b74308669e8f4fe7dbce3466169b285289d#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 3642550
  whose: users
  basis: escrow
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
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  fn: "getOwners()(address[])"
  is: ["0xca09699ca19324c42884a5c88805e715f48a24b1", "0x12f9facfa1a3f1658c060795083af4b07a9a2ff7", "0xb9019fd4503c90f524eec0807a80e4c8f3eb38cd", "0x99c9f601100ddc6debf6d24fc1a8cd673cd53a3c", "0x74c6551defb2e44fe888ed23818986d4fce23dea", "0x03e798b42d81d8328041de1e3294545b701550f0"]
  says: "the six owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0xca09699ca19324c42884a5c88805e715f48a24b1"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0xca09699ca19324c42884a5c88805e715f48a24b1"
  min: 1
  says: "this key has sent 1 transaction, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0x12f9facfa1a3f1658c060795083af4b07a9a2ff7"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3
  code: "0xb9019fd4503c90f524eec0807a80e4c8f3eb38cd"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4
  code: "0x99c9f601100ddc6debf6d24fc1a8cd673cd53a3c"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0x99c9f601100ddc6debf6d24fc1a8cd673cd53a3c"
  min: 8
  says: "this key has sent 8 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x74c6551defb2e44fe888ed23818986d4fce23dea"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x74c6551defb2e44fe888ed23818986d4fce23dea"
  min: 25
  says: "this key has sent 25 transactions, so its public key is known"
  for: [what, notes]
- id: owner-6
  code: "0x03e798b42d81d8328041de1e3294545b701550f0"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-6-sent
  nonce: "0x03e798b42d81d8328041de1e3294545b701550f0"
  min: 69
  says: "this key has sent 69 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  fn: "nonce()(uint256)"
  is: 68
  says: "the Safe has run 68 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000ca09699ca19324c42884a5c88805e715f48a24b1000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000ca09699ca19324c42884a5c88805e715f48a24b1000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d"
  fn: "symbol()(string)"
  is: "USD1"
  says: "the token is USD1"
  for: [what, notes]
- id: token-name
  call: "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d"
  fn: "name()(string)"
  is: "World Liberty Financial USD"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d"
  fn: "totalSupply()(uint256)"
  is: 565814857064501461053893869
  says: "565,814,857 USD1 exist"
  for: [what, notes]
- id: mint-owner
  call: "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d"
  fn: "owner()(address)"
  is: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  says: "the governor contract owns USD1 and mints it"
  for: [what, evidence-2, notes]
- id: admins
  call: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  fn: "getAdmins()(address[])"
  is: ["0x0d190b74308669e8f4fe7dbce3466169b285289d"]
  says: "this Safe is its only admin"
  for: [what, evidence-2, justification, notes]
- id: minters
  call: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  fn: "getMinters()(address[])"
  is: ["0x0d190b74308669e8f4fe7dbce3466169b285289d", "0x0f33afb00334ea05f6f0e64fc919920ecd4bd16c", "0x87e0017503560a655309c470666645472c66246e"]
  says: "USD1's governor contract names three minters"
  for: [what, notes]
- id: key-minter
  code: "0x87e0017503560a655309c470666645472c66246e"
  is: empty
  says: "one of them is a plain key"
  for: [what, notes]
- id: key-minter-sent
  nonce: "0x87e0017503560a655309c470666645472c66246e"
  min: 388
  says: "it has sent 388 transactions, so its public key is known"
  for: [what, notes]
- id: key-mints
  call: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  data: "0x40c10f19000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000d3c21bcecceda1000000"
  from: "0x87e0017503560a655309c470666645472c66246e"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "that key alone mints a million USD1 to a stranger"
  for: [what, notes]
- id: mint
  call: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  data: "0x40c10f19000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000d3c21bcecceda1000000"
  from: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "called by this Safe, the governor mints a million USD1 to a stranger"
  for: [what, evidence-2, justification, notes]
- id: mint-other
  call: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  data: "0x40c10f19000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000d3c21bcecceda1000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  data: "0x6a761202000000000000000000000000ee9b1a09aedaced9dcda74964ea447feb93861c20000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f19000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000d3c21bcecceda10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39c0b961c4b2fdbe9de62a405926c0d43d8ac17db31a98eb711a9cd8c5a59f0b75230e40fbec124235da0d0867976e114818b2f599987e9b49f1c1a37a57012fc1b3d84e96e06dd622b312fb5447c14e9d68f1332e524117eb3f14a7a0de011e72b57f8637e009e5d58ef17ba8d0f47fa6272e92c56ee95b5d658db9f633261ebe01c0f21a3232684f46d19b5831f57437ee82be03453f942340c406a6a3b848ceaa35408c0b5b01290f13323d66765e79e54b40c1e4080066fe77fb4668dd787ae9b1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x0d190b74308669e8f4fe7dbce3466169b285289d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order mints a million USD1 to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  data: "0x6a761202000000000000000000000000ee9b1a09aedaced9dcda74964ea447feb93861c20000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f19000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000d3c21bcecceda10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39c0b961c4b2fdbe9de62a405926c0d43d8ac17db31a98eb711a9cd8c5a59f0b75230e40fbec124235da0d0867976e114818b2f599987e9b49f1c1a37a57012fc1b3d84e96e06dd622b312fb5447c14e9d68f1332e524117eb3f14a7a0de011e72b57f8637e009e5d58ef17ba8d0f47fa6272e92c56ee95b5d658db9f633261ebe01c0f21a3232684f46d19b5831f57437ee82be03453f942340c406a6a3b848ceaa35408c0b5b01290f13323d66765e79e54b40c1e4080066fe77fb4668dd787ae9b1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x0d190b74308669e8f4fe7dbce3466169b285289d"
  data: "0x6a761202000000000000000000000000ee9b1a09aedaced9dcda74964ea447feb93861c20000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f19000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000d3c21bcecceda10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39c0b961c4b2fdbe9de62a405926c0d43d8ac17db31a98eb711a9cd8c5a59f0b75230e40fbec124235da0d0867976e114818b2f599987e9b49f1c1a37a57012fc1b3d84e96e06dd622b312fb5447c14e9d68f1332e524117eb3f14a7a0de011e72b57f8637e009e5d58ef17ba8d0f47fa6272e92c56ee95b5d658db9f633261ebe01c0f21a3232684f46d19b5831f57437ee82be03453f942340c406a6a3b848ceaa35408c0b5b01290f13323d66765e79e54b40c1e4080066fe77fb4668dd787ae9b1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x0d190b74308669e8f4fe7dbce3466169b285289d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/USD1_mint.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, whose, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/Seven.t.sol"
  says: "the test that made it"
  for: [notes]
sources:
- who: "parithosh:01a257b2-46d3, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: [safe-6a8dc6db-admin-owner-keys, walletsimple-0f33afb0-usd1-minter-keys]
---

## What happens

This Safe runs the contract that mints USD1, World Liberty's dollar token. It obeys three of its six ECDSA keys. A quantum attacker who derives three mints without limit, at once; selling them brings $3.6 million. An easier way exists: one other plain key may mint USD1 too.

## Evidence

- [This Safe](https://etherscan.io/address/0x0d190b74308669e8f4fe7dbce3466169b285289d#readProxyContract) needs three of its six owners, all plain ECDSA keys without code.
- [USD1's governor contract](https://etherscan.io/address/0xee9b1a09aedaced9dcda74964ea447feb93861c2#readContract) names this Safe as its only admin and as one of three minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/USD1_mint.txt), three test keys mint 10 trillion USD1 and sell them in the pools. Two are refused. One plain key, a minter too, mints as well.

## Reviewer notes

### Mechanism

USD1 belongs to a governor contract, which mints for any account with the minter role. The Safe has that role and is the only admin, so it also names other minters, drains frozen accounts and can take USD1 for itself. The forged owners sign one order to mint.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- Sourcify and Etherscan (a Similar Match only) for 0x0d190b74308669e8f4fe7dbce3466169b285289d: not verified; Etherscan shows only a Similar Match of 0xbe6e7581935360ae1a562d4702c318e0978c932f, a lead
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the run gets for new tokens in the exchange pools, at the price feeds: 26,091,169 WLFI, 2,773,490 USDT, 691,105 USDC, 12.40 WETH, 0.02 ETH. Every Uniswap pool of USD1 against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take USD1 were not run.
- Ceiling: new USD1 have no limit beside the 565,814,857 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- Fewest keys to mint USD1: one. The plain key 0x87e00175 is a minter and minted alone (key-minter, key-mints). The third minter needs two keys: walletsimple-0f33afb0-usd1-minter-keys. The admin can take either role away in one call.
- The keys can be forged: four of the six owners have sent transactions.
- USD1's code is changed by another Safe, safe-6a8dc6db-admin-owner-keys, with which this one shares no owner. Both cards count the money of the same pools, so don't add them.
- What the pools pay is the money of those who put it in, so `whose` is users.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
