---
id: gnosissafe-c9da980f-admin-owner-keys
format: 2
title: "Three forged keys can mint uniBTC without limit and replace its code"
status: candidate
severity: MEDIUM
justification: "Three forged keys mint uniBTC at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 488
  whose: users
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
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  fn: "getOwners()(address[])"
  is: ["0x3ef94316b19e3bbe00f3363e76ca445c065d31dc", "0xbed4c1c8d266e9b5841f7f0409d936e2fe58ee68", "0x720c505aa281e6b41c2f3f5c82afd6a518bbcfe1", "0x9582fb0bde9cb910bc14c1f45ae9a34e7e67791c", "0x47a1eb4b3e2f3294599aaa4cc4452f1faba8c019"]
  says: "the five owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x3ef94316b19e3bbe00f3363e76ca445c065d31dc"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0xbed4c1c8d266e9b5841f7f0409d936e2fe58ee68"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0xbed4c1c8d266e9b5841f7f0409d936e2fe58ee68"
  min: 13
  says: "this key has sent 13 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x720c505aa281e6b41c2f3f5c82afd6a518bbcfe1"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x720c505aa281e6b41c2f3f5c82afd6a518bbcfe1"
  min: 7
  says: "this key has sent 7 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0x9582fb0bde9cb910bc14c1f45ae9a34e7e67791c"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0x9582fb0bde9cb910bc14c1f45ae9a34e7e67791c"
  min: 23
  says: "this key has sent 23 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x47a1eb4b3e2f3294599aaa4cc4452f1faba8c019"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: nonce
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  fn: "nonce()(uint256)"
  is: 114
  says: "the Safe has run 114 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000003ef94316b19e3bbe00f3363e76ca445c065d31dc000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000003ef94316b19e3bbe00f3363e76ca445c065d31dc000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  fn: "symbol()(string)"
  is: "uniBTC"
  says: "the token is uniBTC"
  for: [what, notes]
- id: token-name
  call: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  fn: "name()(string)"
  is: "uniBTC"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  fn: "totalSupply()(uint256)"
  is: 133331119552
  says: "1,333 uniBTC exist"
  for: [what, notes]
- id: admin
  call: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000000", "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"]
  is: true
  says: "this Safe is an admin of uniBTC"
  for: [what, evidence-2, justification, notes]
- id: role-admin
  call: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  fn: "getRoleAdmin(bytes32)(bytes32)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6"]
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: "and that admin names its minters"
  for: [what, evidence-2, notes]
- id: name
  call: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  is: "0x"
  says: "called by this Safe, uniBTC takes a stranger as a minter"
  for: [what, evidence-2, justification, notes]
- id: name-other
  call: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  data: "0x6a761202000000000000000000000000004e9c3ef86bc1ca1f0bb5c7662861ee933505680000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3eee5a3e91b6619f178a880867a64ec64babb47bd22f091e42353f6b0dadd018d6b9fe436a0a69b617d9bfd535b806e5958ce9156bbfbb298169a9df34fa1eac31c571ba34f46f38e14305b4938e671af43e13acdd10f9028dbe1e5be36de8101c544206eb2f45918f8c6bd1c5d93e8519aa6a151a3aa2a387eeab956c311fc46d31c280e7f5033c3c94b4858ce56747fb748e87e1616e1c02fff9dfa64b9600b205665423517b5fa1ce4441e597d4cf54e874a22f41f2c14dde4de918ef9dfb19ddf1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order makes a stranger a minter of uniBTC"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  data: "0x6a761202000000000000000000000000004e9c3ef86bc1ca1f0bb5c7662861ee933505680000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3eee5a3e91b6619f178a880867a64ec64babb47bd22f091e42353f6b0dadd018d6b9fe436a0a69b617d9bfd535b806e5958ce9156bbfbb298169a9df34fa1eac31c571ba34f46f38e14305b4938e671af43e13acdd10f9028dbe1e5be36de8101c544206eb2f45918f8c6bd1c5d93e8519aa6a151a3aa2a387eeab956c311fc46d31c280e7f5033c3c94b4858ce56747fb748e87e1616e1c02fff9dfa64b9600b205665423517b5fa1ce4441e597d4cf54e874a22f41f2c14dde4de918ef9dfb19ddf1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  data: "0x6a761202000000000000000000000000004e9c3ef86bc1ca1f0bb5c7662861ee933505680000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3eee5a3e91b6619f178a880867a64ec64babb47bd22f091e42353f6b0dadd018d6b9fe436a0a69b617d9bfd535b806e5958ce9156bbfbb298169a9df34fa1eac31c571ba34f46f38e14305b4938e671af43e13acdd10f9028dbe1e5be36de8101c544206eb2f45918f8c6bd1c5d93e8519aa6a151a3aa2a387eeab956c311fc46d31c280e7f5033c3c94b4858ce56747fb748e87e1616e1c02fff9dfa64b9600b205665423517b5fa1ce4441e597d4cf54e874a22f41f2c14dde4de918ef9dfb19ddf1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: pa-owner
  call: "0x029e4fbdaa31de075dd74b2238222a08233978f6"
  fn: "owner()(address)"
  is: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  says: "this Safe owns the contract that replaces uniBTC's code"
  for: [what, evidence-2, justification, notes]
- id: pa-slot
  storage: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x000000000000000000000000029e4fbdaa31de075dd74b2238222a08233978f6"
  says: "and uniBTC names that contract as its admin"
  for: [what, evidence-2, justification, notes]
- id: upgrade
  call: "0x029e4fbdaa31de075dd74b2238222a08233978f6"
  data: "0x99a88ec4000000000000000000000000004e9c3ef86bc1ca1f0bb5c7662861ee93350568000000000000000000000000e0e6a124d500be28bbdc47e6123e68b23b039cad"
  from: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  is: "0x"
  says: "called by this Safe, it accepts an order to set uniBTC's code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other
  call: "0x029e4fbdaa31de075dd74b2238222a08233978f6"
  data: "0x99a88ec4000000000000000000000000004e9c3ef86bc1ca1f0bb5c7662861ee93350568000000000000000000000000e0e6a124d500be28bbdc47e6123e68b23b039cad"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: vault
  call: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0x047d41f2544b7f63a8e991af2068a363d210d6da"]
  is: true
  says: "Bedrock's deposit vault is a minter too"
  for: [notes]
- id: pool
  call: "0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0x1689c22ed5435e49071cfc208d1ac6f2a2274490"]
  is: true
  says: "so is Chainlink's bridge pool for uniBTC"
  for: [notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/uniBTC.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/TenB.t.sol"
  says: "the test that made it"
  for: [notes]
- id: paid-in
  tx: "0x4389bb16e89904445506c89fc2c732c116dec79b84efbe646f34897d285cb77e"
  to: "0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3"
  ok: true
  says: "Bedrock's deposit vault sends WBTC to this Safe"
  for: [whose, notes]
sources:
- who: "parithosh:01a257b2-46d3, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: [burnminttokenpool-1689c22e-ccip-commit-signers]
---

## What happens

This Safe names who may mint uniBTC, Bedrock's bitcoin token. It obeys three of its five ECDSA keys. A quantum attacker who derives three mints without limit, at once, at every holder's expense; market sales bring about $255,000.

## Evidence

- [This Safe](https://etherscan.io/address/0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3#readProxyContract) needs three of its five owners, all plain ECDSA keys without code.
- [uniBTC](https://etherscan.io/address/0x004e9c3ef86bc1ca1f0bb5c7662861ee93350568#readProxyContract) has this Safe as an admin, who names its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/uniBTC.txt), three test keys name a minter, who mints 13.3 million uniBTC and sells them in the pools. Two are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order that makes the attacker a minter, who then mints. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0xc9da980ffabbe2bbe15d4734fdae5761b86b5fc3: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 1 priced token = $488
- `value.usd` is what the Safe holds: $488.
- Market sales, not counted in `value.usd`: new uniBTC sold in the exchange pools pay 18.75 USDC, 5.30 WBTC in the run. Every Uniswap pool of uniBTC against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take uniBTC were not run.
- Ceiling: new uniBTC have no limit beside the 1,333 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: three of the five owners have sent transactions, and three are enough.
- The Safe also owns the contract that replaces uniBTC's code (pa-owner, upgrade), so the same keys could take any holder's tokens. That part was simulated only up to the change of code.
- Other minters: Bedrock's vault 0x047d41f2, which mints against deposits, and Chainlink's bridge pool, on burnminttokenpool-1689c22e-ccip-commit-signers (vault, pool).
- Whether Bedrock would pay bitcoin for new uniBTC was not run.
- Who paid in: 0.01 WBTC is left of 395.7 that Bedrock's vault 0x047d41f2 sent, where users deposit bitcoin for uniBTC (paid-in). So `whose` is users.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
