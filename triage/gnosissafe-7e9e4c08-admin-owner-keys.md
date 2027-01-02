---
id: gnosissafe-7e9e4c08-admin-owner-keys
format: 2
title: "Five forged keys can mint BEAM without limit"
status: candidate
severity: MEDIUM
justification: "Five forged keys mint BEAM at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 53
  whose: operator
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes,bytes)."
evidence_level: executed
checks:
- id: exec
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 145
  has: checkSignatures(txHash, txHashData, signatures);
  says: execTransaction checks the owners' signatures before it executes
  for: [what, justification]
- id: execute
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 176
  has: success = execute(to, value, data, operation
  says: then it executes the signed call or delegatecall
  for: [what, justification]
- id: legacy1271
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 285
  has: require(ISignatureValidator(currentOwner).isValidSignature(data, contractSignature) == EIP1271_MAGIC_VALUE,
    "GS024");
  says: a contract signature (v == 0) is checked by the owner's isValidSignature(bytes,bytes)
  for: [action, justification, notes]
- id: magic
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/interfaces/ISignatureValidator.sol
  line: 6
  has: bytes4 internal constant EIP1271_MAGIC_VALUE = 0x20c13b0b;
  says: the magic value is the legacy one of isValidSignature(bytes,bytes)
  for: [action, notes]
- id: approved
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 291
  has: require(msg.sender == currentOwner || approvedHashes[currentOwner][dataHash] != 0, "GS025");
  says: v == 1 accepts an owner that sends the transaction or approved the hash on-chain
  for: [notes]
- id: ethsign
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 295
  has: currentOwner = ecrecover(keccak256(abi.encodePacked(
  says: v > 30 recovers an eth_sign signature with ecrecover
  for: [evidence-1, notes]
- id: ecdsa
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 299
  has: currentOwner = ecrecover(dataHash, v, r, s);
  says: otherwise the owner is recovered with ecrecover from the transaction hash
  for: [what, evidence-1, justification]
- id: member
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 301
  has: require(currentOwner > lastOwner && owners[currentOwner] != address(0) && currentOwner != SENTINEL_OWNERS,
    "GS026");
  says: the recovered or named address only has to be an owner
  for: [what, evidence-1, justification]
- id: sel-legacy
  selector: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  fn: isValidSignature(bytes,bytes)
  says: the singleton's code holds the legacy selector 0x20c13b0b
  for: [action, notes]
- id: sel-final
  selector: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  fn: isValidSignature(bytes32,bytes)
  absent: true
  says: the final ERC-1271 selector 0x1626ba7e is not in the singleton's code
  for: [action, notes]
- id: swap
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/base/OwnerManager.sol
  lines:
  - 94
  - 98
  has: function swapOwner( address prevOwner, address oldOwner, address newOwner ) public authorized {
  says: swapOwner replaces an owner and is authorized only
  for: [action, justification]
- id: selfauth
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/common/SelfAuthorized.sol
  line: 8
  has: require(msg.sender == address(this), "GS031");
  says: authorized means a call from the Safe itself
  for: [action, justification]
- id: threshold
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  fn: "getThreshold()(uint256)"
  is: 5
  says: "five owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  fn: "getOwners()(address[])"
  is: ["0xf5aef65b7e493a5a8725842528d81561ed2cbc6e", "0x1c1b26b373878e6f32ce9a02c1bc8c7eab0876fa", "0x7e982d89f10b60ccd0614ffa0f0e4f93a5b2b102", "0xf36e3d66a3c98b7b7eb881096454b6075205997d", "0x15af80290f04ba73edfd912b31452354eb5a4e2a", "0x998c367e519f85e77bf2161c1c38bb9e0f54a79a", "0x22139ab805e65052194e39b7b35bfe7c986bdb3a", "0x08b308c486d7b9a9f9dcac1a0dc80d9d523a6967", "0x0ee16877560e2c08a3c0917c7e440ac9e13d0973"]
  says: "the nine owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0xf5aef65b7e493a5a8725842528d81561ed2cbc6e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x1c1b26b373878e6f32ce9a02c1bc8c7eab0876fa"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x1c1b26b373878e6f32ce9a02c1bc8c7eab0876fa"
  min: 254
  says: "this key has sent 254 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x7e982d89f10b60ccd0614ffa0f0e4f93a5b2b102"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x7e982d89f10b60ccd0614ffa0f0e4f93a5b2b102"
  min: 40
  says: "this key has sent 40 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0xf36e3d66a3c98b7b7eb881096454b6075205997d"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0xf36e3d66a3c98b7b7eb881096454b6075205997d"
  min: 395
  says: "this key has sent 395 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x15af80290f04ba73edfd912b31452354eb5a4e2a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x15af80290f04ba73edfd912b31452354eb5a4e2a"
  min: 100
  says: "this key has sent 100 transactions, so its public key is known"
  for: [what, notes]
- id: owner-6
  code: "0x998c367e519f85e77bf2161c1c38bb9e0f54a79a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-6-sent
  nonce: "0x998c367e519f85e77bf2161c1c38bb9e0f54a79a"
  min: 2
  says: "this key has sent 2 transactions, so its public key is known"
  for: [what, notes]
- id: owner-7
  code: "0x22139ab805e65052194e39b7b35bfe7c986bdb3a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-7-sent
  nonce: "0x22139ab805e65052194e39b7b35bfe7c986bdb3a"
  min: 39
  says: "this key has sent 39 transactions, so its public key is known"
  for: [what, notes]
- id: owner-8
  code: "0x08b308c486d7b9a9f9dcac1a0dc80d9d523a6967"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-8-sent
  nonce: "0x08b308c486d7b9a9f9dcac1a0dc80d9d523a6967"
  min: 132
  says: "this key has sent 132 transactions, so its public key is known"
  for: [what, notes]
- id: owner-9
  code: "0x0ee16877560e2c08a3c0917c7e440ac9e13d0973"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-9-sent
  nonce: "0x0ee16877560e2c08a3c0917c7e440ac9e13d0973"
  min: 755
  says: "this key has sent 755 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  fn: "nonce()(uint256)"
  is: 546
  says: "the Safe has run 546 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000f5aef65b7e493a5a8725842528d81561ed2cbc6e000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000f5aef65b7e493a5a8725842528d81561ed2cbc6e000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x62d0a8458ed7719fdaf978fe5929c6d342b0bfce"
  fn: "symbol()(string)"
  is: "BEAM"
  says: "the token is BEAM"
  for: [what, notes]
- id: token-name
  call: "0x62d0a8458ed7719fdaf978fe5929c6d342b0bfce"
  fn: "name()(string)"
  is: "Beam"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x62d0a8458ed7719fdaf978fe5929c6d342b0bfce"
  fn: "totalSupply()(uint256)"
  is: 56985935307030864553763278766
  says: "56,985,935,307 BEAM exist"
  for: [what, notes]
- id: admin
  call: "0x62d0a8458ed7719fdaf978fe5929c6d342b0bfce"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000000", "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"]
  is: true
  says: "this Safe is an admin of BEAM"
  for: [what, evidence-2, justification, notes]
- id: role-admin
  call: "0x62d0a8458ed7719fdaf978fe5929c6d342b0bfce"
  fn: "getRoleAdmin(bytes32)(bytes32)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6"]
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: "and that admin names its minters"
  for: [what, evidence-2, notes]
- id: name
  call: "0x62d0a8458ed7719fdaf978fe5929c6d342b0bfce"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  is: "0x"
  says: "called by this Safe, BEAM takes a stranger as a minter"
  for: [what, evidence-2, justification, notes]
- id: name-other
  call: "0x62d0a8458ed7719fdaf978fe5929c6d342b0bfce"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  data: "0x6a76120200000000000000000000000062d0a8458ed7719fdaf978fe5929c6d342b0bfce0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014512500295a23dffb35e663de96005a2498cac4f2c0da9dc1d35ce057821bbd07f4fe4dea60f67e56785d6e8dcdf40cdd968eed5c9ed19a314dd87d33e043e6aab1be0f0fe500d3205750e8bb45cfd217850c30aee8dfb109977c3449d0070d9ee661e8d0b38b67ad570487ffedd62e52386b5a4d32ae9289e203e14773e523550b91c0dcfc07fc7c2ede0dfefc0673380e7851747ed9962b1fd4d3d34e29b58765dd73bbb9b0df72e8de17f20310a24ff95b68511abfe28a069bb5c8ff4158a2b00761b7c1c6cb0426ec8cee37acdd7c6f44f14ed1cecc5b98b8a9f60b2a5b8365bcf8e203ae04783ea6106ebfdaee66c2b35cd399aabb61ee7defd78b8c0ab8232819d1cc58dfec5a12e56151284e5fc7405bc07f5ddbbc1fe3d0577662f0dc8935805441a29f8d944e744a1d5b581510358e147d4430e340b51050006ccc157343e52c11c000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x3dcd3d8d235c2798021d4b970a213f5ca99bb58d6f6db310de2f6515454131c7": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x05eca8292988efdef65ce1a692d7ccd6f76ebfacbf14ad9d62abe1d8c49a4bae": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with five test keys set as owners, their order makes a stranger a minter of BEAM"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  data: "0x6a76120200000000000000000000000062d0a8458ed7719fdaf978fe5929c6d342b0bfce0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014512500295a23dffb35e663de96005a2498cac4f2c0da9dc1d35ce057821bbd07f4fe4dea60f67e56785d6e8dcdf40cdd968eed5c9ed19a314dd87d33e043e6aab1be0f0fe500d3205750e8bb45cfd217850c30aee8dfb109977c3449d0070d9ee661e8d0b38b67ad570487ffedd62e52386b5a4d32ae9289e203e14773e523550b91c0dcfc07fc7c2ede0dfefc0673380e7851747ed9962b1fd4d3d34e29b58765dd73bbb9b0df72e8de17f20310a24ff95b68511abfe28a069bb5c8ff4158a2b00761b7c1c6cb0426ec8cee37acdd7c6f44f14ed1cecc5b98b8a9f60b2a5b8365bcf8e203ae04783ea6106ebfdaee66c2b35cd399aabb61ee7defd78b8c0ab8232819d1cc58dfec5a12e56151284e5fc7405bc07f5ddbbc1fe3d0577662f0dc8935805441a29f8d944e744a1d5b581510358e147d4430e340b51050006ccc157343e52c11c000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032"
  data: "0x6a76120200000000000000000000000062d0a8458ed7719fdaf978fe5929c6d342b0bfce0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014512500295a23dffb35e663de96005a2498cac4f2c0da9dc1d35ce057821bbd07f4fe4dea60f67e56785d6e8dcdf40cdd968eed5c9ed19a314dd87d33e043e6aab1be0f0fe500d3205750e8bb45cfd217850c30aee8dfb109977c3449d0070d9ee661e8d0b38b67ad570487ffedd62e52386b5a4d32ae9289e203e14773e523550b91c0dcfc07fc7c2ede0dfefc0673380e7851747ed9962b1fd4d3d34e29b58765dd73bbb9b0df72e8de17f20310a24ff95b68511abfe28a069bb5c8ff4158a2b00761b7c1c6cb0426ec8cee37acdd7c6f44f14ed1cecc5b98b8a9f60b2a5b8365bcf8e203ae04783ea6106ebfdaee66c2b35cd399aabb61ee7defd78b8c0ab8232819d1cc58dfec5a12e56151284e5fc7405bc07f5ddbbc1fe3d0577662f0dc8935805441a29f8d944e744a1d5b581510358e147d4430e340b51050006ccc157343e52c11c000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x3dcd3d8d235c2798021d4b970a213f5ca99bb58d6f6db310de2f6515454131c7": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/BEAM.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/TenA.t.sol"
  says: "the test that made it"
  for: [notes]
- id: fee-paid
  tx: "0x7f841960632767ac7a2f508044af91b61f00df52fa91ac93ce1d6aa60d8a745e"
  to: "0x00000000000000adc04c56bf30ac9d3c0aaf14dc"
  ok: true
  says: "a sale on an NFT marketplace pays this Safe a fee in ETH"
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

This Safe names who may mint BEAM, the token of Beam. It obeys five of its nine ECDSA keys. A quantum attacker who derives five mints without limit, at once, at every holder's expense; market sales bring $1.3 million.

## Evidence

- [This Safe](https://etherscan.io/address/0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032#readProxyContract) needs five of its nine owners, all plain ECDSA keys without code.
- [BEAM](https://etherscan.io/address/0x62d0a8458ed7719fdaf978fe5929c6d342b0bfce#readContract) has this Safe as an admin, who names its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/BEAM.txt), five test keys name a minter, who mints 569.9 trillion BEAM and sells them in the pools. Four are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order that makes the attacker a minter, who then mints. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0x7e9e4c0876b2102f33a1d82117cc73b7fddd0032: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.02 ETH + 1 priced token = $53
- `value.usd` is what the Safe holds: $53.
- Market sales, not counted in `value.usd`: new BEAM sold in the exchange pools pay 809.86 WETH, 51.51 USDT, 18.92 ETH, 10.04 USDC in the run. Every Uniswap pool of BEAM against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take BEAM were not run.
- Ceiling: new BEAM have no limit beside the 56,985,935,307 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: eight of the nine owners have sent transactions.
- An index of role events shows no minter today.
- Who paid in: what is left, 0.02 ETH and 0.02 WETH, came after the big sums had left. It is small fees on sales of the project's NFTs, paid out by a marketplace (fee-paid). Nobody deposits here. `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
