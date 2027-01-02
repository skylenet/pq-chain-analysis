---
id: safe-1ea169ec-admin-owner-keys
format: 2
title: "Three forged keys can mint USN after one day and take any holder's after two"
status: candidate
severity: MEDIUM
justification: "Three forged keys mint USN after one day; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x1ea169ecccf7714e7ba04900e1a3357cca77327f#code
  proxy_of: "0xff51a5898e281db6dfc7855790607438df2ca44b"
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
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  fn: "getOwners()(address[])"
  is: ["0x5ef8aa9cb6b2dedcd02509058cf99d3d44d023c3", "0xe45bb0d3cc77702e1310bb621c59c778304a42d0", "0x09ce2d1c37772f7ff666b6447a66a5ebd2833799", "0x0057f25088b450170229d78b5700ed735c7cc722", "0x8b3641db7737ffab752718fcc772161ec09fad01"]
  says: "the five owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x5ef8aa9cb6b2dedcd02509058cf99d3d44d023c3"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x5ef8aa9cb6b2dedcd02509058cf99d3d44d023c3"
  min: 12
  says: "this key has sent 12 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0xe45bb0d3cc77702e1310bb621c59c778304a42d0"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3
  code: "0x09ce2d1c37772f7ff666b6447a66a5ebd2833799"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x09ce2d1c37772f7ff666b6447a66a5ebd2833799"
  min: 362
  says: "this key has sent 362 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0x0057f25088b450170229d78b5700ed735c7cc722"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0x0057f25088b450170229d78b5700ed735c7cc722"
  min: 28
  says: "this key has sent 28 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x8b3641db7737ffab752718fcc772161ec09fad01"
  is: delegation
  target: "0x63c0c19a282a1b52b07dd5a65b58948a07dae32b"
  says: "this owner has an EIP-7702 delegation: its ECDSA key still signs for it"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x8b3641db7737ffab752718fcc772161ec09fad01"
  min: 198
  says: "this key has sent 198 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  fn: "nonce()(uint256)"
  is: 374
  says: "the Safe has run 374 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  fn: "VERSION()(string)"
  is: "1.5.0"
  says: "the Safe runs version 1.5.0"
  for: [notes]
- id: singleton
  storage: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  slot: "0x0"
  is: "0x000000000000000000000000ff51a5898e281db6dfc7855790607438df2ca44b"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000005ef8aa9cb6b2dedcd02509058cf99d3d44d023c3000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000005ef8aa9cb6b2dedcd02509058cf99d3d44d023c3000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xda67b4284609d2d48e5d10cfac411572727dc1ed"
  fn: "symbol()(string)"
  is: "USN"
  says: "the token is USN"
  for: [what, notes]
- id: token-name
  call: "0xda67b4284609d2d48e5d10cfac411572727dc1ed"
  fn: "name()(string)"
  is: "USN"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xda67b4284609d2d48e5d10cfac411572727dc1ed"
  fn: "totalSupply()(uint256)"
  is: 38374907821810736842252927
  says: "38,374,907 USN exist"
  for: [what, notes]
- id: lock-owner
  call: "0xe5e412c212b4fbbf550a94e7bd5e83db0b315a7f"
  fn: "owner()(address)"
  is: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  says: "this Safe owns the timelock"
  for: [what, evidence-2, justification, notes]
- id: lock-delay
  call: "0xe5e412c212b4fbbf550a94e7bd5e83db0b315a7f"
  fn: "delay()(uint256)"
  is: 172800
  says: "which makes every change of code wait two days"
  for: [what, evidence-2, justification, notes]
- id: pa-owner
  call: "0x55f39512cb43111a13e8440ee3e3602e72628239"
  fn: "owner()(address)"
  is: "0xe5e412c212b4fbbf550a94e7bd5e83db0b315a7f"
  says: "the timelock owns the contract that replaces the code of USN"
  for: [what, evidence-2, notes]
- id: pa-slot
  storage: "0xda67b4284609d2d48e5d10cfac411572727dc1ed"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x00000000000000000000000055f39512cb43111a13e8440ee3e3602e72628239"
  says: "and USN names that contract as its admin"
  for: [what, evidence-2, notes]
- id: announce
  call: "0xe5e412c212b4fbbf550a94e7bd5e83db0b315a7f"
  data: "0xe14f834100000000000000000000000055f39512cb43111a13e8440ee3e3602e72628239000000000000000000000000da67b4284609d2d48e5d10cfac411572727dc1ed000000000000000000000000ca11bde05977b3631167028862be2a173976ca1100000000000000000000000000000000000000000000000000000000000000800000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  is: "0x"
  says: "called by this Safe, the timelock takes a change of code"
  for: [what, evidence-2, justification, notes]
- id: announce-other
  call: "0xe5e412c212b4fbbf550a94e7bd5e83db0b315a7f"
  data: "0xe14f834100000000000000000000000055f39512cb43111a13e8440ee3e3602e72628239000000000000000000000000da67b4284609d2d48e5d10cfac411572727dc1ed000000000000000000000000ca11bde05977b3631167028862be2a173976ca1100000000000000000000000000000000000000000000000000000000000000800000000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: token-owner
  call: "0xda67b4284609d2d48e5d10cfac411572727dc1ed"
  fn: "owner()(address)"
  is: "0x064eed122668fe5031068b7f42b82396a576997a"
  says: "a second timelock owns USN itself"
  for: [what, evidence-2, notes]
- id: second-owner
  call: "0x064eed122668fe5031068b7f42b82396a576997a"
  fn: "owner()(address)"
  is: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  says: "and belongs to this Safe too"
  for: [what, evidence-2, justification, notes]
- id: admin-delay
  call: "0x064eed122668fe5031068b7f42b82396a576997a"
  fn: "delay(address,bytes4)(uint256)"
  args: ["0xda67b4284609d2d48e5d10cfac411572727dc1ed", "0x704b6c02"]
  is: 86400
  says: "it makes a change of the minter wait one day"
  for: [what, evidence-2, justification, notes]
- id: run-mint
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/69c28838f76ee38743bd4ea42b81eb8594e2be99/token-controllers/runs/USN_mint.txt"
  says: "the run of the faster way: a new minter after one day"
  for: [what, justification, notes]
- id: taken
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  data: "0x6a761202000000000000000000000000e5e412c212b4fbbf550a94e7bd5e83db0b315a7f00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022000000000000000000000000000000000000000000000000000000000000000a4e14f834100000000000000000000000055f39512cb43111a13e8440ee3e3602e72628239000000000000000000000000da67b4284609d2d48e5d10cfac411572727dc1ed000000000000000000000000ca11bde05977b3631167028862be2a173976ca11000000000000000000000000000000000000000000000000000000000000008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c355cb569acad3626e4b2627ad2cbef8a559ba6a2d3c547f987c1cad521e74d62c79873ac207e7cfca75c92daa7a43513fe923ea8a31e5d56c4bde9b7e6c3d67da1b35a07d1a263610d05c699713e2e8d522ce792a21645ce331dbf24ab1f80e2e787d4f48e4e1eb5cd7a07df3479b3dd4f026c036f21fd5709f224e2cc2f5d593901c61452616aea53316f49c59536402c76c34472836e23ad8813771ac4af43098296c7d2a5a9132a66a24c9487691c7d26fcd9643296c07bf91469712d99dbfe92a1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x1ea169ecccf7714e7ba04900e1a3357cca77327f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order to set USN's code goes through"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  data: "0x6a761202000000000000000000000000e5e412c212b4fbbf550a94e7bd5e83db0b315a7f00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022000000000000000000000000000000000000000000000000000000000000000a4e14f834100000000000000000000000055f39512cb43111a13e8440ee3e3602e72628239000000000000000000000000da67b4284609d2d48e5d10cfac411572727dc1ed000000000000000000000000ca11bde05977b3631167028862be2a173976ca11000000000000000000000000000000000000000000000000000000000000008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c355cb569acad3626e4b2627ad2cbef8a559ba6a2d3c547f987c1cad521e74d62c79873ac207e7cfca75c92daa7a43513fe923ea8a31e5d56c4bde9b7e6c3d67da1b35a07d1a263610d05c699713e2e8d522ce792a21645ce331dbf24ab1f80e2e787d4f48e4e1eb5cd7a07df3479b3dd4f026c036f21fd5709f224e2cc2f5d593901c61452616aea53316f49c59536402c76c34472836e23ad8813771ac4af43098296c7d2a5a9132a66a24c9487691c7d26fcd9643296c07bf91469712d99dbfe92a1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x1ea169ecccf7714e7ba04900e1a3357cca77327f"
  data: "0x6a761202000000000000000000000000e5e412c212b4fbbf550a94e7bd5e83db0b315a7f00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022000000000000000000000000000000000000000000000000000000000000000a4e14f834100000000000000000000000055f39512cb43111a13e8440ee3e3602e72628239000000000000000000000000da67b4284609d2d48e5d10cfac411572727dc1ed000000000000000000000000ca11bde05977b3631167028862be2a173976ca11000000000000000000000000000000000000000000000000000000000000008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c355cb569acad3626e4b2627ad2cbef8a559ba6a2d3c547f987c1cad521e74d62c79873ac207e7cfca75c92daa7a43513fe923ea8a31e5d56c4bde9b7e6c3d67da1b35a07d1a263610d05c699713e2e8d522ce792a21645ce331dbf24ab1f80e2e787d4f48e4e1eb5cd7a07df3479b3dd4f026c036f21fd5709f224e2cc2f5d593901c61452616aea53316f49c59536402c76c34472836e23ad8813771ac4af43098296c7d2a5a9132a66a24c9487691c7d26fcd9643296c07bf91469712d99dbfe92a1b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x1ea169ecccf7714e7ba04900e1a3357cca77327f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/69c28838f76ee38743bd4ea42b81eb8594e2be99/token-controllers/runs/USN.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/69c28838f76ee38743bd4ea42b81eb8594e2be99/token-controllers/runs/TenC.t.sol"
  says: "the test that made it"
  for: [notes]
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

This Safe names the minter of USN, a dollar token, and can replace its code. It obeys three of its five ECDSA keys. A quantum attacker who derives three mints without limit after a one-day wait, and takes any holder's USN after two days. Market sales bring about $279,000.

## Evidence

- [This Safe](https://etherscan.io/address/0x1ea169ecccf7714e7ba04900e1a3357cca77327f#readProxyContract) needs three of its five owners, all plain ECDSA keys.
- This Safe owns [the timelock](https://etherscan.io/address/0x064eed122668fe5031068b7f42b82396a576997a#readContract) that names the minter of [USN](https://etherscan.io/address/0xda67b4284609d2d48e5d10cfac411572727dc1ed#readProxyContract) after a day, and [another](https://etherscan.io/address/0xe5e412c212b4fbbf550a94e7bd5e83db0b315a7f#readContract) that replaces its code after two.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/69c28838f76ee38743bd4ea42b81eb8594e2be99/token-controllers/runs/USN.txt), three test keys announce new code and, two days later, take 36.9 million USN from a holder and sell new ones. Two are refused.

## Reviewer notes

### Mechanism

The faster way: the timelock 0x064eed12 owns USN and may name its minter. Three forged owners announce the attacker and, one day later, make it so; the attacker then mints any amount. The stronger way: the timelock 0xe5e412c2 alone can change USN's code. The forged owners sign one order that announces their own code and, two days later, a second that installs it. That code keeps USN working and adds two functions only the attacker can call: one writes new tokens to any account, the other moves any holder's tokens. The owners can cancel an announced change, but an order with the same forged keys can replace them first (swap-run).

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xff51a5898e281db6dfc7855790607438df2ca44b
- Sourcify for 0x1ea169ecccf7714e7ba04900e1a3357cca77327f: verified, name SafeProxy
- Sourcify for 0xff51a5898e281db6dfc7855790607438df2ca44b: verified, name Safe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the Safe holds: nothing the tool prices.
- Market sales, not counted in `value.usd`: new USN sold in the exchange pools pay 279,733 USDT, 17.98 USDC in the run. Every Uniswap pool of USN against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take USN were not run.
- Ceiling: new USN have no limit beside the 38,374,907 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Two timelocks stand between an order and its effect, both owned by this Safe: a new minter waits one day (admin-delay), new code two (lock-delay). No module and no guard.
- The keys can be forged: four of the five owners have sent transactions.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
