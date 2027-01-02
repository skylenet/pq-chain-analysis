---
id: gnosissafe-629692bb-admin-owner-keys
format: 2
title: "Two forged keys can mint 10% more BARD once a year"
status: candidate
severity: MEDIUM
justification: "Two forged keys mint 10% more BARD at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x629692bbca65a94deebd98de93bd74531561140d"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x629692bbca65a94deebd98de93bd74531561140d#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 5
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
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  fn: "getOwners()(address[])"
  is: ["0x19206d247716a6c4f7a6d8817009a6170e261de9", "0x7ea8c514e6118ae96150f78504ede706082ad068", "0x6bb6fde2bb23a13478a5f57aaefb44c6cb1304e5"]
  says: "the three owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x19206d247716a6c4f7a6d8817009a6170e261de9"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x19206d247716a6c4f7a6d8817009a6170e261de9"
  min: 16
  says: "this key has sent 16 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0x7ea8c514e6118ae96150f78504ede706082ad068"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x7ea8c514e6118ae96150f78504ede706082ad068"
  min: 14
  says: "this key has sent 14 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x6bb6fde2bb23a13478a5f57aaefb44c6cb1304e5"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: nonce
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  fn: "nonce()(uint256)"
  is: 20
  says: "the Safe has run 20 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x629692bbca65a94deebd98de93bd74531561140d"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x629692bbca65a94deebd98de93bd74531561140d"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000019206d247716a6c4f7a6d8817009a6170e261de9000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x629692bbca65a94deebd98de93bd74531561140d"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000019206d247716a6c4f7a6d8817009a6170e261de9000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754"
  fn: "symbol()(string)"
  is: "BARD"
  says: "the token is BARD"
  for: [what, notes]
- id: token-name
  call: "0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754"
  fn: "name()(string)"
  is: "Lombard"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754"
  fn: "totalSupply()(uint256)"
  is: 1000000000000000000000000000
  says: "1,000,000,000 BARD exist"
  for: [what, notes]
- id: owner-t
  call: "0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754"
  fn: "owner()(address)"
  is: "0x629692bbca65a94deebd98de93bd74531561140d"
  says: "this Safe owns BARD, and the owner mints"
  for: [what, evidence-2, justification, notes]
- id: mint
  call: "0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x629692bbca65a94deebd98de93bd74531561140d"
  is: "0x"
  says: "called by this Safe, BARD mints a token to a stranger"
  for: [what, evidence-2, justification, notes]
- id: mint-other
  call: "0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  data: "0x6a761202000000000000000000000000f0db65d17e30a966c2ae6a21f6bba71cea6e97540000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082ddebb8b7ebb7d7669ec4fd2afb1f620d6d6a83854eee44b2a8f1f083ffb3958c44e8141b58228a1eb4cac73971e99f2535b4ad8456d382d918e6ae5cddaa51b51b389effad131c6088bc1c21953cf68cf00bd9efcb391f934bfa9d3bb09a8b0bba1a4ad0b4d4f8e8f9adc477cec59637f0a42e1d4c740b7cc4f93b89fc69b390d01c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x629692bbca65a94deebd98de93bd74531561140d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their order mints BARD to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  data: "0x6a761202000000000000000000000000f0db65d17e30a966c2ae6a21f6bba71cea6e97540000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082ddebb8b7ebb7d7669ec4fd2afb1f620d6d6a83854eee44b2a8f1f083ffb3958c44e8141b58228a1eb4cac73971e99f2535b4ad8456d382d918e6ae5cddaa51b51b389effad131c6088bc1c21953cf68cf00bd9efcb391f934bfa9d3bb09a8b0bba1a4ad0b4d4f8e8f9adc477cec59637f0a42e1d4c740b7cc4f93b89fc69b390d01c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x629692bbca65a94deebd98de93bd74531561140d"
  data: "0x6a761202000000000000000000000000f0db65d17e30a966c2ae6a21f6bba71cea6e97540000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082ddebb8b7ebb7d7669ec4fd2afb1f620d6d6a83854eee44b2a8f1f083ffb3958c44e8141b58228a1eb4cac73971e99f2535b4ad8456d382d918e6ae5cddaa51b51b389effad131c6088bc1c21953cf68cf00bd9efcb391f934bfa9d3bb09a8b0bba1a4ad0b4d4f8e8f9adc477cec59637f0a42e1d4c740b7cc4f93b89fc69b390d01c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x629692bbca65a94deebd98de93bd74531561140d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: max-rate
  call: "0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754"
  fn: "MAX_INFLATION()(uint256)"
  is: 10
  says: "one mint makes at most 10% of the supply"
  for: [what, notes]
- id: wait
  call: "0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754"
  fn: "MINT_WAIT_PERIOD()(uint256)"
  is: 31536000
  says: "and the next can follow only after 365 days"
  for: [what, notes]
- id: last-mint
  call: "0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754"
  fn: "lastMintTimestamp()(uint256)"
  is: 1755709655
  says: "the last one was in August 2025, so one is open now"
  for: [what, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/69c28838f76ee38743bd4ea42b81eb8594e2be99/token-controllers/runs/BARD.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/69c28838f76ee38743bd4ea42b81eb8594e2be99/token-controllers/runs/TenC.t.sol"
  says: "the test that made it"
  for: [notes]
- id: paid-in
  tx: "0x87297543aa9875d178af96427e98a49a771c68181ff2fe5abca17c56e0dd0f97"
  to: "0x629692bbca65a94deebd98de93bd74531561140d"
  ok: true
  says: "an owner pays 0.004 ETH into this Safe"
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

This Safe may mint BARD, Lombard's token. It obeys two of its three ECDSA keys. A quantum attacker who derives two mints up to 100 million more, its limit for a year, at once, at every holder's expense. Few trade on Ethereum: market sales bring about $7,600.

## Evidence

- [This Safe](https://etherscan.io/address/0x629692bbca65a94deebd98de93bd74531561140d#readProxyContract) needs two of its three owners, all plain ECDSA keys without code.
- [BARD](https://etherscan.io/address/0xf0db65d17e30a966c2ae6a21f6bba71cea6e9754#readContract) names this Safe as its owner, who mints.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/69c28838f76ee38743bd4ea42b81eb8594e2be99/token-controllers/runs/BARD.txt), two test keys mint 76.3 million BARD and sell them in the pools. One is refused.

## Reviewer notes

### Mechanism

The forged owners sign one order to mint. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- Sourcify for 0x629692bbca65a94deebd98de93bd74531561140d: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $5
- `value.usd` is what the Safe holds: $5.
- Market sales, not counted in `value.usd`: new BARD sold in the exchange pools pay 3,921 USDT, 833.27 USDC, 1.84 ETH in the run. Every Uniswap pool of BARD against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take BARD were not run.
- Ceiling: one mint a year, of at most 10% of the supply (max-rate, wait, last-mint). 1,000,000,000 BARD exist. Their worth is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: two of the three owners have sent transactions, and two are enough.
- Who paid in: 0.004 ETH for gas from an owner (paid-in). `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
