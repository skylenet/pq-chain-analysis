---
id: gnosissafe-8400ac23-admin-owner-keys
format: 2
title: "Three forged keys can mint FET without limit"
status: candidate
severity: MEDIUM
justification: "Three forged keys mint FET at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x8400ac235ed4f139a3e05670a9a3c724e448129b#code
  proxy_of: "0x34cfac646f301356faa8b21e94227e3583fe3f5f"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 30676
  whose: mixed
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes,bytes)."
evidence_level: executed
checks:
- id: exec
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 797
  - 800
  has: checkSignatures(txHash, txHashData, signatures, true);
  says: execTransaction checks the owners' signatures before executing the call
  for: [what, justification]
- id: ecdsa
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 911
  has: currentOwner = ecrecover(dataHash, v, r, s);
  says: an owner's approval is recovered with ECDSA
  for: [what, evidence-1, justification]
- id: ecdsa-prefixed
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 908
  has: currentOwner = ecrecover(keccak256(abi.encodePacked(
  says: an eth_sign approval is also recovered with ECDSA
  for: [evidence-1, notes]
- id: owner-match
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 913
  - 916
  has: currentOwner > lastOwner && owners[currentOwner] != address(0)
  says: each recovered address must be a distinct owner
  for: [what, evidence-1, justification]
- id: legacy-magic
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 583
  has: EIP1271_MAGIC_VALUE = 0x20c13b0b;
  says: a contract owner must answer the legacy ERC-1271 magic value 0x20c13b0b
  for: [action, notes]
- id: legacy-bytes
  bytecode: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  has: 20c13b0b
  says: the singleton's code holds the legacy isValidSignature(bytes,bytes) selector and magic value
  for: [action, notes]
- id: no-final
  selector: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  fn: isValidSignature(bytes32,bytes)
  absent: true
  says: the singleton's code never uses the final ERC-1271 selector 0x1626ba7e
  for: [action, notes]
- id: approve
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 950
  - 954
  has: approvedHashes[msg.sender][hashToApprove] = 1;
  says: an owner can approve a transaction hash by calling approveHash from its own account
  for: [notes]
- id: erc1271
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 895
  has: ISignatureValidator(currentOwner).isValidSignature(data, contractSignature) == EIP1271_MAGIC_VALUE
  says: a contract owner's approval is asked through ERC-1271
  for: [action, justification, notes]
- id: swap
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 392
  - 408
  has: owners[prevOwner] = newOwner;
  says: swapOwner replaces an owner with a new address
  for: [action, justification]
- id: self-only
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 392
  - 394
  has: authorized
  says: swapOwner carries the authorized modifier
  for: [action, justification]
- id: authorized
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 7
  has: require(msg.sender == address(this)
  says: the authorized modifier admits only the Safe itself, so a transaction the owners approve
  for: [action, justification]
- id: threshold
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  fn: "getOwners()(address[])"
  is: ["0x7940ac8a6493e8dcc4cdfa0f30a0db77c2399f40", "0x89bf53b2181f210abd26b0b2b16b686f23d8da85", "0x67c4d598b7993510869f4d90f195ff4ec5784d12", "0xf3e846d0cbe2234009791034b6d73962fda8eba3", "0x56ff9e062cbc7a83e8aa2d81f6c3cb534c6c554e"]
  says: "the five owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x7940ac8a6493e8dcc4cdfa0f30a0db77c2399f40"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x7940ac8a6493e8dcc4cdfa0f30a0db77c2399f40"
  min: 48
  says: "this key has sent 48 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0x89bf53b2181f210abd26b0b2b16b686f23d8da85"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x89bf53b2181f210abd26b0b2b16b686f23d8da85"
  min: 54
  says: "this key has sent 54 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x67c4d598b7993510869f4d90f195ff4ec5784d12"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x67c4d598b7993510869f4d90f195ff4ec5784d12"
  min: 71
  says: "this key has sent 71 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0xf3e846d0cbe2234009791034b6d73962fda8eba3"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0xf3e846d0cbe2234009791034b6d73962fda8eba3"
  min: 69
  says: "this key has sent 69 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x56ff9e062cbc7a83e8aa2d81f6c3cb534c6c554e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x56ff9e062cbc7a83e8aa2d81f6c3cb534c6c554e"
  min: 29
  says: "this key has sent 29 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  fn: "nonce()(uint256)"
  is: 135
  says: "the Safe has run 135 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  fn: "VERSION()(string)"
  is: "1.1.1"
  says: "the Safe runs version 1.1.1"
  for: [notes]
- id: singleton
  storage: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  slot: "0x0"
  is: "0x00000000000000000000000034cfac646f301356faa8b21e94227e3583fe3f5f"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000007940ac8a6493e8dcc4cdfa0f30a0db77c2399f40000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000007940ac8a6493e8dcc4cdfa0f30a0db77c2399f40000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xaea46a60368a7bd060eec7df8cba43b7ef41ad85"
  fn: "symbol()(string)"
  is: "FET"
  says: "the token is FET"
  for: [what, notes]
- id: token-name
  call: "0xaea46a60368a7bd060eec7df8cba43b7ef41ad85"
  fn: "name()(string)"
  is: "Fetch"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xaea46a60368a7bd060eec7df8cba43b7ef41ad85"
  fn: "totalSupply()(uint256)"
  is: 2714384546671999999999656122
  says: "2,714,384,546 FET exist"
  for: [what, notes]
- id: minter
  call: "0xaea46a60368a7bd060eec7df8cba43b7ef41ad85"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0x8400ac235ed4f139a3e05670a9a3c724e448129b"]
  is: true
  says: "this Safe is a minter of FET"
  for: [what, evidence-2, justification, notes]
- id: mint
  call: "0xaea46a60368a7bd060eec7df8cba43b7ef41ad85"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  is: "0x"
  says: "called by this Safe, FET mints a token to a stranger"
  for: [what, evidence-2, justification, notes]
- id: mint-other
  call: "0xaea46a60368a7bd060eec7df8cba43b7ef41ad85"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  data: "0x6a761202000000000000000000000000aea46a60368a7bd060eec7df8cba43b7ef41ad850000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c371ca2b321f8cdd79d98145c88526317cde2b5dc4dc549af02bacf58adb849e69110eb796d187cf93f0041371766420d261064f8d9f899a78e74c940667128f731c008db0c17ef916c96d270e4c244d5da1c5600b772f8b52be2dee40eb86d0aa5f1adec4a7f1b0862f2fbd4d0b52500525a29404d7867fa9420bcb1cfa6d5427271c244f6afab0a5edc106040552ec50bacb87f22f52a9858f723e09d03e89e02e591acb1c7b79c67c8feec0cce5806600958bc916bc44d3d5d41ac6f17b7bed61451b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x8400ac235ed4f139a3e05670a9a3c724e448129b":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order mints FET to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  data: "0x6a761202000000000000000000000000aea46a60368a7bd060eec7df8cba43b7ef41ad850000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c371ca2b321f8cdd79d98145c88526317cde2b5dc4dc549af02bacf58adb849e69110eb796d187cf93f0041371766420d261064f8d9f899a78e74c940667128f731c008db0c17ef916c96d270e4c244d5da1c5600b772f8b52be2dee40eb86d0aa5f1adec4a7f1b0862f2fbd4d0b52500525a29404d7867fa9420bcb1cfa6d5427271c244f6afab0a5edc106040552ec50bacb87f22f52a9858f723e09d03e89e02e591acb1c7b79c67c8feec0cce5806600958bc916bc44d3d5d41ac6f17b7bed61451b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  data: "0x6a761202000000000000000000000000aea46a60368a7bd060eec7df8cba43b7ef41ad850000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c371ca2b321f8cdd79d98145c88526317cde2b5dc4dc549af02bacf58adb849e69110eb796d187cf93f0041371766420d261064f8d9f899a78e74c940667128f731c008db0c17ef916c96d270e4c244d5da1c5600b772f8b52be2dee40eb86d0aa5f1adec4a7f1b0862f2fbd4d0b52500525a29404d7867fa9420bcb1cfa6d5427271c244f6afab0a5edc106040552ec50bacb87f22f52a9858f723e09d03e89e02e591acb1c7b79c67c8feec0cce5806600958bc916bc44d3d5d41ac6f17b7bed61451b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x8400ac235ed4f139a3e05670a9a3c724e448129b":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/FET.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/TenA.t.sol"
  says: "the test that made it"
  for: [notes]
- id: owner-paid
  tx: "0x76fee2dbec57f1fde3ad20c63d0f4661da3e8d8ce24cd0885844ac0766d66d85"
  to: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  ok: true
  says: "an owner pays 0.111 ETH into this Safe"
  for: [whose, notes]
- id: creator-paid
  tx: "0x2dad9f350706d79a3873d3509d164f0d34a496868850c5cc1ca2cd5cf62f7bbf"
  to: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  ok: true
  says: "the account that created FET pays 1.78 ETH in"
  for: [whose, notes]
- id: creator-funded
  tx: "0x64bc274666f82adb949f945b4d951118dc6ebd01f855d769871d6a81791fdaf5"
  to: "0xa47c0bd4874f788ee9831bd1c8d1e8d439be7ac5"
  ok: true
  says: "an owner had sent that account its first 2 ETH"
  for: [whose, notes]
- id: other-paid
  tx: "0xec8ece462d736f645296f19cb4b48f2fd195e0719884a5803b95e3c05d6abe1c"
  to: "0x8400ac235ed4f139a3e05670a9a3c724e448129b"
  ok: true
  says: "0xa1d8d972, tied to no owner, pays 20 ETH in"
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

This Safe may mint FET, the token of Fetch.ai. It obeys three of its five ECDSA keys. A quantum attacker who derives three mints without limit, at once, at every holder's expense; market sales bring about $7,600.

## Evidence

- [This Safe](https://etherscan.io/address/0x8400ac235ed4f139a3e05670a9a3c724e448129b#readProxyContract) needs three of its five owners, all plain ECDSA keys without code.
- [FET](https://etherscan.io/address/0xaea46a60368a7bd060eec7df8cba43b7ef41ad85#readContract) counts this Safe among its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/FET.txt), three test keys mint 27.1 trillion FET and sell them in the pools. Two are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order to mint. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 170 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x34cfac646f301356faa8b21e94227e3583fe3f5f
- Sourcify for 0x8400ac235ed4f139a3e05670a9a3c724e448129b: verified, name Proxy
- Sourcify for 0x34cfac646f301356faa8b21e94227e3583fe3f5f: verified, name GnosisSafe
- value at block 26,740,000: 15.79 ETH + 3 priced tokens = $30,676
- `value.usd` is what the Safe holds: $30,676.
- Market sales, not counted in `value.usd`: new FET sold in the exchange pools pay 22.83 USDT, 3.11 WETH, 1.79 ETH in the run. Every Uniswap pool of FET against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take FET were not run.
- Ceiling: new FET have no limit beside the 2,714,384,546 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: all five owners have sent transactions.
- The Safe is also the only admin of FET, so it can name other minters. An index of role events shows no other minter.
- Who paid in: an owner (owner-paid), the account that created FET, which that owner had funded (creator-paid, creator-funded), and 20 ETH and 4,500 USDT from 0xa1d8d972, whose owner nothing shows (other-paid). So `whose` is mixed.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
