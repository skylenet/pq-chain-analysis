---
id: gnosissafe-90423cbd-admin-owner-keys
format: 2
title: "Three forged keys can mint ARKM without limit"
status: candidate
severity: MEDIUM
justification: "Three forged keys mint ARKM at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x90423cbde95cbc6fa30860b22ef5dd0181283914#code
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
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  fn: "getOwners()(address[])"
  is: ["0x0f88f530cb30409b93e242ff1e0b43990887df1c", "0xf8a67bd9cb4f8fcca9bc1cb374b2fe3c8a63d379", "0x654f2c6489a3a68a5a43f1ff746d9b6026d06a33", "0xbf14c16924e966d83f3b59fd93c5fa5a1443329a"]
  says: "the four owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x0f88f530cb30409b93e242ff1e0b43990887df1c"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x0f88f530cb30409b93e242ff1e0b43990887df1c"
  min: 89
  says: "this key has sent 89 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0xf8a67bd9cb4f8fcca9bc1cb374b2fe3c8a63d379"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0xf8a67bd9cb4f8fcca9bc1cb374b2fe3c8a63d379"
  min: 32
  says: "this key has sent 32 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x654f2c6489a3a68a5a43f1ff746d9b6026d06a33"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x654f2c6489a3a68a5a43f1ff746d9b6026d06a33"
  min: 66
  says: "this key has sent 66 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0xbf14c16924e966d83f3b59fd93c5fa5a1443329a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0xbf14c16924e966d83f3b59fd93c5fa5a1443329a"
  min: 55
  says: "this key has sent 55 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  fn: "nonce()(uint256)"
  is: 63
  says: "the Safe has run 63 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000f88f530cb30409b93e242ff1e0b43990887df1c000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000f88f530cb30409b93e242ff1e0b43990887df1c000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x6e2a43be0b1d33b726f0ca3b8de60b3482b8b050"
  fn: "symbol()(string)"
  is: "ARKM"
  says: "the token is ARKM"
  for: [what, notes]
- id: token-name
  call: "0x6e2a43be0b1d33b726f0ca3b8de60b3482b8b050"
  fn: "name()(string)"
  is: "Arkham"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x6e2a43be0b1d33b726f0ca3b8de60b3482b8b050"
  fn: "totalSupply()(uint256)"
  is: 1000000000000000000000000000
  says: "1,000,000,000 ARKM exist"
  for: [what, notes]
- id: owner-t
  call: "0x6e2a43be0b1d33b726f0ca3b8de60b3482b8b050"
  fn: "owner()(address)"
  is: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  says: "this Safe owns ARKM, and the owner mints"
  for: [what, evidence-2, justification, notes]
- id: mint
  call: "0x6e2a43be0b1d33b726f0ca3b8de60b3482b8b050"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  is: "0x"
  says: "called by this Safe, ARKM mints a token to a stranger"
  for: [what, evidence-2, justification, notes]
- id: mint-other
  call: "0x6e2a43be0b1d33b726f0ca3b8de60b3482b8b050"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  data: "0x6a7612020000000000000000000000006e2a43be0b1d33b726f0ca3b8de60b3482b8b0500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c396782a8b5a392defd4ca6773310dfe0cb076583fe04caff3f6ff7cf3c723ad0b6f70db5fa12740ba22bdcb5485fbc90ef303b62c1632e93bf9e781aa5bd662c41b0a6bf02e07b613e90bb148877b699c50f099c4f38e4572f7c9296a93b8ae7b223a71a47c7e18d34a803142300b7183c8c634e900cff17828763019a914144b511b781d97ea4b4f468f26d156e0d66193f4fac748f78ef923baa1b5ae7e9777b42025526740d225b16f6d143626b636b0daad2af2cfe611de36572c8772ac7a23291c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x90423cbde95cbc6fa30860b22ef5dd0181283914":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order mints ARKM to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  data: "0x6a7612020000000000000000000000006e2a43be0b1d33b726f0ca3b8de60b3482b8b0500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c396782a8b5a392defd4ca6773310dfe0cb076583fe04caff3f6ff7cf3c723ad0b6f70db5fa12740ba22bdcb5485fbc90ef303b62c1632e93bf9e781aa5bd662c41b0a6bf02e07b613e90bb148877b699c50f099c4f38e4572f7c9296a93b8ae7b223a71a47c7e18d34a803142300b7183c8c634e900cff17828763019a914144b511b781d97ea4b4f468f26d156e0d66193f4fac748f78ef923baa1b5ae7e9777b42025526740d225b16f6d143626b636b0daad2af2cfe611de36572c8772ac7a23291c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x90423cbde95cbc6fa30860b22ef5dd0181283914"
  data: "0x6a7612020000000000000000000000006e2a43be0b1d33b726f0ca3b8de60b3482b8b0500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c396782a8b5a392defd4ca6773310dfe0cb076583fe04caff3f6ff7cf3c723ad0b6f70db5fa12740ba22bdcb5485fbc90ef303b62c1632e93bf9e781aa5bd662c41b0a6bf02e07b613e90bb148877b699c50f099c4f38e4572f7c9296a93b8ae7b223a71a47c7e18d34a803142300b7183c8c634e900cff17828763019a914144b511b781d97ea4b4f468f26d156e0d66193f4fac748f78ef923baa1b5ae7e9777b42025526740d225b16f6d143626b636b0daad2af2cfe611de36572c8772ac7a23291c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x90423cbde95cbc6fa30860b22ef5dd0181283914":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/ARKM.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/TenB.t.sol"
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

This Safe may mint ARKM, the token of Arkham. It obeys three of its four ECDSA keys. A quantum attacker who derives three mints without limit, at once, at every holder's expense. Few trade on Ethereum: market sales bring about $2,400.

## Evidence

- [This Safe](https://etherscan.io/address/0x90423cbde95cbc6fa30860b22ef5dd0181283914#readProxyContract) needs three of its four owners, all plain ECDSA keys without code.
- [ARKM](https://etherscan.io/address/0x6e2a43be0b1d33b726f0ca3b8de60b3482b8b050#readProxyContract) names this Safe as its owner, who mints.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/ARKM.txt), three test keys mint 10.0 trillion ARKM and sell them in the pools. Two are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order to mint. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0x90423cbde95cbc6fa30860b22ef5dd0181283914: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the Safe holds: nothing the tool prices.
- Market sales, not counted in `value.usd`: new ARKM sold in the exchange pools pay 320.92 USDC, 27.80 USDT, 1.30 ETH, 0.06 WETH in the run. Every Uniswap pool of ARKM against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take ARKM were not run.
- Ceiling: new ARKM have no limit beside the 1,000,000,000 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: all four owners have sent transactions.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
