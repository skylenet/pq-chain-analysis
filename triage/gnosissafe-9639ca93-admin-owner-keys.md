---
id: gnosissafe-9639ca93-admin-owner-keys
format: 2
title: "Three forged keys can mint ICNT without limit"
status: candidate
severity: MEDIUM
justification: "Three forged keys mint ICNT at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x9639ca93c72bf5ca536148ab0199170b83e4a1e7#code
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
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  fn: "getOwners()(address[])"
  is: ["0x3d1708b7ac81821679f32220ae641260a2fb1277", "0xbeb4a3e729d7c02b910c2ef0ca330af2acb345e9", "0x87247d177ca10688ac4ef90fac99b5fa04fe9234", "0xb9a996c7e955f8b217afd9af141027d2d86425cc"]
  says: "the four owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x3d1708b7ac81821679f32220ae641260a2fb1277"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x3d1708b7ac81821679f32220ae641260a2fb1277"
  min: 2
  says: "this key has sent 2 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0xbeb4a3e729d7c02b910c2ef0ca330af2acb345e9"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0xbeb4a3e729d7c02b910c2ef0ca330af2acb345e9"
  min: 9
  says: "this key has sent 9 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x87247d177ca10688ac4ef90fac99b5fa04fe9234"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4
  code: "0xb9a996c7e955f8b217afd9af141027d2d86425cc"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0xb9a996c7e955f8b217afd9af141027d2d86425cc"
  min: 8
  says: "this key has sent 8 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  fn: "nonce()(uint256)"
  is: 11
  says: "the Safe has run 11 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000003d1708b7ac81821679f32220ae641260a2fb1277000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000003d1708b7ac81821679f32220ae641260a2fb1277000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xe5e0b73380181273abcfd88695f52c4d0c825661"
  fn: "symbol()(string)"
  is: "ICNT"
  says: "the token is ICNT"
  for: [what, notes]
- id: token-name
  call: "0xe5e0b73380181273abcfd88695f52c4d0c825661"
  fn: "name()(string)"
  is: "Impossible Cloud Network Token"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xe5e0b73380181273abcfd88695f52c4d0c825661"
  fn: "totalSupply()(uint256)"
  is: 700000000000000000000000000
  says: "700,000,000 ICNT exist"
  for: [what, notes]
- id: owner-t
  call: "0xe5e0b73380181273abcfd88695f52c4d0c825661"
  fn: "owner()(address)"
  is: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  says: "this Safe owns ICNT, and the owner mints"
  for: [what, evidence-2, justification, notes]
- id: mint
  call: "0xe5e0b73380181273abcfd88695f52c4d0c825661"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  is: "0x"
  says: "called by this Safe, ICNT mints a token to a stranger"
  for: [what, evidence-2, justification, notes]
- id: mint-other
  call: "0xe5e0b73380181273abcfd88695f52c4d0c825661"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  data: "0x6a761202000000000000000000000000e5e0b73380181273abcfd88695f52c4d0c8256610000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c37bcd65de36671be094381d2684879f8dd2446f1b39232011a4c23074ba9082ce7ba344661a9e16cc56c59eadd7afa8d9850e2e96ff74f074c89603713cccd5881cec27fbdf9cadca3178e50f5621954e336ed151a7994078b8719fd0d86012efba18d89bf9305708943b510945f16c70f8012ba72b5f16337f57efaa89163fdeab1cca7233c96d310cdc71d9eae410374333a40dd1b8fcc2c10faa06d218e64794f302cab9dc95dcc9a5820e34c0ede8db87228b49bdc958e59c4fae4b0d1e7845c91c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order mints ICNT to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  data: "0x6a761202000000000000000000000000e5e0b73380181273abcfd88695f52c4d0c8256610000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c37bcd65de36671be094381d2684879f8dd2446f1b39232011a4c23074ba9082ce7ba344661a9e16cc56c59eadd7afa8d9850e2e96ff74f074c89603713cccd5881cec27fbdf9cadca3178e50f5621954e336ed151a7994078b8719fd0d86012efba18d89bf9305708943b510945f16c70f8012ba72b5f16337f57efaa89163fdeab1cca7233c96d310cdc71d9eae410374333a40dd1b8fcc2c10faa06d218e64794f302cab9dc95dcc9a5820e34c0ede8db87228b49bdc958e59c4fae4b0d1e7845c91c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7"
  data: "0x6a761202000000000000000000000000e5e0b73380181273abcfd88695f52c4d0c8256610000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c37bcd65de36671be094381d2684879f8dd2446f1b39232011a4c23074ba9082ce7ba344661a9e16cc56c59eadd7afa8d9850e2e96ff74f074c89603713cccd5881cec27fbdf9cadca3178e50f5621954e336ed151a7994078b8719fd0d86012efba18d89bf9305708943b510945f16c70f8012ba72b5f16337f57efaa89163fdeab1cca7233c96d310cdc71d9eae410374333a40dd1b8fcc2c10faa06d218e64794f302cab9dc95dcc9a5820e34c0ede8db87228b49bdc958e59c4fae4b0d1e7845c91c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x9639ca93c72bf5ca536148ab0199170b83e4a1e7":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/ICNT.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/TenA.t.sol"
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

This Safe may mint ICNT, the token of Impossible Cloud Network. It obeys three of its four ECDSA keys. A quantum attacker who derives three mints without limit, at once, at every holder's expense. Few trade on Ethereum: market sales bring about $573.

## Evidence

- [This Safe](https://etherscan.io/address/0x9639ca93c72bf5ca536148ab0199170b83e4a1e7#readProxyContract) needs three of its four owners, all plain ECDSA keys without code.
- [ICNT](https://etherscan.io/address/0xe5e0b73380181273abcfd88695f52c4d0c825661#readContract) names this Safe as its owner, who mints.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/ICNT.txt), three test keys mint 7.0 trillion ICNT and sell them in the pools. Two are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order to mint. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0x9639ca93c72bf5ca536148ab0199170b83e4a1e7: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the Safe holds: nothing the tool prices.
- Market sales, not counted in `value.usd`: new ICNT sold in the exchange pools pay 517.07 USDT, 53.59 USDC in the run. Every Uniswap pool of ICNT against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take ICNT were not run.
- Ceiling: new ICNT have no limit beside the 700,000,000 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: three of the four owners have sent transactions.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
