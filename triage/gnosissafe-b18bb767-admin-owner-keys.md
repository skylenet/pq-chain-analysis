---
id: gnosissafe-b18bb767-admin-owner-keys
format: 2
title: "Three forged keys can mint STRK on Ethereum without limit"
status: candidate
severity: MEDIUM
justification: "Three forged keys name a minter of STRK at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xb18bb767638bca324d158b7c7189e1a28aeb9eb4#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 18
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
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  fn: "getOwners()(address[])"
  is: ["0x8e814672f5c559b15af2975fbf6fab819a4b7dd5", "0x804d60cb1ade94511f7915a2062948685ca8c81f", "0xadb26e60fa6e326b9ee444d886b4b62ec7fa38fc", "0x955b978f3ee7818da71fa25c676062e6bc462fec", "0x64f4396bb0669c72858cc50c779b48eb25f45770", "0x59232ac80e6d403b6381393e52f4665eca328558"]
  says: "the six owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x8e814672f5c559b15af2975fbf6fab819a4b7dd5"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x804d60cb1ade94511f7915a2062948685ca8c81f"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x804d60cb1ade94511f7915a2062948685ca8c81f"
  min: 5
  says: "this key has sent 5 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0xadb26e60fa6e326b9ee444d886b4b62ec7fa38fc"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0xadb26e60fa6e326b9ee444d886b4b62ec7fa38fc"
  min: 3
  says: "this key has sent 3 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0x955b978f3ee7818da71fa25c676062e6bc462fec"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5
  code: "0x64f4396bb0669c72858cc50c779b48eb25f45770"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x64f4396bb0669c72858cc50c779b48eb25f45770"
  min: 16
  says: "this key has sent 16 transactions, so its public key is known"
  for: [what, notes]
- id: owner-6
  code: "0x59232ac80e6d403b6381393e52f4665eca328558"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-6-sent
  nonce: "0x59232ac80e6d403b6381393e52f4665eca328558"
  min: 198
  says: "this key has sent 198 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  fn: "nonce()(uint256)"
  is: 9
  says: "the Safe has run 9 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000008e814672f5c559b15af2975fbf6fab819a4b7dd5000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000008e814672f5c559b15af2975fbf6fab819a4b7dd5000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  fn: "symbol()(string)"
  is: "STRK"
  says: "the token is STRK"
  for: [what, notes]
- id: token-name
  call: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  fn: "name()(string)"
  is: "StarkNet Token"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  fn: "totalSupply()(uint256)"
  is: 10211900000000000000000000000
  says: "10,211,900,000 STRK exist"
  for: [what, notes]
- id: admin
  call: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000000", "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"]
  is: true
  says: "this Safe is an admin of STRK"
  for: [what, evidence-2, justification, notes]
- id: role-admin
  call: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  fn: "getRoleAdmin(bytes32)(bytes32)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6"]
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: "and that admin names STRK's minters"
  for: [what, evidence-2, notes]
- id: name
  call: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  is: "0x"
  says: "called by this Safe, STRK takes a stranger as a minter"
  for: [what, evidence-2, justification, notes]
- id: name-other
  call: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  data: "0x6a761202000000000000000000000000ca14007eff0db1f8135f4c25b34de49ab0d427660000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c32e239a8e110c088b919ad34329b1ac9ff46f37856b5722faf050f714714c1d2431ead568f23abf915958c9c9cfc4dc88ea1bdea99f4030317b303e2f8abf27831c235e327f24a1ab923f09aa6942d6e977d5ec4da7fb16b681794eb6d9728d6ede3a5f5f2c939ca772b4e54fc86ccda885000e945e5d474c7921405d5f65cf86821c0d53d1e76a4c8cb3f2c7f779f106d63360e25789e64fce77eab670a78d760b32655fb906619a29752459a8c5790e0abacda72755ed4b662fcb84ab239dfe2a0f1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order makes a stranger a minter of STRK"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  data: "0x6a761202000000000000000000000000ca14007eff0db1f8135f4c25b34de49ab0d427660000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c32e239a8e110c088b919ad34329b1ac9ff46f37856b5722faf050f714714c1d2431ead568f23abf915958c9c9cfc4dc88ea1bdea99f4030317b303e2f8abf27831c235e327f24a1ab923f09aa6942d6e977d5ec4da7fb16b681794eb6d9728d6ede3a5f5f2c939ca772b4e54fc86ccda885000e945e5d474c7921405d5f65cf86821c0d53d1e76a4c8cb3f2c7f779f106d63360e25789e64fce77eab670a78d760b32655fb906619a29752459a8c5790e0abacda72755ed4b662fcb84ab239dfe2a0f1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  data: "0x6a761202000000000000000000000000ca14007eff0db1f8135f4c25b34de49ab0d427660000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c32e239a8e110c088b919ad34329b1ac9ff46f37856b5722faf050f714714c1d2431ead568f23abf915958c9c9cfc4dc88ea1bdea99f4030317b303e2f8abf27831c235e327f24a1ab923f09aa6942d6e977d5ec4da7fb16b681794eb6d9728d6ede3a5f5f2c939ca772b4e54fc86ccda885000e945e5d474c7921405d5f65cf86821c0d53d1e76a4c8cb3f2c7f779f106d63360e25789e64fce77eab670a78d760b32655fb906619a29752459a8c5790e0abacda72755ed4b662fcb84ab239dfe2a0f1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/STRK.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/Seven.t.sol"
  says: "the test that made it"
  for: [notes]
- id: other-minter
  call: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0xca14076a3cec95448bad179cc19b351a4204b88b"]
  is: true
  says: "the contract 0xca14076a is a minter too"
  for: [notes]
- id: other-minter-code
  code: "0xca14076a3cec95448bad179cc19b351a4204b88b"
  is: contract
  says: "it is a contract"
  for: [notes]
- id: bridge
  call: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  fn: "balanceOf(address)(uint256)"
  args: ["0xce5485cfb26914c5dce00b9baf0580364dafc7a4"]
  is: 4439305606380312243664281277
  says: "4,439,305,606 STRK are in the contract 0xce5485cf"
  for: [notes]
- id: no-cap
  source: "0xca14007eff0db1f8135f4c25b34de49ab0d42766"
  file: StarkNetToken.sol
  lines: [32, 33]
  has: "_mint(account, amount);"
  says: "a minter mints any amount: the code has no cap"
  for: [what, notes]
- id: paid-in
  tx: "0xb1a87ba42bd29eb0a4c8fc7616f66b1935aa557b9d81547ddb5354324b52e1e7"
  to: "0xb18bb767638bca324d158b7c7189e1a28aeb9eb4"
  ok: true
  says: "0x5751a831 pays 0.01 ETH into this Safe"
  for: [whose, notes]
- id: funds-creator
  tx: "0x649f740a81e7e82001fbd04a8ccc7296ec211ebf70991fcf182b5b49a99c9b89"
  to: "0x59232ac80e6d403b6381393e52f4665eca328558"
  ok: true
  says: "the same account funds the creator of this Safe"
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

This Safe names who may mint STRK, Starknet's token, on Ethereum. It obeys three of its six ECDSA keys. A quantum attacker who derives three names itself and mints without limit, at every holder's expense. Selling new STRK in the exchange pools brings about $83,000.

## Evidence

- [This Safe](https://etherscan.io/address/0xb18bb767638bca324d158b7c7189e1a28aeb9eb4#readProxyContract) needs three of its six owners, all plain ECDSA keys without code.
- [STRK](https://etherscan.io/address/0xca14007eff0db1f8135f4c25b34de49ab0d42766#readContract) has this Safe as an admin, who names its minters; the code sets no cap.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/STRK.txt), three test keys name a minter, who mints 10 trillion STRK and sells them in the pools. Two are refused.

## Reviewer notes

### Mechanism

The Safe holds STRK's admin role, which hands out the role of minter. The forged owners sign one order that gives it to the attacker, who then calls mint for any amount. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0xb18bb767638bca324d158b7c7189e1a28aeb9eb4: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.01 ETH + 0 priced tokens = $18
- `value.usd` is what the Safe holds: $18.
- Market sales, not counted in `value.usd`: new STRK sold in the exchange pools pay 22,922 USDC, 39.02 WETH, 37.80 USDT, 0.12 ETH in the run. Every Uniswap pool of STRK against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take STRK were not run.
- Ceiling: the token has no cap, so new STRK have no limit beside the 10,211,900,000 that exist. Nobody's own STRK can be moved this way.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: four of the six owners have sent transactions.
- One more minter exists, the contract 0xca14076a, which its source names MintManager (other-minter). Who can make it mint was not read.
- The contract 0xce5485cf, a deposit of Starknet's bridge, holds 4.44 billion STRK (bridge). Whether new STRK sent through it can be sold on Starknet was not run.
- Who paid in: gas money from 0x5751a831, which also funds the account that created this Safe (paid-in, funds-creator), and from 0x927e868f. `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
