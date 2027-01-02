---
id: gnosissafe-1a694a09-admin-owner-keys
format: 2
title: "Four forged keys can mint USDY without backing and take any holder's"
status: candidate
severity: MEDIUM
justification: "Four forged keys mint and rewrite USDY at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x1a694a09494e214a3be3652e4b343b7b81a73ad7#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1545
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
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  fn: "getThreshold()(uint256)"
  is: 4
  says: "four owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  fn: "getOwners()(address[])"
  is: ["0x40482b9538a418cb62b92f14cc13d20092b3dbb4", "0x189d409b807ac1949fe82c143270992fe9457607", "0x60f030d621a4ab27dff024a8e43eb36e2d95fb02", "0xaa1e4eef723ceadd137b3ad39ea540da4b092f8e", "0x74a4c329aa5a6bfa16bd32baf37209f4c632173d", "0x020679ff2bc53758bebad1bbe0ab0cf7c1bed241", "0x59702bb067eeae05ac2c1b8c6f30dffd1cc29893"]
  says: "the seven owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x40482b9538a418cb62b92f14cc13d20092b3dbb4"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x40482b9538a418cb62b92f14cc13d20092b3dbb4"
  min: 33
  says: "this key has sent 33 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0x189d409b807ac1949fe82c143270992fe9457607"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x189d409b807ac1949fe82c143270992fe9457607"
  min: 92
  says: "this key has sent 92 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x60f030d621a4ab27dff024a8e43eb36e2d95fb02"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x60f030d621a4ab27dff024a8e43eb36e2d95fb02"
  min: 317
  says: "this key has sent 317 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0xaa1e4eef723ceadd137b3ad39ea540da4b092f8e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0xaa1e4eef723ceadd137b3ad39ea540da4b092f8e"
  min: 426
  says: "this key has sent 426 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x74a4c329aa5a6bfa16bd32baf37209f4c632173d"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x74a4c329aa5a6bfa16bd32baf37209f4c632173d"
  min: 36
  says: "this key has sent 36 transactions, so its public key is known"
  for: [what, notes]
- id: owner-6
  code: "0x020679ff2bc53758bebad1bbe0ab0cf7c1bed241"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-7
  code: "0x59702bb067eeae05ac2c1b8c6f30dffd1cc29893"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-7-sent
  nonce: "0x59702bb067eeae05ac2c1b8c6f30dffd1cc29893"
  min: 36
  says: "this key has sent 36 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  fn: "nonce()(uint256)"
  is: 225
  says: "the Safe has run 225 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000040482b9538a418cb62b92f14cc13d20092b3dbb4000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000040482b9538a418cb62b92f14cc13d20092b3dbb4000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x96f6ef951840721adbf46ac996b59e0235cb985c"
  fn: "symbol()(string)"
  is: "USDY"
  says: "the token is USDY"
  for: [what, notes]
- id: token-name
  call: "0x96f6ef951840721adbf46ac996b59e0235cb985c"
  fn: "name()(string)"
  is: "Ondo U.S. Dollar Yield"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x96f6ef951840721adbf46ac996b59e0235cb985c"
  fn: "totalSupply()(uint256)"
  is: 1087802813501967308617520994
  says: "1,087,802,813 USDY exist"
  for: [what, notes]
- id: pa-owner
  call: "0x3ed61633057da0bc58f84b2b9002845e56f94c19"
  fn: "owner()(address)"
  is: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  says: "this Safe owns the contract that replaces USDY's code"
  for: [what, evidence-2, justification, notes]
- id: pa-slot
  storage: "0x96f6ef951840721adbf46ac996b59e0235cb985c"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x0000000000000000000000003ed61633057da0bc58f84b2b9002845e56f94c19"
  says: "and USDY names that contract as its admin"
  for: [what, evidence-2, justification, notes]
- id: upgrade
  call: "0x3ed61633057da0bc58f84b2b9002845e56f94c19"
  data: "0x99a88ec400000000000000000000000096f6ef951840721adbf46ac996b59e0235cb985c000000000000000000000000ea0f7eebdc2ae40edfe33bf03d332f8a7f617528"
  from: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  is: "0x"
  says: "called by this Safe, it accepts an order to set USDY's code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other
  call: "0x3ed61633057da0bc58f84b2b9002845e56f94c19"
  data: "0x99a88ec400000000000000000000000096f6ef951840721adbf46ac996b59e0235cb985c000000000000000000000000ea0f7eebdc2ae40edfe33bf03d332f8a7f617528"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  data: "0x6a7612020000000000000000000000003ed61633057da0bc58f84b2b9002845e56f94c190000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec400000000000000000000000096f6ef951840721adbf46ac996b59e0235cb985c000000000000000000000000ea0f7eebdc2ae40edfe33bf03d332f8a7f617528000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104a472aa043add3a9be55ca46f7ce8454306240a99adc6a94653ae3318acc13a2b7e1d3eb2a45126f3073d8d3dee1d9d22cfdcd7fc4a9027a844b901fe3aad603a1bf6d18c2164fb2bce53b8918d74cab24e0de7433c813e6a1c8b04fed18d2be4e776a23a6e5bfd4d1b58a4069be7f27b6c24444f7061839e54f01c0133930fcf781c28945ca9734b5f6043b4804a10bcf21d8001681bc0ac75676d407abf6ba8760a7166a1b2726db7b6d2cb75fb57287697a85f7624e44fa34020be25a34a46ecb71c136b2143fc7442dfb536902b35594f5a9470394a6bc80b4b9aa1550f9fadcf4835f8d53d69717e6f7ce9cfb4c99c4a35abad7b840edbc9c8532bdb649b9037981b00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x1a694a09494e214a3be3652e4b343b7b81a73ad7":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x3dcd3d8d235c2798021d4b970a213f5ca99bb58d6f6db310de2f6515454131c7": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with four test keys set as owners, their order to set USDY's code goes through"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  data: "0x6a7612020000000000000000000000003ed61633057da0bc58f84b2b9002845e56f94c190000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec400000000000000000000000096f6ef951840721adbf46ac996b59e0235cb985c000000000000000000000000ea0f7eebdc2ae40edfe33bf03d332f8a7f617528000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104a472aa043add3a9be55ca46f7ce8454306240a99adc6a94653ae3318acc13a2b7e1d3eb2a45126f3073d8d3dee1d9d22cfdcd7fc4a9027a844b901fe3aad603a1bf6d18c2164fb2bce53b8918d74cab24e0de7433c813e6a1c8b04fed18d2be4e776a23a6e5bfd4d1b58a4069be7f27b6c24444f7061839e54f01c0133930fcf781c28945ca9734b5f6043b4804a10bcf21d8001681bc0ac75676d407abf6ba8760a7166a1b2726db7b6d2cb75fb57287697a85f7624e44fa34020be25a34a46ecb71c136b2143fc7442dfb536902b35594f5a9470394a6bc80b4b9aa1550f9fadcf4835f8d53d69717e6f7ce9cfb4c99c4a35abad7b840edbc9c8532bdb649b9037981b00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  data: "0x6a7612020000000000000000000000003ed61633057da0bc58f84b2b9002845e56f94c190000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec400000000000000000000000096f6ef951840721adbf46ac996b59e0235cb985c000000000000000000000000ea0f7eebdc2ae40edfe33bf03d332f8a7f617528000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104a472aa043add3a9be55ca46f7ce8454306240a99adc6a94653ae3318acc13a2b7e1d3eb2a45126f3073d8d3dee1d9d22cfdcd7fc4a9027a844b901fe3aad603a1bf6d18c2164fb2bce53b8918d74cab24e0de7433c813e6a1c8b04fed18d2be4e776a23a6e5bfd4d1b58a4069be7f27b6c24444f7061839e54f01c0133930fcf781c28945ca9734b5f6043b4804a10bcf21d8001681bc0ac75676d407abf6ba8760a7166a1b2726db7b6d2cb75fb57287697a85f7624e44fa34020be25a34a46ecb71c136b2143fc7442dfb536902b35594f5a9470394a6bc80b4b9aa1550f9fadcf4835f8d53d69717e6f7ce9cfb4c99c4a35abad7b840edbc9c8532bdb649b9037981b00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x1a694a09494e214a3be3652e4b343b7b81a73ad7":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/dfd855aaff65a072533b865de8b588ca948d7444/token-controllers/runs/USDY.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/dfd855aaff65a072533b865de8b588ca948d7444/token-controllers/runs/Seven.t.sol"
  says: "the test that made it"
  for: [notes]
- id: pa-owner-r
  call: "0xd037a4c1c6b7368cad2537c67e0dc75369d252e9"
  fn: "owner()(address)"
  is: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  says: "this Safe owns the contract that replaces rUSDY's code"
  for: [what, evidence-2, justification, notes]
- id: pa-slot-r
  storage: "0xaf37c1167910ebc994e266949387d2c7c326b879"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x000000000000000000000000d037a4c1c6b7368cad2537c67e0dc75369d252e9"
  says: "and rUSDY names that contract as its admin"
  for: [what, evidence-2, justification, notes]
- id: upgrade-r
  call: "0xd037a4c1c6b7368cad2537c67e0dc75369d252e9"
  data: "0x99a88ec4000000000000000000000000af37c1167910ebc994e266949387d2c7c326b87900000000000000000000000058910371d0b52dcf9d2e0a1af4e0078c58436908"
  from: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  is: "0x"
  says: "called by this Safe, it accepts an order to set rUSDY's code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other-r
  call: "0xd037a4c1c6b7368cad2537c67e0dc75369d252e9"
  data: "0x99a88ec4000000000000000000000000af37c1167910ebc994e266949387d2c7c326b87900000000000000000000000058910371d0b52dcf9d2e0a1af4e0078c58436908"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: minter
  call: "0x96f6ef951840721adbf46ac996b59e0235cb985c"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"]
  is: true
  says: "this Safe may also mint USDY directly"
  for: [what, notes]
- id: redeem-limit
  call: "0x98db502215da1ad9f626d4a0090a8a2f4971003c"
  fn: "globalRedemptionLimits(address)(uint256,uint256,uint256,uint256)"
  args: ["0x96f6ef951840721adbf46ac996b59e0235cb985c"]
  is: [1017521688645832888668165, 1798573907, 15000000000000000000000000, 86400]
  says: "Ondo redeems at most $15 million of USDY a day for all its customers"
  for: [notes]
- id: instant
  call: "0xa42613c243b67bf6194ac327795b926b4b491f15"
  fn: "rwaToken()(address)"
  is: "0x96f6ef951840721adbf46ac996b59e0235cb985c"
  says: "the instant manager 0xa42613c2 redeems USDY"
  for: [what, notes]
- id: registered
  call: "0xcf6958d69d535fd03bd6df3f4fe6cdcd127d97df"
  fn: "getRegisteredID(address,address)(bytes32)"
  args: ["0x96f6ef951840721adbf46ac996b59e0235cb985c", "0x4e057799481f8f8087c139413fed4500355a7448"]
  is: "0x5553445900000000a3401fd09ccc463700000000000000000000000000000000"
  says: "Ondo has registered the account 0x4e057799 as a customer"
  for: [what, notes]
- id: oracle-admin
  call: "0xbaec2b9fe27cd054e1c0c2b720af117d9d7ec871"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000000", "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"]
  is: true
  says: "this Safe is an admin of a price oracle of USDY"
  for: [notes]
- id: manager-admin
  call: "0x25a103a1d6aec5967c1a4fe2039cdc514886b97e"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000000", "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"]
  is: true
  says: "and of USDY's older manager"
  for: [notes]
- id: bridge
  call: "0xa6275720b3fb1efe3e6ef2b5bf2293148852307d"
  fn: "owner()(address)"
  is: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  says: "and owns the LayerZero bridge of USDY"
  for: [notes]
- id: customer
  code: "0x4e057799481f8f8087c139413fed4500355a7448"
  is: empty
  says: "this registered customer of Ondo is a plain key"
  for: [what, notes]
- id: customer-sent
  nonce: "0x4e057799481f8f8087c139413fed4500355a7448"
  min: 12
  says: "it has sent 12 transactions, so its public key is known"
  for: [what, notes]
- id: eth-paid
  tx: "0xc89678fb3faffe09c41f4d6b197abb95e991d0168d08960e0233e25edfd47279"
  to: "0x3d85c41e1a24a970a93436bf6379f53317272d6c"
  ok: true
  says: "the Safe 0x3d85c41e pays 1 ETH into this one"
  for: [whose, notes]
- id: usdc-paid
  tx: "0xee350e8b41346bf277c1173a37d34d6d729cc59462d60c201e8d3e7410ade178"
  to: "0x30c0727dac53eb6cab8e4f93cfc4e6e630e7bc58"
  ok: true
  says: "the Safe 0x30c0727d pays 500 USDC into this one"
  for: [whose, notes]
- id: same-hands
  tx: "0xd3589a3660b726c57806162a52db1132e9c52a450542358f17c6df9b1874606f"
  to: "0x3d85c41e1a24a970a93436bf6379f53317272d6c"
  ok: true
  says: "the account that created USDY sends an order of 0x3d85c41e"
  for: [whose, notes]
sources:
- who: "parithosh:01a257b2-46d3, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: [ondomintburnadapter-a6275720-dvn-mint]
---

## What happens

This Safe mints Ondo's USDY and can replace its code. It obeys four of its seven ECDSA keys. A quantum attacker with four takes any holder's USDY and makes new ones, at once. Market sales bring about $46,000. With a key of one of Ondo's registered customers too, its contract pays $10.0 million.

## Evidence

- [This Safe](https://etherscan.io/address/0x1a694a09494e214a3be3652e4b343b7b81a73ad7#readProxyContract) needs four of its seven owners, all plain ECDSA keys without code.
- [The contract](https://etherscan.io/address/0x3ed61633057da0bc58f84b2b9002845e56f94c19#readContract) that replaces the code of [USDY](https://etherscan.io/address/0x96f6ef951840721adbf46ac996b59e0235cb985c#readProxyContract) is owned by this Safe.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/dfd855aaff65a072533b865de8b588ca948d7444/token-controllers/runs/USDY.txt), four test keys replace the code, take a holder's 347.8 million USDY and sell new ones; Ondo pays the customer. Three are refused.

## Reviewer notes

### Mechanism

The Safe owns the ProxyAdmin 0x3ed61633, which alone can change USDY's code. The forged owners sign one order that puts their own code in USDY's place. That code keeps USDY working and adds two functions only the attacker can call: one writes new tokens to any account, the other moves any holder's tokens. The Safe also holds USDY's minter role, and the same power over rUSDY, which wraps USDY.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0x1a694a09494e214a3be3652e4b343b7b81a73ad7: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.68 ETH + 1 priced token = $1,545
- `value.usd` is what the Safe holds: $1,545.
- Market sales, not counted in `value.usd`: new USDY sold in the exchange pools pay 45,453 USDC, 5.06 USDT, 0.14 ETH in the run. Every Uniswap pool of USDY against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take USDY were not run.
- Outside that value: with one more forged key, that of a customer registered with Ondo such as 0x4e057799 (registered, customer, customer-sent), Ondo's instant manager 0xa42613c2 paid 9,999,906 USDC for new USDY in the run. It pays one customer up to $10 million a day and all of them up to $15 million (redeem-limit).
- Ceiling: all 1,087,802,813 USDY in existence are within reach, and new ones without limit. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: six of the seven owners have sent transactions.
- The Safe also owns Ondo's LayerZero bridge for USDY, on the card ondomintburnadapter-a6275720-dvn-mint, and is an admin of a price oracle of USDY, 0xbaec2b9f, and of its older manager, 0x25a103a1 (bridge, oracle-admin, manager-admin). What those allow was not run.
- Who paid in: 1 ETH and 500 USDC from two other Safes, 0x3d85c41e and 0x30c0727d. The accounts that created USDY and this Safe send those Safes' orders (eth-paid, usdc-paid, same-hands). `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
