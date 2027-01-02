---
id: safeproxy-e0cc781b-admin-owner-keys
format: 2
title: "Three forged keys can mint GEN without limit"
status: candidate
severity: MEDIUM
justification: "Three forged keys mint GEN at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  name: "SafeProxy"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe0cc781bc75a955eceb7138a3856b07a31587272#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 6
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
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  fn: "getOwners()(address[])"
  is: ["0xfe939442939705ca219681a8ec5c71485a4e4c5b", "0x7f1285fb959597364959deb94c2062e2f16dbf7f", "0xfd315aea9f328a6c5fc70d9853369bfd814af807", "0x5250a8be9dd56a5d84ebb44dea062bbda51ab0ca", "0x8efe06fd8d64745f1099f6b85bf3d17f94e9519a"]
  says: "the five owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0xfe939442939705ca219681a8ec5c71485a4e4c5b"
  is: contract
  says: "this owner is a contract"
  for: [what, evidence-1, notes]
- id: owner-1-need
  call: "0xfe939442939705ca219681a8ec5c71485a4e4c5b"
  fn: "getThreshold()(uint256)"
  is: 1
  says: "a Safe that needs one signature"
  for: [what, evidence-1, notes]
- id: owner-1-owners
  call: "0xfe939442939705ca219681a8ec5c71485a4e4c5b"
  fn: "getOwners()(address[])"
  is: ["0x4740ad9b03e5e7b3b3d29c623b1be842f93542e3", "0x869efbd668f5a1b9dd599b6d4033c229d97c83ac", "0xddbb536e94a57e8e34844d7be12fb44626f414eb", "0x7443cb5e3b937f37c686bd063136ff7e14611dd9"]
  says: "of its four owners"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0xfe939442939705ca219681a8ec5c71485a4e4c5b"
  min: 1
  says: "this key has sent 1 transaction, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0x7f1285fb959597364959deb94c2062e2f16dbf7f"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x7f1285fb959597364959deb94c2062e2f16dbf7f"
  min: 10
  says: "this key has sent 10 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0xfd315aea9f328a6c5fc70d9853369bfd814af807"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4
  code: "0x5250a8be9dd56a5d84ebb44dea062bbda51ab0ca"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0x5250a8be9dd56a5d84ebb44dea062bbda51ab0ca"
  min: 1
  says: "this key has sent 1 transaction, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x8efe06fd8d64745f1099f6b85bf3d17f94e9519a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: nonce
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  fn: "nonce()(uint256)"
  is: 11
  says: "the Safe has run 11 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  fn: "VERSION()(string)"
  is: "1.5.0"
  says: "the Safe runs version 1.5.0"
  for: [notes]
- id: singleton
  storage: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  slot: "0x0"
  is: "0x000000000000000000000000ff51a5898e281db6dfc7855790607438df2ca44b"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000fe939442939705ca219681a8ec5c71485a4e4c5b000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000fe939442939705ca219681a8ec5c71485a4e4c5b000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x4242424228c275c5b44e24c53f081e9246025a2f"
  fn: "symbol()(string)"
  is: "GEN"
  says: "the token is GEN"
  for: [what, notes]
- id: token-name
  call: "0x4242424228c275c5b44e24c53f081e9246025a2f"
  fn: "name()(string)"
  is: "GenLayer"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x4242424228c275c5b44e24c53f081e9246025a2f"
  fn: "totalSupply()(uint256)"
  is: 4200000000000000000000000000
  says: "4,200,000,000 GEN exist"
  for: [what, notes]
- id: minter
  call: "0x4242424228c275c5b44e24c53f081e9246025a2f"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6", "0xe0cc781bc75a955eceb7138a3856b07a31587272"]
  is: true
  says: "this Safe is a minter of GEN"
  for: [what, evidence-2, justification, notes]
- id: mint
  call: "0x4242424228c275c5b44e24c53f081e9246025a2f"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  is: "0x"
  says: "called by this Safe, GEN mints a token to a stranger"
  for: [what, evidence-2, justification, notes]
- id: mint-other
  call: "0x4242424228c275c5b44e24c53f081e9246025a2f"
  data: "0x40c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a7640000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  data: "0x6a7612020000000000000000000000004242424228c275c5b44e24c53f081e9246025a2f0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c37d926cd591883f14bb680db6187fd2e03403c7116c38430b1f62231d0babac5d465ded065b08f75026a0584280d405b89c04143e8e7570ea89a03ed5a9699a4a1b3a2a49a8430a953c41a7bcf21d32a77ab2e1013530a7d285d20a86732433dc310b095925589df738690f0b2890095e91a49c64dbc79ac2532b3337b1137d39161cf4e465282bfeba260fbea159d7d37938452e7abdc79f25ff6e3d77345249c50e701d124d6f3c7e0e4a762ce9ca1c08d6dcca058d80e41f07faaf05fff52bdcdc1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xe0cc781bc75a955eceb7138a3856b07a31587272":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order mints GEN to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  data: "0x6a7612020000000000000000000000004242424228c275c5b44e24c53f081e9246025a2f0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c37d926cd591883f14bb680db6187fd2e03403c7116c38430b1f62231d0babac5d465ded065b08f75026a0584280d405b89c04143e8e7570ea89a03ed5a9699a4a1b3a2a49a8430a953c41a7bcf21d32a77ab2e1013530a7d285d20a86732433dc310b095925589df738690f0b2890095e91a49c64dbc79ac2532b3337b1137d39161cf4e465282bfeba260fbea159d7d37938452e7abdc79f25ff6e3d77345249c50e701d124d6f3c7e0e4a762ce9ca1c08d6dcca058d80e41f07faaf05fff52bdcdc1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  data: "0x6a7612020000000000000000000000004242424228c275c5b44e24c53f081e9246025a2f0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004440c10f1900000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000de0b6b3a76400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c37d926cd591883f14bb680db6187fd2e03403c7116c38430b1f62231d0babac5d465ded065b08f75026a0584280d405b89c04143e8e7570ea89a03ed5a9699a4a1b3a2a49a8430a953c41a7bcf21d32a77ab2e1013530a7d285d20a86732433dc310b095925589df738690f0b2890095e91a49c64dbc79ac2532b3337b1137d39161cf4e465282bfeba260fbea159d7d37938452e7abdc79f25ff6e3d77345249c50e701d124d6f3c7e0e4a762ce9ca1c08d6dcca058d80e41f07faaf05fff52bdcdc1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xe0cc781bc75a955eceb7138a3856b07a31587272":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: owners-signed
  tx: "0x1a52c6e415f54bcbe596e7053b7541100f0a2e1a61f8bc5430464cb97cdcccba"
  to: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  ok: true
  says: "an order of this Safe that a third owner signed, which shows its public key"
  for: [what, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/GEN.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/TenA.t.sol"
  says: "the test that made it"
  for: [notes]
- id: owner-3-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x093e6177884c9a91abbedbd1a2bf911c048b6fd59bee6448147d4cd42d17d49d000000000000000000000000000000000000000000000000000000000000001c269b89ca6f8d67edf9f2138829cb7b36218bf84ccd25fbd93aaa19e3c4a0fa8a637b3bdc834768881370c0cb2ce57eb47e9f34b59c650172961add192c4c2ccf"
  is: "0x000000000000000000000000fd315aea9f328a6c5fc70d9853369bfd814af807"
  says: "this owner signed the order of transaction 0x1a52c6e4, so its public key is known"
  for: [what, notes]
- id: paid-in
  tx: "0x3c6efdae3e9e19f40d19e25e18ce8c1415509ab68e6b7cd118c834edc01fae60"
  to: "0xe0cc781bc75a955eceb7138a3856b07a31587272"
  ok: true
  says: "0xd605b368 pays 0.005 ETH into this Safe"
  for: [whose, notes]
- id: payer-funded
  tx: "0x1322696a5306569dbee0da3b19d3d9fbeea48fff9fd5c17c45597ca169e973af"
  to: "0xd605b36837625b35dfc974f96d39e3bc792060aa"
  ok: true
  says: "the account that created GEN had funded that payer"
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

This Safe may mint GEN, the token of GenLayer. It obeys three of its five owners. A quantum attacker who derives three mints without limit, at once, at every holder's expense. Few trade on Ethereum: market sales bring about $15.

## Evidence

- [This Safe](https://etherscan.io/address/0xe0cc781bc75a955eceb7138a3856b07a31587272#readProxyContract) needs three of its five owners: four ECDSA keys and a Safe that obeys one of its four.
- [GEN](https://etherscan.io/address/0x4242424228c275c5b44e24c53f081e9246025a2f#readProxyContract) counts this Safe among its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/GEN.txt), three test keys mint 42.0 trillion GEN and sell them in the pools. Two are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order to mint. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 123 bytes
- Sourcify for 0xe0cc781bc75a955eceb7138a3856b07a31587272: verified, name SafeProxy
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $6
- `value.usd` is what the Safe holds: $6.
- Market sales, not counted in `value.usd`: new GEN sold in the exchange pools pay 15.19 USDC in the run. Every Uniswap pool of GEN against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take GEN were not run.
- Ceiling: new GEN have no limit beside the 4,200,000,000 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: two plain owners have sent transactions, and a third signed the order of this Safe in transaction 0x1a52c6e4, which shows its public key. That is enough.
- One of the five owners is itself a Safe that obeys one of four keys (owner-1-need, owner-1-owners). It counts as one key here.
- Who paid in: 0.005 ETH from 0xd605b368, which the account that created GEN had funded (paid-in, payer-funded), and change that LayerZero returned. `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
