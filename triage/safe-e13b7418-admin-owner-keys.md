---
id: safe-e13b7418-admin-owner-keys
format: 2
title: "Four forged keys can mint PLUME without limit and replace its code"
status: candidate
severity: MEDIUM
justification: "Four forged keys mint PLUME at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe13b74186741ba6c23c870f97ede36bcd6fd0e97#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 72
  whose: operator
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
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  fn: "getThreshold()(uint256)"
  is: 4
  says: "four owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  fn: "getOwners()(address[])"
  is: ["0xa0d5f1eb9aff2459f7c02a6f126c7ed1edcbf19f", "0x4e1d7121544a586b0a1c35d7e196b0dd9ba7f572", "0x7a52862eaec7bf5c6f088550c8c1bffccaad30b7", "0xa09e01b1c16e3d264cd4d8bd5b9ecd0d632d26a4", "0x80f286e8d74f9190cfe1a00b3d54cba0c49d202a", "0x3cd6f9c2586e322d63bb595e5c124fa5cf80eb00", "0x3a282d4bb96138dc2494ceeace5c1b0546b5165f"]
  says: "the seven owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0xa0d5f1eb9aff2459f7c02a6f126c7ed1edcbf19f"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0xa0d5f1eb9aff2459f7c02a6f126c7ed1edcbf19f"
  min: 7
  says: "this key has sent 7 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0x4e1d7121544a586b0a1c35d7e196b0dd9ba7f572"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x4e1d7121544a586b0a1c35d7e196b0dd9ba7f572"
  min: 266
  says: "this key has sent 266 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x7a52862eaec7bf5c6f088550c8c1bffccaad30b7"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x7a52862eaec7bf5c6f088550c8c1bffccaad30b7"
  min: 224
  says: "this key has sent 224 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0xa09e01b1c16e3d264cd4d8bd5b9ecd0d632d26a4"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5
  code: "0x80f286e8d74f9190cfe1a00b3d54cba0c49d202a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x80f286e8d74f9190cfe1a00b3d54cba0c49d202a"
  min: 73
  says: "this key has sent 73 transactions, so its public key is known"
  for: [what, notes]
- id: owner-6
  code: "0x3cd6f9c2586e322d63bb595e5c124fa5cf80eb00"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-6-sent
  nonce: "0x3cd6f9c2586e322d63bb595e5c124fa5cf80eb00"
  min: 2
  says: "this key has sent 2 transactions, so its public key is known"
  for: [what, notes]
- id: owner-7
  code: "0x3a282d4bb96138dc2494ceeace5c1b0546b5165f"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-7-sent
  nonce: "0x3a282d4bb96138dc2494ceeace5c1b0546b5165f"
  min: 32
  says: "this key has sent 32 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  fn: "nonce()(uint256)"
  is: 129
  says: "the Safe has run 129 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000a0d5f1eb9aff2459f7c02a6f126c7ed1edcbf19f000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000a0d5f1eb9aff2459f7c02a6f126c7ed1edcbf19f000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  fn: "symbol()(string)"
  is: "PLUME"
  says: "the token is PLUME"
  for: [what, notes]
- id: token-name
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  fn: "name()(string)"
  is: "Plume"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  fn: "totalSupply()(uint256)"
  is: 10000000000000000000000000000
  says: "10,000,000,000 PLUME exist"
  for: [what, notes]
- id: admin
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000000", "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"]
  is: true
  says: "this Safe is an admin of PLUME"
  for: [what, evidence-2, justification, notes]
- id: role-admin
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  fn: "getRoleAdmin(bytes32)(bytes32)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6"]
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: "and that admin names its minters"
  for: [what, evidence-2, notes]
- id: name
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  is: "0x"
  says: "called by this Safe, PLUME takes a stranger as a minter"
  for: [what, evidence-2, justification, notes]
- id: name-other
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  data: "0x6a7612020000000000000000000000004c1746a800d224393fe2470c70a35717ed4ea5f10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001041e158a01f4c14518eafd45894def3ae8546001d5248c1f0fa890bd133b28e2440f7577b4c99e39868f4d964319e63017410790b10a89da2cb694d0c0b08403661bab7ea1e1c9237c3ee27642b9cfd3b9f552c3c306b621a486a341cbe32b7b27910ae0f0b168f29b127f76d82d7604f154d1ca2e164539e8e68b4a0d98c5c4f7bf1c4485c8bdd19b4d3b19e2128d8bf7f2d21006e0b6e9e0dc779aacabc197ce16732f488f8ad537608ccada339b1790f49d4d3661c83f128da20d91d3a8770c3a931bb49bdbb952fb167995e23ea0d73571c70c82449f7c043c92a39ff80162491f0d4924fe548b4dc1e72dcea22b7292149e955e2e898d9c9c3ef21751b9e16d93f81b00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x3dcd3d8d235c2798021d4b970a213f5ca99bb58d6f6db310de2f6515454131c7": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with four test keys set as owners, their order makes a stranger a minter of PLUME"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  data: "0x6a7612020000000000000000000000004c1746a800d224393fe2470c70a35717ed4ea5f10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001041e158a01f4c14518eafd45894def3ae8546001d5248c1f0fa890bd133b28e2440f7577b4c99e39868f4d964319e63017410790b10a89da2cb694d0c0b08403661bab7ea1e1c9237c3ee27642b9cfd3b9f552c3c306b621a486a341cbe32b7b27910ae0f0b168f29b127f76d82d7604f154d1ca2e164539e8e68b4a0d98c5c4f7bf1c4485c8bdd19b4d3b19e2128d8bf7f2d21006e0b6e9e0dc779aacabc197ce16732f488f8ad537608ccada339b1790f49d4d3661c83f128da20d91d3a8770c3a931bb49bdbb952fb167995e23ea0d73571c70c82449f7c043c92a39ff80162491f0d4924fe548b4dc1e72dcea22b7292149e955e2e898d9c9c3ef21751b9e16d93f81b00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  data: "0x6a7612020000000000000000000000004c1746a800d224393fe2470c70a35717ed4ea5f10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001041e158a01f4c14518eafd45894def3ae8546001d5248c1f0fa890bd133b28e2440f7577b4c99e39868f4d964319e63017410790b10a89da2cb694d0c0b08403661bab7ea1e1c9237c3ee27642b9cfd3b9f552c3c306b621a486a341cbe32b7b27910ae0f0b168f29b127f76d82d7604f154d1ca2e164539e8e68b4a0d98c5c4f7bf1c4485c8bdd19b4d3b19e2128d8bf7f2d21006e0b6e9e0dc779aacabc197ce16732f488f8ad537608ccada339b1790f49d4d3661c83f128da20d91d3a8770c3a931bb49bdbb952fb167995e23ea0d73571c70c82449f7c043c92a39ff80162491f0d4924fe548b4dc1e72dcea22b7292149e955e2e898d9c9c3ef21751b9e16d93f81b00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: upgrader
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x189ab7a9244df0848122154315af71fe140f3db0fe014031783b0946b8c9d2e3", "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"]
  is: true
  says: "this Safe may also replace the code of PLUME"
  for: [notes]
- id: upgrade
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  data: "0x4f1ef2860000000000000000000000008ab07665c8ab3b2fadbe566f11f4c6d15e615ae900000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000000"
  from: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  is: "0x"
  says: "called by this Safe, PLUME accepts an order to set its code"
  for: [notes]
- id: upgrade-other
  call: "0x4c1746a800d224393fe2470c70a35717ed4ea5f1"
  data: "0x4f1ef2860000000000000000000000008ab07665c8ab3b2fadbe566f11f4c6d15e615ae900000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/PLUME.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/TenB.t.sol"
  says: "the test that made it"
  for: [notes]
- id: paid-in
  tx: "0x56210cddffbbb10195c30db0759a207714bbaa5c27962d4aa746a67a0e56632a"
  to: "0xe13b74186741ba6c23c870f97ede36bcd6fd0e97"
  ok: true
  says: "0xbaff42e4 pays 0.08 ETH into this Safe"
  for: [whose, notes]
- id: payer-funded
  tx: "0xd39138e6fd9473282d9a05813651c7ee779a3fa901be0841083c171f1ef0d8b0"
  to: "0xbaff42e4a6f4793593cfc5671c879394d7b0acb7"
  ok: true
  says: "the account that created PLUME had funded that payer"
  for: [whose, notes]
sources:
- who: "parithosh:01a257b2-46d3, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: []
---

## What happens

This Safe names who may mint PLUME, the token of Plume. It obeys four of its seven ECDSA keys. A quantum attacker who derives four mints without limit, at once, at every holder's expense. Few trade on Ethereum: market sales bring about $4,100.

## Evidence

- [This Safe](https://etherscan.io/address/0xe13b74186741ba6c23c870f97ede36bcd6fd0e97#readProxyContract) needs four of its seven owners, all plain ECDSA keys without code.
- [PLUME](https://etherscan.io/address/0x4c1746a800d224393fe2470c70a35717ed4ea5f1#readProxyContract) has this Safe as an admin, who names its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/PLUME.txt), four test keys name a minter, who mints 100.0 trillion PLUME and sells them in the pools. Three are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order that makes the attacker a minter, who then mints. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- Sourcify for 0xe13b74186741ba6c23c870f97ede36bcd6fd0e97: verified, name GnosisSafeProxy
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.05 ETH + 0 priced tokens = $72
- `value.usd` is what the Safe holds: $72.
- Market sales, not counted in `value.usd`: new PLUME sold in the exchange pools pay 874.59 USDC, 48.64 USDT, 2.03 WETH, 0.05 ETH in the run. Every Uniswap pool of PLUME against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take PLUME were not run.
- Ceiling: new PLUME have no limit beside the 10,000,000,000 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: six of the seven owners have sent transactions.
- The Safe may also replace the code of PLUME (upgrader, upgrade), so the same keys could take any holder's tokens. That part was simulated only up to the change of code.
- An index of role events shows no minter today.
- Who paid in: 0.08 ETH for gas from 0xbaff42e4, which the account that created PLUME had funded and which sends this Safe's orders (paid-in, payer-funded). `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
