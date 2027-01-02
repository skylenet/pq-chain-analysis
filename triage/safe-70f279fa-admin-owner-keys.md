---
id: safe-70f279fa-admin-owner-keys
format: 2
title: "Two forged keys can mint thirty times the CTM that exist"
status: candidate
severity: MEDIUM
justification: "Two forged keys mint CTM up to its cap; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x70f279fa72c82110a0bb4745d6283b790190c33f#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 6665
  whose: operator
  basis: held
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
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  fn: "getOwners()(address[])"
  is: ["0x0f975c6cc9ff439b5164046825c465b9d319a5fd", "0x3c2cb8f0c6fe44f35827faca5b19a7a50aca9b1e", "0xb048152fa0d2bf6f1c012c617661afa2ab7a3de3"]
  says: "the three owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x0f975c6cc9ff439b5164046825c465b9d319a5fd"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x3c2cb8f0c6fe44f35827faca5b19a7a50aca9b1e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x3c2cb8f0c6fe44f35827faca5b19a7a50aca9b1e"
  min: 12
  says: "this key has sent 12 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0xb048152fa0d2bf6f1c012c617661afa2ab7a3de3"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0xb048152fa0d2bf6f1c012c617661afa2ab7a3de3"
  min: 11
  says: "this key has sent 11 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  fn: "nonce()(uint256)"
  is: 16
  says: "the Safe has run 16 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000f975c6cc9ff439b5164046825c465b9d319a5fd000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000f975c6cc9ff439b5164046825c465b9d319a5fd000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xc8fb80fcc03f699c70ff0cc08c09106288888888"
  fn: "symbol()(string)"
  is: "CTM"
  says: "the token is CTM"
  for: [what, notes]
- id: token-name
  call: "0xc8fb80fcc03f699c70ff0cc08c09106288888888"
  fn: "name()(string)"
  is: "c8ntinuum"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xc8fb80fcc03f699c70ff0cc08c09106288888888"
  fn: "totalSupply()(uint256)"
  is: 296296296000000000000000000
  says: "296,296,296 CTM exist"
  for: [what, notes]
- id: minter
  call: "0xc8fb80fcc03f699c70ff0cc08c09106288888888"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0x70f279fa72c82110a0bb4745d6283b790190c33f"]
  is: true
  says: "this Safe is a minter of CTM"
  for: [what, evidence-2, justification, notes]
- id: mint
  call: "0xc8fb80fcc03f699c70ff0cc08c09106288888888"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  is: "0x"
  says: "called by this Safe, CTM mints a token to a stranger"
  for: [what, evidence-2, justification, notes]
- id: mint-other
  call: "0xc8fb80fcc03f699c70ff0cc08c09106288888888"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  data: "0x6a761202000000000000000000000000c8fb80fcc03f699c70ff0cc08c091062888888880000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000824e9999c34374d7ae35c2de13c02d1c849e84cff0af41c7fb8ef581426d6deed903120b3c82403e17d51c9168f087c9962d540ac416cadb8835513a6a5e4abd4b1ba646ec6d75ee8361347bf8da31c9c1fb8167617233c9d1ad8e49a639ddbdd76c7d1f8b79fd54d2dcff2eb5b77587eca61dce9bc9f577bf7a7800ae350110dbbf1c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x70f279fa72c82110a0bb4745d6283b790190c33f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their order mints CTM to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  data: "0x6a761202000000000000000000000000c8fb80fcc03f699c70ff0cc08c091062888888880000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000824e9999c34374d7ae35c2de13c02d1c849e84cff0af41c7fb8ef581426d6deed903120b3c82403e17d51c9168f087c9962d540ac416cadb8835513a6a5e4abd4b1ba646ec6d75ee8361347bf8da31c9c1fb8167617233c9d1ad8e49a639ddbdd76c7d1f8b79fd54d2dcff2eb5b77587eca61dce9bc9f577bf7a7800ae350110dbbf1c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  data: "0x6a761202000000000000000000000000c8fb80fcc03f699c70ff0cc08c091062888888880000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000824e9999c34374d7ae35c2de13c02d1c849e84cff0af41c7fb8ef581426d6deed903120b3c82403e17d51c9168f087c9962d540ac416cadb8835513a6a5e4abd4b1ba646ec6d75ee8361347bf8da31c9c1fb8167617233c9d1ad8e49a639ddbdd76c7d1f8b79fd54d2dcff2eb5b77587eca61dce9bc9f577bf7a7800ae350110dbbf1c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x70f279fa72c82110a0bb4745d6283b790190c33f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: cap
  call: "0xc8fb80fcc03f699c70ff0cc08c09106288888888"
  fn: "MAX_SUPPLY()(uint256)"
  is: 8888888888000000000000000000
  says: "the supply can never pass 8,888,888,888 CTM"
  for: [what, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/CTM.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/TenB.t.sol"
  says: "the test that made it"
  for: [notes]
- id: sale-1
  tx: "0x8af90c96f64d4f5f938ae79579f2056beaa47d262a1468621c2b255f3875cd27"
  to: "0x3fd9d165ebfbf5252fa1417d3a79f24e34a8eb94"
  ok: true
  says: "a buyer pays 2 ETH and 1 of them goes to this Safe"
  for: [whose, notes]
- id: sale-2
  tx: "0x0d499798a4772fff10b3eb2541a0bf9749dde38e8037187ee8bcd505bf416a63"
  to: "0xc8c3f37be6133e37abeb9ad75c6dfa98f94178c8"
  ok: true
  says: "a second sale contract passes a share to this Safe"
  for: [whose, notes]
- id: gas-paid
  tx: "0x242a544826cc0d62f51d6faba04df895c7eed23f7fe74483006332d9595c9d0c"
  to: "0x70f279fa72c82110a0bb4745d6283b790190c33f"
  ok: true
  says: "0x606d27f1 pays 0.02 ETH into this Safe"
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

This Safe may mint CTM, the token of c8ntinuum. It obeys two of its three ECDSA keys. A quantum attacker who derives two mints the 8.6 billion left under its cap, at once, at every holder's expense; market sales bring about $178,000.

## Evidence

- [This Safe](https://etherscan.io/address/0x70f279fa72c82110a0bb4745d6283b790190c33f#readProxyContract) needs two of its three owners, all plain ECDSA keys without code.
- [CTM](https://etherscan.io/address/0xc8fb80fcc03f699c70ff0cc08c09106288888888#readContract) counts this Safe among its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/c61c31f85606a767e9606c271a91bbb316d4655b/token-controllers/runs/CTM.txt), two test keys mint 5.8 billion CTM and sell them in the pools. One is refused.

## Reviewer notes

### Mechanism

The forged owners sign one order to mint. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- Sourcify and Etherscan (a Similar Match only) for 0x70f279fa72c82110a0bb4745d6283b790190c33f: not verified; Etherscan shows only a Similar Match of 0xbe6e7581935360ae1a562d4702c318e0978c932f, a lead
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 4.33 ETH + 1 priced token = $6,665
- `value.usd` is what the Safe holds: $6,665.
- Market sales, not counted in `value.usd`: new CTM sold in the exchange pools pay 115.85 ETH in the run. Every Uniswap pool of CTM against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take CTM were not run.
- Ceiling: 8,592,592,592 more, up to the cap of 8,888,888,888 in the code (cap). 296,296,296 CTM exist. Their worth is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: two of the three owners have sent transactions, and two are enough.
- The Safe is also the admin of CTM, so it can name other minters. An index of role events shows no other minter.
- Who paid in: the project's own sales. Two contracts pass a share of each buyer's ETH to this Safe, 0x3fd9d165 and 0xc8c3f37b (sale-1, sale-2), and the account that created the first sent 0.02 ETH (gas-paid). `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
