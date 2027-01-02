---
id: safeproxy-478ab16b-admin-owner-keys
format: 2
title: "Three forged keys can replace XLA's code and take any holder's tokens"
status: candidate
severity: MEDIUM
justification: "Three forged keys rewrite XLA at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  name: "SafeProxy"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x478ab16b3129698623094a06c40ad7715cccd92a#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 8
  whose: operator
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes32,bytes)."
evidence_level: executed
checks:
- id: exec
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 147
  has: checkSignatures(msg.sender, txHash, signatures);
  says: execTransaction checks the owners' signatures over the transaction hash
  for: [what, justification]
- id: exec-call
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 180
  has: success = execute(to, value, data, operation,
  says: then it executes whatever call or delegatecall the owners signed
  for: [what, justification]
- id: ecdsa
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 336
  has: currentOwner = ecrecover(dataHash, uint8(v), r, s);
  says: an owner's signature is recovered with ECDSA
  for: [what, evidence-1, justification]
- id: ethsign
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 332
  has: currentOwner = ecrecover(keccak256(abi.encodePacked(
  says: an eth_sign signature is recovered with ECDSA too
  for: [evidence-1, notes]
- id: isowner
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 338
  has: owners[currentOwner] == address(0)
  says: each recovered or named address must be an owner
  for: [what, evidence-1, justification]
- id: approve
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 328
  has: if (executor != currentOwner && approvedHashes[currentOwner][dataHash] == 0)
  says: an owner also counts if it sends the transaction or approved the hash on-chain
  for: [notes]
- id: erc1271
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 270
  has: ISignatureValidator(owner).isValidSignature(dataHash, contractSignature) != EIP1271_MAGIC_VALUE
  says: a contract owner is asked through isValidSignature(bytes32,bytes) with the full signature
  for: [action, justification, notes]
- id: magic
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/interfaces/ISignatureValidator.sol
  line: 7
  has: bytes4 internal constant EIP1271_MAGIC_VALUE = 0x1626ba7e;
  says: the answer it wants is the final ERC-1271 magic value
  for: [action, notes]
- id: magic-code
  bytecode: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  has: 631626ba7e
  says: the singleton's code holds the final ERC-1271 selector
  for: [action, notes]
- id: legacy-absent
  bytecode: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  has: 20c13b0b
  absent: true
  says: the singleton's code does not hold the legacy isValidSignature(bytes,bytes) value
  for: [action, notes]
- id: swap
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/base/OwnerManager.sol
  lines:
  - 90
  - 102
  has: owners[newOwner] = owners[oldOwner]; owners[prevOwner] = newOwner; owners[oldOwner] = address(0);
  says: swapOwner puts a new owner in place of an old one
  for: [action, justification]
- id: swap-auth
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/base/OwnerManager.sol
  line: 90
  has: function swapOwner(address prevOwner, address oldOwner, address newOwner) public override authorized
  says: swapOwner is authorized only
  for: [action]
- id: self
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/common/SelfAuthorized.sol
  line: 12
  has: if (msg.sender != address(this)) revertWithError("GS031");
  says: authorized functions run only when the Safe calls itself, that is through an owner-approved transaction
  for: [action, justification]
- id: threshold
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  fn: "getOwners()(address[])"
  is: ["0x5d26dac9b095242edf7c51c6778bbcfec5df99f3", "0x8a43223cd525174f5fe238e6309c7c55e0c5041a", "0x23aac2085f2cbccc3c21907081aefd46da5faf2b", "0x73c0f4200689114be0684a334cb52766a1e7f589", "0x378b4b7ff1e6172b861cf4f7c8c43bd4fda1a7de"]
  says: "the five owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x5d26dac9b095242edf7c51c6778bbcfec5df99f3"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x5d26dac9b095242edf7c51c6778bbcfec5df99f3"
  min: 1
  says: "this key has sent 1 transaction, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0x8a43223cd525174f5fe238e6309c7c55e0c5041a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3
  code: "0x23aac2085f2cbccc3c21907081aefd46da5faf2b"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x23aac2085f2cbccc3c21907081aefd46da5faf2b"
  min: 4
  says: "this key has sent 4 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0x73c0f4200689114be0684a334cb52766a1e7f589"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0x73c0f4200689114be0684a334cb52766a1e7f589"
  min: 2
  says: "this key has sent 2 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x378b4b7ff1e6172b861cf4f7c8c43bd4fda1a7de"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x378b4b7ff1e6172b861cf4f7c8c43bd4fda1a7de"
  min: 1
  says: "this key has sent 1 transaction, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  fn: "nonce()(uint256)"
  is: 7
  says: "the Safe has run 7 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  fn: "VERSION()(string)"
  is: "1.5.0"
  says: "the Safe runs version 1.5.0"
  for: [notes]
- id: singleton
  storage: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  slot: "0x0"
  is: "0x000000000000000000000000ff51a5898e281db6dfc7855790607438df2ca44b"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000005d26dac9b095242edf7c51c6778bbcfec5df99f3000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000005d26dac9b095242edf7c51c6778bbcfec5df99f3000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xa24c70209c857cb5a5a0ff0758a6f50000233d2f"
  fn: "symbol()(string)"
  is: "XLA"
  says: "the token is XLA"
  for: [what, notes]
- id: token-name
  call: "0xa24c70209c857cb5a5a0ff0758a6f50000233d2f"
  fn: "name()(string)"
  is: "Xsolla Gas"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xa24c70209c857cb5a5a0ff0758a6f50000233d2f"
  fn: "totalSupply()(uint256)"
  is: 1000000000000000000000000000
  says: "1,000,000,000 XLA exist"
  for: [what, notes]
- id: pa-owner
  call: "0x363e65bcb747507c90498a39acdc3893cf774708"
  fn: "owner()(address)"
  is: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  says: "this Safe owns the contract that replaces XLA's code"
  for: [what, evidence-2, justification, notes]
- id: pa-slot
  storage: "0xa24c70209c857cb5a5a0ff0758a6f50000233d2f"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x000000000000000000000000363e65bcb747507c90498a39acdc3893cf774708"
  says: "and XLA names that contract as its admin"
  for: [what, evidence-2, justification, notes]
- id: upgrade
  call: "0x363e65bcb747507c90498a39acdc3893cf774708"
  data: "0x9623609d000000000000000000000000a24c70209c857cb5a5a0ff0758a6f50000233d2f000000000000000000000000f05296c01a75a499ec8bd292de8e7e8d09b0663a00000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000000"
  from: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  is: "0x"
  says: "called by this Safe, it accepts an order to set XLA's code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other
  call: "0x363e65bcb747507c90498a39acdc3893cf774708"
  data: "0x9623609d000000000000000000000000a24c70209c857cb5a5a0ff0758a6f50000233d2f000000000000000000000000f05296c01a75a499ec8bd292de8e7e8d09b0663a00000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  data: "0x6a761202000000000000000000000000363e65bcb747507c90498a39acdc3893cf77470800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000849623609d000000000000000000000000a24c70209c857cb5a5a0ff0758a6f50000233d2f000000000000000000000000f05296c01a75a499ec8bd292de8e7e8d09b0663a000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c35ad6cfef1662abcc42c9f393a0dfea89de5cb3ac01a4de6ec2313834d377d02d25c9b486133889c391192a364b530ca67afd2d5792d03fcf4559411ff117a4141b74e0a40aaa0d1511dde7a7e181ad7311bae40c75e2fb691a0b4c285ad582a3cc0aedc318bfd522c057715ecf79cea2467fb9c15e96c46d0c17a8a886fda128481c8c197565f0ab8d3490a28053980a722befcbc4e9f3055276f2489246c35eeafb73e7914d8465e31631e700d89b974b2047afa244643b9ca06a45defa33b77c6a1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x478ab16b3129698623094a06c40ad7715cccd92a":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order to set XLA's code goes through"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  data: "0x6a761202000000000000000000000000363e65bcb747507c90498a39acdc3893cf77470800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000849623609d000000000000000000000000a24c70209c857cb5a5a0ff0758a6f50000233d2f000000000000000000000000f05296c01a75a499ec8bd292de8e7e8d09b0663a000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c35ad6cfef1662abcc42c9f393a0dfea89de5cb3ac01a4de6ec2313834d377d02d25c9b486133889c391192a364b530ca67afd2d5792d03fcf4559411ff117a4141b74e0a40aaa0d1511dde7a7e181ad7311bae40c75e2fb691a0b4c285ad582a3cc0aedc318bfd522c057715ecf79cea2467fb9c15e96c46d0c17a8a886fda128481c8c197565f0ab8d3490a28053980a722befcbc4e9f3055276f2489246c35eeafb73e7914d8465e31631e700d89b974b2047afa244643b9ca06a45defa33b77c6a1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x478ab16b3129698623094a06c40ad7715cccd92a"
  data: "0x6a761202000000000000000000000000363e65bcb747507c90498a39acdc3893cf77470800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000849623609d000000000000000000000000a24c70209c857cb5a5a0ff0758a6f50000233d2f000000000000000000000000f05296c01a75a499ec8bd292de8e7e8d09b0663a000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c35ad6cfef1662abcc42c9f393a0dfea89de5cb3ac01a4de6ec2313834d377d02d25c9b486133889c391192a364b530ca67afd2d5792d03fcf4559411ff117a4141b74e0a40aaa0d1511dde7a7e181ad7311bae40c75e2fb691a0b4c285ad582a3cc0aedc318bfd522c057715ecf79cea2467fb9c15e96c46d0c17a8a886fda128481c8c197565f0ab8d3490a28053980a722befcbc4e9f3055276f2489246c35eeafb73e7914d8465e31631e700d89b974b2047afa244643b9ca06a45defa33b77c6a1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x478ab16b3129698623094a06c40ad7715cccd92a":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/dfd855aaff65a072533b865de8b588ca948d7444/token-controllers/runs/XLA.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/dfd855aaff65a072533b865de8b588ca948d7444/token-controllers/runs/Seven.t.sol"
  says: "the test that made it"
  for: [notes]
- id: paid-in
  tx: "0x1f8c9867c43b8703949711f6ee8dafcb5728d33892eeb612fd9ae4fd537e93c8"
  to: "0xa9d1e08c7793af67e9d92fe308d5697fb81d3e43"
  ok: true
  says: "a wallet that pays many accounts sends this Safe 0.005 ETH"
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

This Safe can replace the code of XLA, the token of Xsolla. It obeys three of its five ECDSA keys. A quantum attacker who derives three takes any holder's XLA and writes itself new ones without limit, at once. Few trade on Ethereum: market sales bring about $86.

## Evidence

- [This Safe](https://etherscan.io/address/0x478ab16b3129698623094a06c40ad7715cccd92a#readProxyContract) needs three of its five owners, all plain ECDSA keys without code.
- [The contract](https://etherscan.io/address/0x363e65bcb747507c90498a39acdc3893cf774708#readContract) that replaces the code of [XLA](https://etherscan.io/address/0xa24c70209c857cb5a5a0ff0758a6f50000233d2f#readProxyContract) is owned by this Safe.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/dfd855aaff65a072533b865de8b588ca948d7444/token-controllers/runs/XLA.txt), three test keys replace the code, take a holder's 395.0 million XLA and sell new ones. Two are refused.

## Reviewer notes

### Mechanism

The Safe owns the ProxyAdmin 0x363e65bc, which alone can change XLA's code. The forged owners sign one order that puts their own code in XLA's place. That code keeps XLA working and adds two functions only the attacker can call: one writes new tokens to any account, the other moves any holder's tokens.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 123 bytes
- Sourcify for 0x478ab16b3129698623094a06c40ad7715cccd92a: verified, name SafeProxy
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $8
- `value.usd` is what the Safe holds: $8.
- Market sales, not counted in `value.usd`: new XLA sold in the exchange pools pay 43.60 USDT, 42.78 USDC in the run. Every Uniswap pool of XLA against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take XLA were not run.
- Ceiling: all 1,000,000,000 XLA in existence are within reach, and new ones without limit. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: four of the five owners have sent transactions.
- The Safe also gives out the roles of XLA. Naming a minter makes no new tokens today: the supply is at the cap in the code, and a mint by a named minter was refused in a run (XLA_role.txt). New code has no such cap.
- Who paid in: 0.005 ETH for gas from 0xa9d1e08c, a wallet that pays many accounts and isn't tied to the owners (paid-in).
- The Safe takes no deposits: what it holds is the owners' to spend, so `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
