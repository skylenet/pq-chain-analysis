---
id: gnosissafe-5754e3ef-admin-owner-keys
format: 2
title: "Three forged keys can mint all RED left under its cap"
status: candidate
severity: MEDIUM
justification: "Three forged keys mint RED up to its cap; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397#code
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
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  fn: "getOwners()(address[])"
  is: ["0x14c4e33fce3c507433d74b482679b6cb79b86974", "0xfa58c20f839549f9c06081b0b7b0be38cec45b83", "0x8b914a22dcc8fac8273f4f55c7c74b1601802c4e", "0xf121711f3b3738e88d3e4358adac10ca19f79ec3", "0x6f94c9e27e79fe1ee178407a2efbc4fbdaea185b"]
  says: "the five owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x14c4e33fce3c507433d74b482679b6cb79b86974"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x14c4e33fce3c507433d74b482679b6cb79b86974"
  min: 7
  says: "this key has sent 7 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0xfa58c20f839549f9c06081b0b7b0be38cec45b83"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3
  code: "0x8b914a22dcc8fac8273f4f55c7c74b1601802c4e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x8b914a22dcc8fac8273f4f55c7c74b1601802c4e"
  min: 5
  says: "this key has sent 5 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0xf121711f3b3738e88d3e4358adac10ca19f79ec3"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0xf121711f3b3738e88d3e4358adac10ca19f79ec3"
  min: 6
  says: "this key has sent 6 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x6f94c9e27e79fe1ee178407a2efbc4fbdaea185b"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x6f94c9e27e79fe1ee178407a2efbc4fbdaea185b"
  min: 6
  says: "this key has sent 6 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  fn: "nonce()(uint256)"
  is: 23
  says: "the Safe has run 23 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000014c4e33fce3c507433d74b482679b6cb79b86974000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000014c4e33fce3c507433d74b482679b6cb79b86974000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xc43c6bfeda065fe2c4c11765bf838789bd0bb5de"
  fn: "symbol()(string)"
  is: "RED"
  says: "the token is RED"
  for: [what, notes]
- id: token-name
  call: "0xc43c6bfeda065fe2c4c11765bf838789bd0bb5de"
  fn: "name()(string)"
  is: "Redstone"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xc43c6bfeda065fe2c4c11765bf838789bd0bb5de"
  fn: "totalSupply()(uint256)"
  is: 597000000000000000000000000
  says: "597,000,000 RED exist"
  for: [what, notes]
- id: minter
  call: "0xc43c6bfeda065fe2c4c11765bf838789bd0bb5de"
  fn: "minter()(address)"
  is: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  says: "this Safe is the only minter of RED"
  for: [what, evidence-2, justification, notes]
- id: mint
  call: "0xc43c6bfeda065fe2c4c11765bf838789bd0bb5de"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  is: "0x"
  says: "called by this Safe, RED mints a token to a stranger"
  for: [what, evidence-2, justification, notes]
- id: mint-other
  call: "0xc43c6bfeda065fe2c4c11765bf838789bd0bb5de"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  data: "0x6a761202000000000000000000000000c43c6bfeda065fe2c4c11765bf838789bd0bb5de0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3eff30b793457dbeddb9ef16b22d184520d0e8bb5618152419dc9084eff360d890d6cbb1e76cf3827ebd7aaea7d6c49d080fb8bab4688d69b6f586bccfa1bee851c3d3ecb3176c25b8767e8c3efe825491e05f3743dddba62deebcdcaba0b3e63a37fbed330e2e902f4f1461c1f6b0f5fac3d1f5527ebee1f9c64443d1559442c251c677485febb93a4a5c400a190e39492a59c4fb4331ec5274ea252fd8fe4c4864b7ac56918adf5cc67dd9d88c882176d974cda0472dfd8cd5b6ae7ec18b763d4521b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order mints RED to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  data: "0x6a761202000000000000000000000000c43c6bfeda065fe2c4c11765bf838789bd0bb5de0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3eff30b793457dbeddb9ef16b22d184520d0e8bb5618152419dc9084eff360d890d6cbb1e76cf3827ebd7aaea7d6c49d080fb8bab4688d69b6f586bccfa1bee851c3d3ecb3176c25b8767e8c3efe825491e05f3743dddba62deebcdcaba0b3e63a37fbed330e2e902f4f1461c1f6b0f5fac3d1f5527ebee1f9c64443d1559442c251c677485febb93a4a5c400a190e39492a59c4fb4331ec5274ea252fd8fe4c4864b7ac56918adf5cc67dd9d88c882176d974cda0472dfd8cd5b6ae7ec18b763d4521b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397"
  data: "0x6a761202000000000000000000000000c43c6bfeda065fe2c4c11765bf838789bd0bb5de0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3eff30b793457dbeddb9ef16b22d184520d0e8bb5618152419dc9084eff360d890d6cbb1e76cf3827ebd7aaea7d6c49d080fb8bab4688d69b6f586bccfa1bee851c3d3ecb3176c25b8767e8c3efe825491e05f3743dddba62deebcdcaba0b3e63a37fbed330e2e902f4f1461c1f6b0f5fac3d1f5527ebee1f9c64443d1559442c251c677485febb93a4a5c400a190e39492a59c4fb4331ec5274ea252fd8fe4c4864b7ac56918adf5cc67dd9d88c882176d974cda0472dfd8cd5b6ae7ec18b763d4521b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: cap
  call: "0xc43c6bfeda065fe2c4c11765bf838789bd0bb5de"
  fn: "MAX_SUPPLY()(uint256)"
  is: 1000000000000000000000000000
  says: "the supply can never pass 1,000,000,000 RED"
  for: [what, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/RED.txt"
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

This Safe may mint RED, RedStone's token. It obeys three of its five ECDSA keys. A quantum attacker who derives three mints the 403 million left under its cap, at once, at every holder's expense; market sales bring about $96,000.

## Evidence

- [This Safe](https://etherscan.io/address/0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397#readProxyContract) needs three of its five owners, all plain ECDSA keys without code.
- [RED](https://etherscan.io/address/0xc43c6bfeda065fe2c4c11765bf838789bd0bb5de#readContract) names this Safe as its only minter.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/RED.txt), three test keys mint 364.4 million RED and sell them in the pools. Two are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order to mint. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0x5754e3ef8c88ec7a5ddc0eed1803da1c991ab397: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the Safe holds: nothing the tool prices.
- Market sales, not counted in `value.usd`: new RED sold in the exchange pools pay 61.09 ETH, 47.25 USDT, 1.17 WETH in the run. Every Uniswap pool of RED against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take RED were not run.
- Ceiling: 403,000,000 more, up to the cap of 1,000,000,000 in the code (cap). 597,000,000 RED exist. Their worth is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: four of the five owners have sent transactions.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
