---
id: safe-59f94ade-admin-owner-keys
format: 2
title: "Two forged keys can mint the dollar token U and take any holder's"
status: candidate
severity: MEDIUM
justification: "Two forged keys mint and rewrite U at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x59f94ade4f881f21ea608ad4448bf70b78e37187#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 2745
  whose: users
  basis: escrow
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes,bytes)."
evidence_level: executed
checks:
- id: checked
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 172
  has: checkSignatures(txHash, txHashData, signatures);
  says: execTransaction checks the owners' signatures before it executes
  for: [what, justification]
- id: exec
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 203
  has: success = execute(to, value, data, operation,
  says: execTransaction then executes any call with any value
  for: [what, justification]
- id: ecdsa
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 329
  has: currentOwner = ecrecover(dataHash, v, r, s);
  says: an ordinary signature slot is recovered with ECDSA
  for: [what, evidence-1, justification]
- id: owner-match
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 331
  has: owners[currentOwner] != address(0)
  says: the recovered address only has to be a current owner; the owner's account is not asked
  for: [what, evidence-1, justification]
- id: legacy-1271
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 315
  has: ISignatureValidator(currentOwner).isValidSignature(data, contractSignature) == EIP1271_MAGIC_VALUE
  says: a contract owner is asked through isValidSignature(bytes,bytes)
  for: [action, justification, notes]
- id: legacy-magic
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/interfaces/ISignatureValidator.sol
  line: 6
  has: bytes4 internal constant EIP1271_MAGIC_VALUE = 0x20c13b0b;
  says: the answer expected is the legacy magic 0x20c13b0b
  for: [action, notes]
- id: legacy-bytecode
  bytecode: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  has: 6320c13b0b
  says: the singleton pushes the legacy selector 0x20c13b0b
  for: [action, notes]
- id: no-final-1271
  bytecode: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  has: 1626ba7e
  absent: true
  says: the final ERC-1271 selector 0x1626ba7e is not in the singleton
  for: [action, notes]
- id: swap
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/base/OwnerManager.sol
  line: 99
  has: function swapOwner(address prevOwner, address oldOwner, address newOwner) public authorized
  says: swapOwner replaces an owner, through a call by the Safe itself
  for: [action, justification]
- id: swap-set
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/base/OwnerManager.sol
  lines:
  - 107
  - 109
  has: owners[prevOwner] = newOwner;
  says: swapOwner puts the new owner in the old one's place and removes the old one
  for: [action]
- id: self-call
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/common/SelfAuthorized.sol
  line: 10
  has: require(msg.sender == address(this), "GS031");
  says: owner changes need a Safe transaction, so its owners have to approve them
  for: [action, justification]
- id: threshold
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  fn: "getOwners()(address[])"
  is: ["0x7a24b3449c8241cba2129aa97b965200f67fc51a", "0x42fa2acc689a90d94f807c58b3476788e3605d0f", "0x7d155808c369bd1666d84c512ad98dcfc7399bfd", "0xefcb5d32dd52cc58def9034c4359db09be9361ca"]
  says: "the four owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x7a24b3449c8241cba2129aa97b965200f67fc51a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x42fa2acc689a90d94f807c58b3476788e3605d0f"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x42fa2acc689a90d94f807c58b3476788e3605d0f"
  min: 100
  says: "this key has sent 100 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x7d155808c369bd1666d84c512ad98dcfc7399bfd"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x7d155808c369bd1666d84c512ad98dcfc7399bfd"
  min: 56
  says: "this key has sent 56 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0xefcb5d32dd52cc58def9034c4359db09be9361ca"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: nonce
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  fn: "nonce()(uint256)"
  is: 156
  says: "the Safe has run 156 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000007a24b3449c8241cba2129aa97b965200f67fc51a000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000007a24b3449c8241cba2129aa97b965200f67fc51a000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xce24439f2d9c6a2289f741120fe202248b666666"
  fn: "symbol()(string)"
  is: "U"
  says: "the token is U"
  for: [what, notes]
- id: token-name
  call: "0xce24439f2d9c6a2289f741120fe202248b666666"
  fn: "name()(string)"
  is: "United Stables"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xce24439f2d9c6a2289f741120fe202248b666666"
  fn: "totalSupply()(uint256)"
  is: 607151200891532850000000000
  says: "607,151,200 U exist"
  for: [what, notes]
- id: pa-owner
  call: "0x36124fa57e049846e9dc181c8caa31a3c5da4e9c"
  fn: "owner()(address)"
  is: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  says: "this Safe owns the contract that replaces U's code"
  for: [what, evidence-2, justification, notes]
- id: pa-slot
  storage: "0xce24439f2d9c6a2289f741120fe202248b666666"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x00000000000000000000000036124fa57e049846e9dc181c8caa31a3c5da4e9c"
  says: "and U names that contract as its admin"
  for: [what, evidence-2, justification, notes]
- id: upgrade
  call: "0x36124fa57e049846e9dc181c8caa31a3c5da4e9c"
  data: "0x99a88ec4000000000000000000000000ce24439f2d9c6a2289f741120fe202248b666666000000000000000000000000bef21313c69c009fd7d9510a8d3a481a32473dfc"
  from: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  is: "0x"
  says: "called by this Safe, it accepts an order to set U's code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other
  call: "0x36124fa57e049846e9dc181c8caa31a3c5da4e9c"
  data: "0x99a88ec4000000000000000000000000ce24439f2d9c6a2289f741120fe202248b666666000000000000000000000000bef21313c69c009fd7d9510a8d3a481a32473dfc"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  data: "0x6a76120200000000000000000000000036124fa57e049846e9dc181c8caa31a3c5da4e9c0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec4000000000000000000000000ce24439f2d9c6a2289f741120fe202248b666666000000000000000000000000bef21313c69c009fd7d9510a8d3a481a32473dfc0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000822e63bcdefc68680a10a11ab46cd05cb7e95afe632de49035a35afc43db6d9db5437659da88448eaa254e0a25bc263d98c30c95f4ae97f2af163ab8d45306f07b1cd3027eb49e8b86daaa643df9b2f428d44cc1c6861b1f0d098343ce599d844cc7580dde217380a88f9cf9542712570ebc0a0cd58843fce35d17534b4294a3b8931b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x59f94ade4f881f21ea608ad4448bf70b78e37187":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their order to set U's code goes through"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  data: "0x6a76120200000000000000000000000036124fa57e049846e9dc181c8caa31a3c5da4e9c0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec4000000000000000000000000ce24439f2d9c6a2289f741120fe202248b666666000000000000000000000000bef21313c69c009fd7d9510a8d3a481a32473dfc0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000822e63bcdefc68680a10a11ab46cd05cb7e95afe632de49035a35afc43db6d9db5437659da88448eaa254e0a25bc263d98c30c95f4ae97f2af163ab8d45306f07b1cd3027eb49e8b86daaa643df9b2f428d44cc1c6861b1f0d098343ce599d844cc7580dde217380a88f9cf9542712570ebc0a0cd58843fce35d17534b4294a3b8931b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  data: "0x6a76120200000000000000000000000036124fa57e049846e9dc181c8caa31a3c5da4e9c0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec4000000000000000000000000ce24439f2d9c6a2289f741120fe202248b666666000000000000000000000000bef21313c69c009fd7d9510a8d3a481a32473dfc0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000822e63bcdefc68680a10a11ab46cd05cb7e95afe632de49035a35afc43db6d9db5437659da88448eaa254e0a25bc263d98c30c95f4ae97f2af163ab8d45306f07b1cd3027eb49e8b86daaa643df9b2f428d44cc1c6861b1f0d098343ce599d844cc7580dde217380a88f9cf9542712570ebc0a0cd58843fce35d17534b4294a3b8931b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x59f94ade4f881f21ea608ad4448bf70b78e37187":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/U.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, whose, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/Seven.t.sol"
  says: "the test that made it"
  for: [notes]
- id: owner-u
  call: "0xce24439f2d9c6a2289f741120fe202248b666666"
  fn: "owner()(address)"
  is: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  says: "this Safe is also the owner of U, who mints"
  for: [what, evidence-2, notes]
- id: mint
  call: "0xce24439f2d9c6a2289f741120fe202248b666666"
  data: "0x40c10f19000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000d3c21bcecceda1000000"
  from: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "called by this Safe, U mints a million to a stranger"
  for: [what, evidence-2, notes]
- id: mint-other
  call: "0xce24439f2d9c6a2289f741120fe202248b666666"
  data: "0x40c10f19000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000d3c21bcecceda1000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: auto-owner
  call: "0x2e3cd2716c220262f7f291e0c766a41e3d047853"
  fn: "owner()(address)"
  is: "0x59f94ade4f881f21ea608ad4448bf70b78e37187"
  says: "this Safe also owns the contract that mints U within a limit"
  for: [notes]
- id: operator
  call: "0x2e3cd2716c220262f7f291e0c766a41e3d047853"
  fn: "operator()(address)"
  is: "0x2f01202522cec67b84412bd181f592c6a054207a"
  says: "its operator is 0x2f012025"
  for: [notes]
- id: operator-key
  code: "0x2f01202522cec67b84412bd181f592c6a054207a"
  is: empty
  says: "which is a plain key"
  for: [notes]
- id: operator-sent
  nonce: "0x2f01202522cec67b84412bd181f592c6a054207a"
  min: 461
  says: "that has sent 461 transactions"
  for: [notes]
- id: limit
  call: "0xce24439f2d9c6a2289f741120fe202248b666666"
  fn: "autoMintMaxLimit()(uint256)"
  is: 20000000000000000000000000
  says: "one such mint makes at most 20,000,000 U"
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

This Safe mints U, the dollar token of United Stables, and can replace its code. It obeys two of its four ECDSA keys. A quantum attacker who derives two takes any holder's U and mints new ones without limit, at once. Few U trade on Ethereum: selling new ones brings about $2,700.

## Evidence

- [This Safe](https://etherscan.io/address/0x59f94ade4f881f21ea608ad4448bf70b78e37187#readProxyContract) needs two of its four owners, all plain ECDSA keys without code.
- [U](https://etherscan.io/address/0xce24439f2d9c6a2289f741120fe202248b666666#readProxyContract) names this Safe as its owner, who mints, and this Safe owns [the contract](https://etherscan.io/address/0x36124fa57e049846e9dc181c8caa31a3c5da4e9c#readContract) that replaces U's code.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/U.txt), two test keys replace the code, take the largest holder's 455.6 million U and sell new ones. One is refused.

## Reviewer notes

### Mechanism

The Safe owns the ProxyAdmin 0x36124fa5, which alone can change U's code. The forged owners sign one order that puts their own code in U's place. That code keeps U working and adds two functions only the attacker can call: one writes new tokens to any account, the other moves any holder's tokens. The Safe can also simply mint, as the owner of U.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- Sourcify and Etherscan (a Similar Match only) for 0x59f94ade4f881f21ea608ad4448bf70b78e37187: not verified; Etherscan shows only a Similar Match of 0xbe6e7581935360ae1a562d4702c318e0978c932f, a lead
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the run gets for new tokens in the exchange pools, at the price feeds: 2,228 USDC, 450.00 USDT, 0.04 ETH. Every Uniswap pool of U against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take U were not run.
- Ceiling: all 607,151,200 U in existence are within reach, and new ones without limit. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: two owners have sent transactions, and two are enough.
- A way with one key: 0x2e3cd271, which this Safe owns, lets its operator 0x2f012025, a plain key, mint U, at most 20,000,000 at a time and only to accounts this Safe has listed (auto-owner, operator, operator-key, limit). It was not run.
- What the pools pay is the money of those who put it in, so `whose` is users.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
