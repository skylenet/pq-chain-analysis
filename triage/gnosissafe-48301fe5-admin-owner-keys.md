---
id: gnosissafe-48301fe5-admin-owner-keys
format: 2
title: "Four forged keys can mint GRT, the token of The Graph, without limit"
status: candidate
severity: MEDIUM
justification: "Four forged keys mint GRT at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x48301fe520f72994d32ead72e2b6a8447873cf50#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 2662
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
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  fn: "getThreshold()(uint256)"
  is: 4
  says: "four owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  fn: "getOwners()(address[])"
  is: ["0xdc524f119a00cab2be368388f55edb9cb7071397", "0x8f0373cc982ce86892f1169a0e36b7b3df6a060a", "0x3252567a834c05b756f5562b13158e398e14ad8e", "0xccd92ac3b11bd39c1b0fb92639ba24bd80efa8a5", "0xf53f07d48b08483330b57f029a9f1369158d4011", "0x7eabe4f636b937628a7fe503bd7f06772c047fee", "0xb02ce52e8b7344d306b60cb1e0d4db1ef86b80b0"]
  says: "the seven owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0xdc524f119a00cab2be368388f55edb9cb7071397"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x8f0373cc982ce86892f1169a0e36b7b3df6a060a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x8f0373cc982ce86892f1169a0e36b7b3df6a060a"
  min: 1
  says: "this key has sent 1 transaction, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x3252567a834c05b756f5562b13158e398e14ad8e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x3252567a834c05b756f5562b13158e398e14ad8e"
  min: 7
  says: "this key has sent 7 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0xccd92ac3b11bd39c1b0fb92639ba24bd80efa8a5"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5
  code: "0xf53f07d48b08483330b57f029a9f1369158d4011"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0xf53f07d48b08483330b57f029a9f1369158d4011"
  min: 1
  says: "this key has sent 1 transaction, so its public key is known"
  for: [what, notes]
- id: owner-6
  code: "0x7eabe4f636b937628a7fe503bd7f06772c047fee"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-6-sent
  nonce: "0x7eabe4f636b937628a7fe503bd7f06772c047fee"
  min: 11
  says: "this key has sent 11 transactions, so its public key is known"
  for: [what, notes]
- id: owner-7
  code: "0xb02ce52e8b7344d306b60cb1e0d4db1ef86b80b0"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-7-sent
  nonce: "0xb02ce52e8b7344d306b60cb1e0d4db1ef86b80b0"
  min: 45
  says: "this key has sent 45 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  fn: "nonce()(uint256)"
  is: 116
  says: "the Safe has run 116 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000dc524f119a00cab2be368388f55edb9cb7071397000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000dc524f119a00cab2be368388f55edb9cb7071397000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xc944e90c64b2c07662a292be6244bdf05cda44a7"
  fn: "symbol()(string)"
  is: "GRT"
  says: "the token is GRT"
  for: [what, notes]
- id: token-name
  call: "0xc944e90c64b2c07662a292be6244bdf05cda44a7"
  fn: "name()(string)"
  is: "Graph Token"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xc944e90c64b2c07662a292be6244bdf05cda44a7"
  fn: "totalSupply()(uint256)"
  is: 10800262816048213436822328009
  says: "10,800,262,816 GRT exist"
  for: [what, notes]
- id: governor
  call: "0xc944e90c64b2c07662a292be6244bdf05cda44a7"
  fn: "governor()(address)"
  is: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  says: "this Safe governs GRT"
  for: [what, evidence-2, justification, notes]
- id: name
  call: "0xc944e90c64b2c07662a292be6244bdf05cda44a7"
  data: "0x983b2d560000000000000000000000009999999999999999999999999999999999999999"
  from: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  is: "0x"
  says: "called by this Safe, GRT takes a stranger as a minter"
  for: [what, evidence-2, justification, notes]
- id: name-other
  call: "0xc944e90c64b2c07662a292be6244bdf05cda44a7"
  data: "0x983b2d560000000000000000000000009999999999999999999999999999999999999999"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  data: "0x6a761202000000000000000000000000c944e90c64b2c07662a292be6244bdf05cda44a70000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000024983b2d56000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000010453b06019efc580d872887a4dd20d67ff6125b74e80e00a1715d74e0492dca9f91395b83ee91d41c51182dd39c92a4242bbea5e5a64facd136d05ce76db4911bf1b044a15c4928841d9cd15e0f94665e1330edd6b8c62b845d0e8d70ba3d62ba61d1318a65b427decbb6d6f5329a4474090679a464f04932316468aba395613991e1cc5c094e436527ee4e9b05231ff6e8a8b12d0e3d21066c081e070b21dd4dfbc5f156875b5182eed048ed19594b5baf500f000554d3a4b3d8b732705ae953d12151bc88bd47ab640f80749f854de511f8975b66c1e9968ba67cdca539d1e26f8f5a31a77610c3cecf664adb71b5cfc7faa87900ac3e1f3036601293c87d0c43a749b1c00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x48301fe520f72994d32ead72e2b6a8447873cf50":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x3dcd3d8d235c2798021d4b970a213f5ca99bb58d6f6db310de2f6515454131c7": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with four test keys set as owners, their order makes a stranger a minter of GRT"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  data: "0x6a761202000000000000000000000000c944e90c64b2c07662a292be6244bdf05cda44a70000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000024983b2d56000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000010453b06019efc580d872887a4dd20d67ff6125b74e80e00a1715d74e0492dca9f91395b83ee91d41c51182dd39c92a4242bbea5e5a64facd136d05ce76db4911bf1b044a15c4928841d9cd15e0f94665e1330edd6b8c62b845d0e8d70ba3d62ba61d1318a65b427decbb6d6f5329a4474090679a464f04932316468aba395613991e1cc5c094e436527ee4e9b05231ff6e8a8b12d0e3d21066c081e070b21dd4dfbc5f156875b5182eed048ed19594b5baf500f000554d3a4b3d8b732705ae953d12151bc88bd47ab640f80749f854de511f8975b66c1e9968ba67cdca539d1e26f8f5a31a77610c3cecf664adb71b5cfc7faa87900ac3e1f3036601293c87d0c43a749b1c00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  data: "0x6a761202000000000000000000000000c944e90c64b2c07662a292be6244bdf05cda44a70000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000024983b2d56000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000010453b06019efc580d872887a4dd20d67ff6125b74e80e00a1715d74e0492dca9f91395b83ee91d41c51182dd39c92a4242bbea5e5a64facd136d05ce76db4911bf1b044a15c4928841d9cd15e0f94665e1330edd6b8c62b845d0e8d70ba3d62ba61d1318a65b427decbb6d6f5329a4474090679a464f04932316468aba395613991e1cc5c094e436527ee4e9b05231ff6e8a8b12d0e3d21066c081e070b21dd4dfbc5f156875b5182eed048ed19594b5baf500f000554d3a4b3d8b732705ae953d12151bc88bd47ab640f80749f854de511f8975b66c1e9968ba67cdca539d1e26f8f5a31a77610c3cecf664adb71b5cfc7faa87900ac3e1f3036601293c87d0c43a749b1c00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x48301fe520f72994d32ead72e2b6a8447873cf50":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: rewards
  call: "0xc944e90c64b2c07662a292be6244bdf05cda44a7"
  fn: "isMinter(address)(bool)"
  args: ["0x9ac758ab77733b4150a901ebd659cbf8cb93ed66"]
  is: true
  says: "the contract 0x9ac758ab is a minter today"
  for: [notes]
- id: gateway
  call: "0xc944e90c64b2c07662a292be6244bdf05cda44a7"
  fn: "isMinter(address)(bool)"
  args: ["0x01cdc91b0a9ba741903aa3699bf4ce31d6c5cc06"]
  is: true
  says: "so is the contract 0x01cdc91b"
  for: [notes]
- id: rewards-code
  code: "0x9ac758ab77733b4150a901ebd659cbf8cb93ed66"
  is: contract
  says: "the first is a contract"
  for: [notes]
- id: gateway-code
  code: "0x01cdc91b0a9ba741903aa3699bf4ce31d6c5cc06"
  is: contract
  says: "the second is a contract"
  for: [notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/GRT.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/TenA.t.sol"
  says: "the test that made it"
  for: [notes]
- id: lock-made
  tx: "0xd011f33c01604e3a6eafcb85d822715424187a9d5a63dd5ebc9746d7bb8a8097"
  ok: true
  says: "the creator of GRT makes the lock contract 0x32ec7a59"
  for: [whose, notes]
- id: lock-paid
  tx: "0x9a3ef26fa7514ff94395f0219480210ac470cc7d20f4c668533b251eec031dd1"
  to: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  ok: true
  says: "that lock pays GRT to this Safe"
  for: [whose, notes]
- id: gas-paid
  tx: "0xc8564d1c5999565ec1d742915f888c5974d3ec349d488cc057756867e3ceb042"
  to: "0x48301fe520f72994d32ead72e2b6a8447873cf50"
  ok: true
  says: "0xea68f99a pays 0.03 ETH into this Safe"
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

This Safe names who may mint GRT, the token of The Graph. It obeys four of its seven ECDSA keys. A quantum attacker who derives four mints without limit, at once, at every holder's expense. Few trade on Ethereum: market sales bring about $560.

## Evidence

- [This Safe](https://etherscan.io/address/0x48301fe520f72994d32ead72e2b6a8447873cf50#readProxyContract) needs four of its seven owners, all plain ECDSA keys without code.
- [GRT](https://etherscan.io/address/0xc944e90c64b2c07662a292be6244bdf05cda44a7#readContract) has this Safe as its governor, who names its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/GRT.txt), four test keys name a minter, who mints 108.0 trillion GRT and sells them in the pools. Three are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order that makes the attacker a minter, who then mints. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 170 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0x48301fe520f72994d32ead72e2b6a8447873cf50: verified, name Proxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.03 ETH + 1 priced token = $2,662
- `value.usd` is what the Safe holds: $2,662.
- Market sales, not counted in `value.usd`: new GRT sold in the exchange pools pay 226.07 USDC, 27.75 USDT, 0.14 ETH, 0.06 WETH in the run. Every Uniswap pool of GRT against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take GRT were not run.
- Ceiling: new GRT have no limit beside the 10,800,262,816 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: five of the seven owners have sent transactions.
- Two contracts are minters today, 0x9ac758ab and 0x01cdc91b (rewards, gateway). Who can make them mint was not read.
- Who paid in: 200,000 GRT left from a lock contract that the creator of GRT had created (lock-made, lock-paid), and 0.03 ETH for gas (gas-paid). `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
