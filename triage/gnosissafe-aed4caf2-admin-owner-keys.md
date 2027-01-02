---
id: gnosissafe-aed4caf2-admin-owner-keys
format: 2
title: "Four forged keys can mint OUSG without backing and take any holder's"
status: candidate
severity: MEDIUM
justification: "Four forged keys rewrite OUSG at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xaed4caf2e535d964165b4392342f71bac77e8367#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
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
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  fn: "getThreshold()(uint256)"
  is: 4
  says: "four owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  fn: "getOwners()(address[])"
  is: ["0x74a4c329aa5a6bfa16bd32baf37209f4c632173d", "0x189d409b807ac1949fe82c143270992fe9457607", "0x59702bb067eeae05ac2c1b8c6f30dffd1cc29893", "0x60f030d621a4ab27dff024a8e43eb36e2d95fb02", "0xaa1e4eef723ceadd137b3ad39ea540da4b092f8e", "0x020679ff2bc53758bebad1bbe0ab0cf7c1bed241", "0x40482b9538a418cb62b92f14cc13d20092b3dbb4"]
  says: "the seven owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x74a4c329aa5a6bfa16bd32baf37209f4c632173d"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x74a4c329aa5a6bfa16bd32baf37209f4c632173d"
  min: 36
  says: "this key has sent 36 transactions, so its public key is known"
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
  code: "0x59702bb067eeae05ac2c1b8c6f30dffd1cc29893"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x59702bb067eeae05ac2c1b8c6f30dffd1cc29893"
  min: 36
  says: "this key has sent 36 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0x60f030d621a4ab27dff024a8e43eb36e2d95fb02"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0x60f030d621a4ab27dff024a8e43eb36e2d95fb02"
  min: 317
  says: "this key has sent 317 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0xaa1e4eef723ceadd137b3ad39ea540da4b092f8e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0xaa1e4eef723ceadd137b3ad39ea540da4b092f8e"
  min: 426
  says: "this key has sent 426 transactions, so its public key is known"
  for: [what, notes]
- id: owner-6
  code: "0x020679ff2bc53758bebad1bbe0ab0cf7c1bed241"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-7
  code: "0x40482b9538a418cb62b92f14cc13d20092b3dbb4"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-7-sent
  nonce: "0x40482b9538a418cb62b92f14cc13d20092b3dbb4"
  min: 33
  says: "this key has sent 33 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  fn: "nonce()(uint256)"
  is: 408
  says: "the Safe has run 408 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000074a4c329aa5a6bfa16bd32baf37209f4c632173d000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000074a4c329aa5a6bfa16bd32baf37209f4c632173d000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x1b19c19393e2d034d8ff31ff34c81252fcbbee92"
  fn: "symbol()(string)"
  is: "OUSG"
  says: "the token is OUSG"
  for: [what, notes]
- id: token-name
  call: "0x1b19c19393e2d034d8ff31ff34c81252fcbbee92"
  fn: "name()(string)"
  is: "Ondo Short-Term U.S. Government Bond Fund"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x1b19c19393e2d034d8ff31ff34c81252fcbbee92"
  fn: "totalSupply()(uint256)"
  is: 944073512369868950923998
  says: "944,073 OUSG exist"
  for: [what, notes]
- id: pa-owner
  call: "0xba80aa44cc25e85cc30359150dfb1c7d041cf6d5"
  fn: "owner()(address)"
  is: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  says: "this Safe owns the contract that replaces OUSG's code"
  for: [what, evidence-2, justification, notes]
- id: pa-slot
  storage: "0x1b19c19393e2d034d8ff31ff34c81252fcbbee92"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x000000000000000000000000ba80aa44cc25e85cc30359150dfb1c7d041cf6d5"
  says: "and OUSG names that contract as its admin"
  for: [what, evidence-2, justification, notes]
- id: upgrade
  call: "0xba80aa44cc25e85cc30359150dfb1c7d041cf6d5"
  data: "0x99a88ec40000000000000000000000001b19c19393e2d034d8ff31ff34c81252fcbbee920000000000000000000000001ceb44b6e515abf009e0ccb6ddafd723886cf3ff"
  from: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  is: "0x"
  says: "called by this Safe, it accepts an order to set OUSG's code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other
  call: "0xba80aa44cc25e85cc30359150dfb1c7d041cf6d5"
  data: "0x99a88ec40000000000000000000000001b19c19393e2d034d8ff31ff34c81252fcbbee920000000000000000000000001ceb44b6e515abf009e0ccb6ddafd723886cf3ff"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: minter
  call: "0x1b19c19393e2d034d8ff31ff34c81252fcbbee92"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0xaed4caf2e535d964165b4392342f71bac77e8367"]
  is: true
  says: "this Safe may also mint OUSG directly"
  for: [notes]
- id: redeems
  call: "0x93358db73b6cd4b98d89c8f5f230e81a95c2643a"
  fn: "rwaToken()(address)"
  is: "0x1b19c19393e2d034d8ff31ff34c81252fcbbee92"
  says: "the instant manager 0x93358db7 redeems OUSG"
  for: [what, notes]
- id: customer
  code: "0xadf5e32eb413e62dc072aa5fd12f19a115ac3c12"
  is: empty
  says: "this customer of Ondo is a plain key"
  for: [what, notes]
- id: customer-sent
  nonce: "0xadf5e32eb413e62dc072aa5fd12f19a115ac3c12"
  min: 60
  says: "it has sent at least 60 transactions, so its public key is known"
  for: [what, notes]
- id: usdy-safe
  call: "0x1a694a09494e214a3be3652e4b343b7b81a73ad7"
  fn: "getOwners()(address[])"
  is: ["0x40482b9538a418cb62b92f14cc13d20092b3dbb4", "0x189d409b807ac1949fe82c143270992fe9457607", "0x60f030d621a4ab27dff024a8e43eb36e2d95fb02", "0xaa1e4eef723ceadd137b3ad39ea540da4b092f8e", "0x74a4c329aa5a6bfa16bd32baf37209f4c632173d", "0x020679ff2bc53758bebad1bbe0ab0cf7c1bed241", "0x59702bb067eeae05ac2c1b8c6f30dffd1cc29893"]
  says: "the Safe of USDY has the same seven owners"
  for: [notes]
- id: taken
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  data: "0x6a761202000000000000000000000000ba80aa44cc25e85cc30359150dfb1c7d041cf6d50000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec40000000000000000000000001b19c19393e2d034d8ff31ff34c81252fcbbee920000000000000000000000001ceb44b6e515abf009e0ccb6ddafd723886cf3ff000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104664514f94ca82099112bcce6e97df0c0f9cabc3e81d16c2674f4506be8d6d00b00f7d8cf00df34fbc2502f21ccb7dc4ad396dd2d1394506aebffc823248f00d91b7246f6349e8e4e0f5601dba961bf214a399f9264dd3502fc79360ac91b21d64757c7e81ffe6fe425479280867c15945ec7346f7a4dd673d2fa2efa7c567946ac1b28cd161e3af3e3262a6e6f925ebe3e0af9475d2e43103547b6bcaa166e8cf4815c10881fe82dedfda37c96449474a8598c9dbc17244ac0c15c30a833878376f91cb1bc168fbb8aff23aebb8a4d00d221ca246004b305489cae812df511a125e9794661a3d5a495a6651f4827ccbcfb51af48036d761c66a5c0df33a7a0431faf551c00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xaed4caf2e535d964165b4392342f71bac77e8367":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x3dcd3d8d235c2798021d4b970a213f5ca99bb58d6f6db310de2f6515454131c7": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with four test keys set as owners, their order to set OUSG's code goes through"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  data: "0x6a761202000000000000000000000000ba80aa44cc25e85cc30359150dfb1c7d041cf6d50000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec40000000000000000000000001b19c19393e2d034d8ff31ff34c81252fcbbee920000000000000000000000001ceb44b6e515abf009e0ccb6ddafd723886cf3ff000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104664514f94ca82099112bcce6e97df0c0f9cabc3e81d16c2674f4506be8d6d00b00f7d8cf00df34fbc2502f21ccb7dc4ad396dd2d1394506aebffc823248f00d91b7246f6349e8e4e0f5601dba961bf214a399f9264dd3502fc79360ac91b21d64757c7e81ffe6fe425479280867c15945ec7346f7a4dd673d2fa2efa7c567946ac1b28cd161e3af3e3262a6e6f925ebe3e0af9475d2e43103547b6bcaa166e8cf4815c10881fe82dedfda37c96449474a8598c9dbc17244ac0c15c30a833878376f91cb1bc168fbb8aff23aebb8a4d00d221ca246004b305489cae812df511a125e9794661a3d5a495a6651f4827ccbcfb51af48036d761c66a5c0df33a7a0431faf551c00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xaed4caf2e535d964165b4392342f71bac77e8367"
  data: "0x6a761202000000000000000000000000ba80aa44cc25e85cc30359150dfb1c7d041cf6d50000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec40000000000000000000000001b19c19393e2d034d8ff31ff34c81252fcbbee920000000000000000000000001ceb44b6e515abf009e0ccb6ddafd723886cf3ff000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104664514f94ca82099112bcce6e97df0c0f9cabc3e81d16c2674f4506be8d6d00b00f7d8cf00df34fbc2502f21ccb7dc4ad396dd2d1394506aebffc823248f00d91b7246f6349e8e4e0f5601dba961bf214a399f9264dd3502fc79360ac91b21d64757c7e81ffe6fe425479280867c15945ec7346f7a4dd673d2fa2efa7c567946ac1b28cd161e3af3e3262a6e6f925ebe3e0af9475d2e43103547b6bcaa166e8cf4815c10881fe82dedfda37c96449474a8598c9dbc17244ac0c15c30a833878376f91cb1bc168fbb8aff23aebb8a4d00d221ca246004b305489cae812df511a125e9794661a3d5a495a6651f4827ccbcfb51af48036d761c66a5c0df33a7a0431faf551c00000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xaed4caf2e535d964165b4392342f71bac77e8367":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/cdbf38706622d7d669c290ff519dbe11b7fd62f5/token-controllers/runs/OUSG.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/cdbf38706622d7d669c290ff519dbe11b7fd62f5/token-controllers/runs/TenC.t.sol"
  says: "the test that made it"
  for: [notes]
sources:
- who: "parithosh:01a257b2-46d3, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: [gnosissafe-1a694a09-admin-owner-keys]
---

## What happens

This Safe can replace the code of OUSG, Ondo's fund token. It obeys four of its seven ECDSA keys. A quantum attacker with four takes any holder's OUSG and makes new ones, at once. No market buys them, but with a key of one of Ondo's customers too, its contract pays $8.5 million.

## Evidence

- [This Safe](https://etherscan.io/address/0xaed4caf2e535d964165b4392342f71bac77e8367#readProxyContract) needs four of its seven owners, all plain ECDSA keys without code.
- [The contract](https://etherscan.io/address/0xba80aa44cc25e85cc30359150dfb1c7d041cf6d5#readContract) that replaces the code of [OUSG](https://etherscan.io/address/0x1b19c19393e2d034d8ff31ff34c81252fcbbee92#readProxyContract) is owned by this Safe.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/cdbf38706622d7d669c290ff519dbe11b7fd62f5/token-controllers/runs/OUSG.txt), four test keys replace the code, take a holder's 336,339 OUSG and write new ones; Ondo pays the customer. Three are refused.

## Reviewer notes

### Mechanism

The Safe owns the ProxyAdmin 0xba80aa44, which alone can change OUSG's code. The forged owners sign one order that puts their own code in OUSG's place. That code keeps OUSG working and adds two functions only the attacker can call: one writes new tokens to any account, the other moves any holder's tokens.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0xaed4caf2e535d964165b4392342f71bac77e8367: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the Safe holds: nothing the tool prices.
- No market buys OUSG: the one Uniswap pool that lists it against a large token is as good as empty.
- Ceiling: all 944,073 OUSG in existence are within reach, and new ones without limit. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: six of the seven owners have sent transactions.
- With one more forged key, that of a customer registered with Ondo such as 0xadf5e32e (customer, customer-sent), Ondo's instant manager 0x93358db7 paid 8,499,344 USDC for new OUSG in the run. This Safe's own keys are not enough for that, so it is not in `value.usd`.
- The same seven owners run USDY's Safe, gnosissafe-1a694a09 (usdy-safe), also with four of seven: four forged keys open both.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
