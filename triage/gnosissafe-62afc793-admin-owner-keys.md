---
id: gnosissafe-62afc793-admin-owner-keys
format: 2
title: "Two forged keys can mint the BTSE Token without limit"
status: candidate
severity: MEDIUM
justification: "Two forged keys mint BTSE at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x62afc793b2ad49c74cf8572a50e69242f5900794#code
  proxy_of: "0x34cfac646f301356faa8b21e94227e3583fe3f5f"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 2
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
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  fn: "getOwners()(address[])"
  is: ["0xde0ceb485dd5eb32305a54da4491d96381837082", "0x4eab3139ccdbadae958f97f9ce94c4929336c0b5", "0xa63e12f6be28774248e106c5c389c343e028232e", "0xf5583b2f58eca463860a9c2e1f11e5cc59fb36d8"]
  says: "the four owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0xde0ceb485dd5eb32305a54da4491d96381837082"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0xde0ceb485dd5eb32305a54da4491d96381837082"
  min: 4
  says: "this key has sent 4 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0x4eab3139ccdbadae958f97f9ce94c4929336c0b5"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x4eab3139ccdbadae958f97f9ce94c4929336c0b5"
  min: 1
  says: "this key has sent 1 transaction, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0xa63e12f6be28774248e106c5c389c343e028232e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4
  code: "0xf5583b2f58eca463860a9c2e1f11e5cc59fb36d8"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0xf5583b2f58eca463860a9c2e1f11e5cc59fb36d8"
  min: 2
  says: "this key has sent 2 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  fn: "nonce()(uint256)"
  is: 6
  says: "the Safe has run 6 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  fn: "VERSION()(string)"
  is: "1.1.1"
  says: "the Safe runs version 1.1.1"
  for: [notes]
- id: singleton
  storage: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  slot: "0x0"
  is: "0x00000000000000000000000034cfac646f301356faa8b21e94227e3583fe3f5f"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000de0ceb485dd5eb32305a54da4491d96381837082000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000de0ceb485dd5eb32305a54da4491d96381837082000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x666d875c600aa06ac1cf15641361dec3b00432ef"
  fn: "symbol()(string)"
  is: "BTSE"
  says: "the token is BTSE"
  for: [what, notes]
- id: token-name
  call: "0x666d875c600aa06ac1cf15641361dec3b00432ef"
  fn: "name()(string)"
  is: "BTSE Token"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x666d875c600aa06ac1cf15641361dec3b00432ef"
  fn: "totalSupply()(uint256)"
  is: 15000000000000000
  says: "150,000,000 BTSE exist"
  for: [what, notes]
- id: minter
  call: "0x666d875c600aa06ac1cf15641361dec3b00432ef"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0x62afc793b2ad49c74cf8572a50e69242f5900794"]
  is: true
  says: "this Safe is a minter of BTSE"
  for: [what, evidence-2, justification, notes]
- id: mint
  call: "0x666d875c600aa06ac1cf15641361dec3b00432ef"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000005f5e100"
  from: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  is: "0x"
  says: "called by this Safe, BTSE mints a token to a stranger"
  for: [what, evidence-2, justification, notes]
- id: mint-other
  call: "0x666d875c600aa06ac1cf15641361dec3b00432ef"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000005f5e100"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  data: "0x6a761202000000000000000000000000666d875c600aa06ac1cf15641361dec3b00432ef0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000005f5e10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008219fb474130f4864cc3bc7527c7e3c162774a40b187d85ec7e54342fda1338a7b2a47350b6e64b925d3447817243008ebcf9020b0e06fd59006579e3b041ef2411b880dff0e22885565b4b4b523bfe7f25cf98c246f24f4f9d96178d957336abfea39710dc8dbeb0679d2c0e5d00426c6a6c9844c56f6b9385182fff70a01aca5481b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x62afc793b2ad49c74cf8572a50e69242f5900794":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their order mints BTSE to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  data: "0x6a761202000000000000000000000000666d875c600aa06ac1cf15641361dec3b00432ef0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000005f5e10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008219fb474130f4864cc3bc7527c7e3c162774a40b187d85ec7e54342fda1338a7b2a47350b6e64b925d3447817243008ebcf9020b0e06fd59006579e3b041ef2411b880dff0e22885565b4b4b523bfe7f25cf98c246f24f4f9d96178d957336abfea39710dc8dbeb0679d2c0e5d00426c6a6c9844c56f6b9385182fff70a01aca5481b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  data: "0x6a761202000000000000000000000000666d875c600aa06ac1cf15641361dec3b00432ef0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000005f5e10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008219fb474130f4864cc3bc7527c7e3c162774a40b187d85ec7e54342fda1338a7b2a47350b6e64b925d3447817243008ebcf9020b0e06fd59006579e3b041ef2411b880dff0e22885565b4b4b523bfe7f25cf98c246f24f4f9d96178d957336abfea39710dc8dbeb0679d2c0e5d00426c6a6c9844c56f6b9385182fff70a01aca5481b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x62afc793b2ad49c74cf8572a50e69242f5900794":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: key-admin
  call: "0x666d875c600aa06ac1cf15641361dec3b00432ef"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000000", "0x413090181901977127720326058aa0514f8da349"]
  is: true
  says: "one plain key is an admin of BTSE"
  for: [what, notes]
- id: key-minter
  call: "0x666d875c600aa06ac1cf15641361dec3b00432ef"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0x413090181901977127720326058aa0514f8da349"]
  is: true
  says: "and a minter"
  for: [what, notes]
- id: key-code
  code: "0x413090181901977127720326058aa0514f8da349"
  is: empty
  says: "that account has no code: a plain key"
  for: [what, notes]
- id: key-sent
  nonce: "0x413090181901977127720326058aa0514f8da349"
  min: 47
  says: "it has sent 47 transactions, so its public key is known"
  for: [what, notes]
- id: key-mints
  call: "0x666d875c600aa06ac1cf15641361dec3b00432ef"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000005f5e100"
  from: "0x413090181901977127720326058aa0514f8da349"
  is: "0x"
  says: "that key alone mints BTSE to a stranger"
  for: [what, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/BTSE.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/TenA.t.sol"
  says: "the test that made it"
  for: [notes]
- id: paid-in
  tx: "0x184fad82f6d88f1d966161eb85c2bf3d62e879fe8b9f281b1c79fd6153e15c80"
  to: "0x62afc793b2ad49c74cf8572a50e69242f5900794"
  ok: true
  says: "0x2c3d23d3 pays 0.001 ETH into this Safe"
  for: [whose, notes]
- id: payer-funded
  tx: "0xf170efcf63ac1ce6020fd9bb5da6fd2717346a69a1bc339e287d8db0822fb5fe"
  to: "0x2c3d23d31f43dcd75d9623254caa62e5c9df7351"
  ok: true
  says: "0x8810bf9a sends that account its first ETH"
  for: [whose, notes]
- id: creator-funded
  tx: "0x5c2f673705e405ed782a7e2358f0296917f665e2c9993a1564cfa4584fc60bcc"
  to: "0xd5de88db26e9b25cec020b7b5df32cd74a8cd3f8"
  ok: true
  says: "0x8810bf9a sends the creator of BTSE its first ETH too"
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

This Safe may mint BTSE, the BTSE Token. It obeys two of its four ECDSA keys. A quantum attacker who derives two mints without limit, at once, at every holder's expense. Few trade on Ethereum: market sales bring about $53. One other plain key can do the same.

## Evidence

- [This Safe](https://etherscan.io/address/0x62afc793b2ad49c74cf8572a50e69242f5900794#readProxyContract) needs two of its four owners, all plain ECDSA keys without code.
- [BTSE](https://etherscan.io/address/0x666d875c600aa06ac1cf15641361dec3b00432ef#readContract) counts this Safe among its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/BTSE.txt), two test keys mint 1.5 trillion BTSE and sell them in the pools. One is refused.

## Reviewer notes

### Mechanism

The forged owners sign one order to mint. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 170 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x34cfac646f301356faa8b21e94227e3583fe3f5f
- Sourcify for 0x62afc793b2ad49c74cf8572a50e69242f5900794: verified, name Proxy
- Sourcify for 0x34cfac646f301356faa8b21e94227e3583fe3f5f: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $2
- `value.usd` is what the Safe holds: $2.
- Market sales, not counted in `value.usd`: new BTSE sold in the exchange pools pay 53.12 USDT in the run. Every Uniswap pool of BTSE against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take BTSE were not run.
- Ceiling: new BTSE have no limit beside the 150,000,000 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: three of the four owners have sent transactions.
- Fewest keys: one. The plain key 0x41309018 is an admin and a minter of BTSE, and mints alone (key-admin, key-minter, key-mints). To close the door, that key's roles have to go too, not only the Safe's owners.
- Who paid in: 0.001 ETH for gas from 0x2c3d23d3. The account that gave that one its first ETH also gave the creator of BTSE its first (paid-in, payer-funded, creator-funded). `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
