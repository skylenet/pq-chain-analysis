---
id: safe-8c245711-admin-owner-keys
format: 2
title: "Four forged keys can mint the PayFi Strategy Token without limit"
status: candidate
severity: MEDIUM
justification: "Four forged keys mint PST at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x8c245711032b426945d04df60c28df04d30c15eb"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x8c245711032b426945d04df60c28df04d30c15eb#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 0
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
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  fn: "getThreshold()(uint256)"
  is: 4
  says: "four owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  fn: "getOwners()(address[])"
  is: ["0xc03736c4cf47e4ec28ba23ce22bffb7fadf37091", "0x294fce5829f424d203455e1d9539035513d0221b", "0x935a434417ad2c767d22682ff206e61be62b4c2e", "0x79d297b986d7d427dab5cd97ba74f6ab0f9404ce", "0x87df26499588bb7770c906d636867b6a1b45bedc"]
  says: "the five owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0xc03736c4cf47e4ec28ba23ce22bffb7fadf37091"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x294fce5829f424d203455e1d9539035513d0221b"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3
  code: "0x935a434417ad2c767d22682ff206e61be62b4c2e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4
  code: "0x79d297b986d7d427dab5cd97ba74f6ab0f9404ce"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0x79d297b986d7d427dab5cd97ba74f6ab0f9404ce"
  min: 6
  says: "this key has sent 6 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x87df26499588bb7770c906d636867b6a1b45bedc"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: nonce
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  fn: "nonce()(uint256)"
  is: 5
  says: "the Safe has run 5 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0x8c245711032b426945d04df60c28df04d30c15eb"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x8c245711032b426945d04df60c28df04d30c15eb"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000c03736c4cf47e4ec28ba23ce22bffb7fadf37091000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x8c245711032b426945d04df60c28df04d30c15eb"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000c03736c4cf47e4ec28ba23ce22bffb7fadf37091000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x22ae3d9a738471f405169af055d31c687087d4c7"
  fn: "symbol()(string)"
  is: "PST"
  says: "the token is PST"
  for: [what, notes]
- id: token-name
  call: "0x22ae3d9a738471f405169af055d31c687087d4c7"
  fn: "name()(string)"
  is: "PayFi Strategy Token"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x22ae3d9a738471f405169af055d31c687087d4c7"
  fn: "totalSupply()(uint256)"
  is: 265897993213915
  says: "265,897,993 PST exist"
  for: [what, notes]
- id: admin
  call: "0x22ae3d9a738471f405169af055d31c687087d4c7"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000000", "0x8c245711032b426945d04df60c28df04d30c15eb"]
  is: true
  says: "this Safe is an admin of PST"
  for: [what, evidence-2, justification, notes]
- id: role-admin
  call: "0x22ae3d9a738471f405169af055d31c687087d4c7"
  fn: "getRoleAdmin(bytes32)(bytes32)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6"]
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: "and that admin names its minters"
  for: [what, evidence-2, notes]
- id: name
  call: "0x22ae3d9a738471f405169af055d31c687087d4c7"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0x8c245711032b426945d04df60c28df04d30c15eb"
  is: "0x"
  says: "called by this Safe, PST takes a stranger as a minter"
  for: [what, evidence-2, justification, notes]
- id: name-other
  call: "0x22ae3d9a738471f405169af055d31c687087d4c7"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  data: "0x6a76120200000000000000000000000022ae3d9a738471f405169af055d31c687087d4c70000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104c89e79461d2fe500579c6ee71d2005b1339b3a8fa637c53b8ab70ca98a2998347f0e194dc3db10e537fd48ad1097e9a6218d120f06122f16d009ae241d94c0b21bf7d47f17ea08ce8b969c78e24d9fea9a15f1776acecac54165dc0eb399740a570d2b110807a1dc00a3b37b773ebef00f81e7b821dd1f583e9e1d0e27decea0e41bd714d2c7fd1be6165b15ae2f2b85d527ad56a0e123710f1e6d63c00c15fef7f057593c86917f0b2c1eb07916d27bda1e5c19a61629c7537cfb2a85169809400a1b0e0a2164bb632b79ed36a0f17d139ba1d0fb5514b2e2c44a2bf6e9695257cbbe6bdd192d527c2a050103070695ff5c21e7eb55161299bcff00c49a59ee79a2a71c00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x8c245711032b426945d04df60c28df04d30c15eb":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x3dcd3d8d235c2798021d4b970a213f5ca99bb58d6f6db310de2f6515454131c7": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with four test keys set as owners, their order makes a stranger a minter of PST"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  data: "0x6a76120200000000000000000000000022ae3d9a738471f405169af055d31c687087d4c70000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104c89e79461d2fe500579c6ee71d2005b1339b3a8fa637c53b8ab70ca98a2998347f0e194dc3db10e537fd48ad1097e9a6218d120f06122f16d009ae241d94c0b21bf7d47f17ea08ce8b969c78e24d9fea9a15f1776acecac54165dc0eb399740a570d2b110807a1dc00a3b37b773ebef00f81e7b821dd1f583e9e1d0e27decea0e41bd714d2c7fd1be6165b15ae2f2b85d527ad56a0e123710f1e6d63c00c15fef7f057593c86917f0b2c1eb07916d27bda1e5c19a61629c7537cfb2a85169809400a1b0e0a2164bb632b79ed36a0f17d139ba1d0fb5514b2e2c44a2bf6e9695257cbbe6bdd192d527c2a050103070695ff5c21e7eb55161299bcff00c49a59ee79a2a71c00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x8c245711032b426945d04df60c28df04d30c15eb"
  data: "0x6a76120200000000000000000000000022ae3d9a738471f405169af055d31c687087d4c70000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104c89e79461d2fe500579c6ee71d2005b1339b3a8fa637c53b8ab70ca98a2998347f0e194dc3db10e537fd48ad1097e9a6218d120f06122f16d009ae241d94c0b21bf7d47f17ea08ce8b969c78e24d9fea9a15f1776acecac54165dc0eb399740a570d2b110807a1dc00a3b37b773ebef00f81e7b821dd1f583e9e1d0e27decea0e41bd714d2c7fd1be6165b15ae2f2b85d527ad56a0e123710f1e6d63c00c15fef7f057593c86917f0b2c1eb07916d27bda1e5c19a61629c7537cfb2a85169809400a1b0e0a2164bb632b79ed36a0f17d139ba1d0fb5514b2e2c44a2bf6e9695257cbbe6bdd192d527c2a050103070695ff5c21e7eb55161299bcff00c49a59ee79a2a71c00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x8c245711032b426945d04df60c28df04d30c15eb":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: owners-signed
  tx: "0xcda68c9527c3c65e023ba81aa9fbd9942d3b592fde0f46b8ebb0109214d8df3e"
  to: "0x8c245711032b426945d04df60c28df04d30c15eb"
  ok: true
  says: "an order of this Safe that more of its owners signed, which shows their public keys"
  for: [what, notes]
- id: max
  call: "0x22ae3d9a738471f405169af055d31c687087d4c7"
  fn: "maxSupply()(uint256)"
  is: 0
  says: "zero means that PST has no cap"
  for: [what, notes]
- id: pool
  call: "0x22ae3d9a738471f405169af055d31c687087d4c7"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0xfd34e1866092f2d422ae77acd242a88bacb123a8"]
  is: true
  says: "Chainlink's bridge pool for PST is a minter too"
  for: [notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/PST.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/TenA.t.sol"
  says: "the test that made it"
  for: [notes]
- id: owner-2-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x89805d6514cf42d0a9452899493241265a5f50174dd002ab3a3134b5f5fc1306000000000000000000000000000000000000000000000000000000000000001b41591ca567cdcca6b3a7bc72f9a26e9c2734eadc5517d91013bc5f7018f9949113ab487dd04a051b5e96149db79c3fb6a88d66fe40faa29db9c1c94d665c8f1c"
  is: "0x000000000000000000000000294fce5829f424d203455e1d9539035513d0221b"
  says: "this owner signed the order of transaction 0xcda68c95, so its public key is known"
  for: [what, notes]
- id: owner-3-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x89805d6514cf42d0a9452899493241265a5f50174dd002ab3a3134b5f5fc1306000000000000000000000000000000000000000000000000000000000000001c75ef5a16cdf0b2470aad6d5dc543e38d039874039a374e6dba1e324fc33bfc472e673e5f8adcea228c39e146a605c062cdb62d6fe07d7f92398d5a7cc6d4acb4"
  is: "0x000000000000000000000000935a434417ad2c767d22682ff206e61be62b4c2e"
  says: "this owner signed the order of transaction 0xcda68c95, so its public key is known"
  for: [what, notes]
- id: owner-1-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x89805d6514cf42d0a9452899493241265a5f50174dd002ab3a3134b5f5fc1306000000000000000000000000000000000000000000000000000000000000001c59b4662865e1e8e080ec6a45939347de9fef8cf09cb3adb966f0153d140afc5005163ce257406689e51e33512f2f54eb23cf01481d9deb520726a202520b91b8"
  is: "0x000000000000000000000000c03736c4cf47e4ec28ba23ce22bffb7fadf37091"
  says: "this owner signed the order of transaction 0xcda68c95, so its public key is known"
  for: [what, notes]
sources:
- who: "parithosh:01a257b2-46d3, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: [contract-fd34e186-ccip-commit-signers, contract-be776c85-retired-ccip-pool]
---

## What happens

This Safe names who may mint PST, the PayFi Strategy Token. It obeys four of its five ECDSA keys. A quantum attacker who derives four mints without limit, at once, at every holder's expense; market sales bring about $33.

## Evidence

- [This Safe](https://etherscan.io/address/0x8c245711032b426945d04df60c28df04d30c15eb#readProxyContract) needs four of its five owners, all plain ECDSA keys without code.
- [PST](https://etherscan.io/address/0x22ae3d9a738471f405169af055d31c687087d4c7#readContract) has this Safe as an admin, who names its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/PST.txt), four test keys name a minter, who mints 2.7 trillion PST and sells them in the pools. Three are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order that makes the attacker a minter, who then mints. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- Sourcify for 0x8c245711032b426945d04df60c28df04d30c15eb: verified, name SafeProxy
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the Safe holds: nothing the tool prices.
- Market sales, not counted in `value.usd`: new PST sold in the exchange pools pay 32.58 PYUSD in the run. Every Uniswap pool of PST against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take PST were not run.
- Ceiling: new PST have no limit beside the 265,897,993 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: one owner has sent a transaction, and three more signed the order of this Safe in transaction 0xcda68c95, which shows their public keys. One has shown none.
- Other ways to mint: Chainlink's bridge pool, on contract-fd34e186-ccip-commit-signers, needs seven forged keys. This Safe needs the fewest.
- What PST's issuer pays for PST was not read.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
