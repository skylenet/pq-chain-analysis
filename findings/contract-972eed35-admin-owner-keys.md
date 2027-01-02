---
id: contract-972eed35-admin-owner-keys
format: 2
title: "Six forged owner keys can take over WBTC's minting from this 6-of-10 wallet"
status: confirmed
severity: MEDIUM
justification: "Six forged owner keys give any order, a new minter too; the owners can be replaced by post-quantum accounts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x972eed35781f09987a5c40f761f6a24623c570de"
  name: "MultiSigWalletWithDailyLimit"
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x972eed35781f09987a5c40f761f6a24623c570de#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Replace the owners with post-quantum accounts that confirm by calling, and put a delay before WBTC's factory can be changed."
evidence_level: executed
checks:
- id: same-code
  call: "0x000000000000000000000000000000000000c0de"
  data: "0x000000000000000000000000972eed35781f09987a5c40f761f6a24623c570de"
  override: {"0x000000000000000000000000000000000000c0de": {"code": "0x600035803b8060006000843c60205b8036111561002b57806020013563ffffffff82353760400161000e565b5060002060005260206000f3"}}
  is: "0x71ad179f924d3ce55a61d22204d28bffc8a2555f946610a0ac80e9fdf52bf14a"
  says: "this wallet's code hashes to this"
  for: [name, notes]
- id: same-code-twin
  call: "0x000000000000000000000000000000000000c0de"
  data: "0x0000000000000000000000002d579b8620203fee4de30581967de8511977d4a0"
  override: {"0x000000000000000000000000000000000000c0de": {"code": "0x600035803b8060006000843c60205b8036111561002b57806020013563ffffffff82353760400161000e565b5060002060005260206000f3"}}
  is: "0x71ad179f924d3ce55a61d22204d28bffc8a2555f946610a0ac80e9fdf52bf14a"
  says: "so does the code of the verified contract that Etherscan gives as its Similar Match"
  for: [name, notes]
- id: name-twin
  source: "0x2d579b8620203fee4de30581967de8511977d4a0"
  file: "MultiSigWalletWithDailyLimit.sol"
  line: 420
  has: "contract MultiSigWalletWithDailyLimit is MultiSigWallet {"
  says: "the contract's name in its verified source, which is that of the same code at another address"
  for: [name]
- id: required
  call: "0x972eed35781f09987a5c40f761f6a24623c570de"
  fn: "required()(uint256)"
  is: 6
  says: "six owners must confirm"
  for: [what, evidence-1, justification, notes]
- id: owners
  call: "0x972eed35781f09987a5c40f761f6a24623c570de"
  fn: "getOwners()(address[])"
  is: ["0x512fce9b07ce64590849115ee6b32fd40ec0f5f3", "0x157b1e5ba2302308461f64a8606f2d5970df129e", "0xcbf19d8f01146e3ec89aed604485fabefa66b268", "0x65ce9dc44591d3b35c6c47b0a42baeb7191a9d11", "0xa9e777d56c0ad861f6a03967e080e767ad8d39b6", "0xd00e0079b8cab524f3fa20ea879a7736e512a5fc", "0x0940c5bcaae6e9fbd22e869c2a3cd7a21604ed8d", "0xd3a12abee178795b9ef94791168826933d9f08d4", "0xa2f5e57800da954be440fcafcb02bf2b3fb5adb7", "0x7e25156df6cfc563b5811ef7214d092e660483c8"]
  says: "of these ten"
  for: [what, evidence-1, action, notes]
- id: owner-1
  code: "0x512fce9b07ce64590849115ee6b32fd40ec0f5f3"
  is: empty
  says: "owner 1 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-1-sent
  nonce: "0x512fce9b07ce64590849115ee6b32fd40ec0f5f3"
  is: 9949
  says: "owner 1 has sent transactions, so its public key is known"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x157b1e5ba2302308461f64a8606f2d5970df129e"
  is: contract
  says: "owner 2 is a contract"
  for: [notes]
- id: owner-3
  code: "0xcbf19d8f01146e3ec89aed604485fabefa66b268"
  is: empty
  says: "owner 3 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-3-sent
  nonce: "0xcbf19d8f01146e3ec89aed604485fabefa66b268"
  is: 18
  says: "owner 3 has sent transactions, so its public key is known"
  for: [what, evidence-1, notes]
- id: owner-4
  code: "0x65ce9dc44591d3b35c6c47b0a42baeb7191a9d11"
  is: contract
  says: "owner 4 is a contract"
  for: [notes]
- id: owner-5
  code: "0xa9e777d56c0ad861f6a03967e080e767ad8d39b6"
  is: contract
  says: "owner 5 is a contract"
  for: [notes]
- id: owner-4-need
  call: "0x65ce9dc44591d3b35c6c47b0a42baeb7191a9d11"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "owner 4, a Safe, needs three signatures of its own"
  for: [notes]
- id: owner-5-need
  call: "0xa9e777d56c0ad861f6a03967e080e767ad8d39b6"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "owner 5, a Safe, needs two signatures of its own"
  for: [notes]
- id: owner-2-sender
  source: "0x157b1e5ba2302308461f64a8606f2d5970df129e"
  file: "WalletSimple.sol"
  line: 128
  has: ") public onlySigner {"
  says: "owner 2, BitGo's WalletSimple, acts only when one of its signers sends the order"
  for: [notes]
- id: owner-2-second
  source: "0x157b1e5ba2302308461f64a8606f2d5970df129e"
  file: "WalletSimple.sol"
  lines: [220, 227]
  has: "if (otherSigner == msg.sender) {"
  says: "and it needs a second signer's signature, not the sender's own"
  for: [notes]
- id: owner-4-signers
  call: "0x65ce9dc44591d3b35c6c47b0a42baeb7191a9d11"
  fn: "getOwners()(address[])"
  is: ["0x8f6f24775c010659069f2d62ad7178bd91531ce7", "0x157629ffc90482eac03bb2789f4ac765cf0dd342", "0xe062e7d123ac8df480c56147f911144f55c10f88", "0x326377a6b92ec69acbbfe2de1eb1d7c9008e4c89", "0x70f87d35ee377ecf33b1597f97a598cebcbc05d0"]
  says: "owner 4's five signers, none of them an owner of this wallet"
  for: [notes]
- id: owner-5-signers
  call: "0xa9e777d56c0ad861f6a03967e080e767ad8d39b6"
  fn: "getOwners()(address[])"
  is: ["0x45d11217458aee68a4d976a8f17e2e24fc5898a1", "0x320e8965d27522e64d134470264a9b4debc4c89d", "0x329c54289ff5d6b7b7dae13592c6b1eda1543ed4", "0xb647055a9915bf9c8021a684e175a353525b9890", "0x8659d0bb123da6d16d9394c7838ba286c2207d0e"]
  says: "owner 5's five signers, none of them an owner of this wallet"
  for: [notes]
- id: owner-2-signer-1
  call: "0x157b1e5ba2302308461f64a8606f2d5970df129e"
  fn: "signers(uint256)(address)"
  args: [0]
  is: "0x002b4cf02f7620d92558a801dc8acbc5472e5e7f"
  says: "owner 2's first signer, not an owner of this wallet"
  for: [notes]
- id: owner-2-signer-2
  call: "0x157b1e5ba2302308461f64a8606f2d5970df129e"
  fn: "signers(uint256)(address)"
  args: [1]
  is: "0x54834a3ec1d9560c82708e0d020456384c0ffe56"
  says: "its second signer, not an owner of this wallet"
  for: [notes]
- id: owner-2-signer-3
  call: "0x157b1e5ba2302308461f64a8606f2d5970df129e"
  fn: "signers(uint256)(address)"
  args: [2]
  is: "0x7ae2ccba98e20daa6f6271cdf97a79c0274856f7"
  says: "its third signer, not an owner of this wallet"
  for: [notes]
- id: owner-2-three
  call: "0x157b1e5ba2302308461f64a8606f2d5970df129e"
  fn: "signers(uint256)(address)"
  args: [3]
  reverts: true
  says: "it has only those three signers"
  for: [notes]
- id: owner-6
  code: "0xd00e0079b8cab524f3fa20ea879a7736e512a5fc"
  is: empty
  says: "owner 6 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-6-sent
  nonce: "0xd00e0079b8cab524f3fa20ea879a7736e512a5fc"
  is: 287
  says: "owner 6 has sent transactions, so its public key is known"
  for: [what, evidence-1, notes]
- id: owner-7
  code: "0x0940c5bcaae6e9fbd22e869c2a3cd7a21604ed8d"
  is: empty
  says: "owner 7 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-7-sent
  nonce: "0x0940c5bcaae6e9fbd22e869c2a3cd7a21604ed8d"
  is: 16
  says: "owner 7 has sent transactions, so its public key is known"
  for: [what, evidence-1, notes]
- id: owner-8
  code: "0xd3a12abee178795b9ef94791168826933d9f08d4"
  is: empty
  says: "owner 8 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-8-sent
  nonce: "0xd3a12abee178795b9ef94791168826933d9f08d4"
  is: 3
  says: "owner 8 has sent transactions, so its public key is known"
  for: [what, evidence-1, notes]
- id: owner-9
  code: "0xa2f5e57800da954be440fcafcb02bf2b3fb5adb7"
  is: empty
  says: "owner 9 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-9-sent
  nonce: "0xa2f5e57800da954be440fcafcb02bf2b3fb5adb7"
  is: 4
  says: "owner 9 has sent transactions, so its public key is known"
  for: [what, evidence-1, notes]
- id: owner-10
  code: "0x7e25156df6cfc563b5811ef7214d092e660483c8"
  is: empty
  says: "owner 10 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-10-sent
  nonce: "0x7e25156df6cfc563b5811ef7214d092e660483c8"
  is: 3
  says: "owner 10 has sent transactions, so its public key is known"
  for: [what, evidence-1, notes]
- id: wbtc-owner
  call: "0x2260fac5e5542a773aa44fbcfedf7c193bc2c599"
  fn: "owner()(address)"
  is: "0xca06411bd7a7296d7dbdd0050dfc846e95febeb7"
  says: "this contract owns WBTC and may mint it"
  for: [what, evidence-2, notes]
- id: controller-owner
  call: "0xca06411bd7a7296d7dbdd0050dfc846e95febeb7"
  fn: "owner()(address)"
  is: "0x972eed35781f09987a5c40f761f6a24623c570de"
  says: "and the wallet owns that contract"
  for: [what, evidence-2, justification, notes]
- id: factory-now
  call: "0xca06411bd7a7296d7dbdd0050dfc846e95febeb7"
  fn: "factory()(address)"
  is: "0xe5a5f138005e19a3e6d0fe68b039397eeef2322b"
  says: "today this factory is the only one that may order a mint"
  for: [what, notes]
- id: may-mint
  source: "0xca06411bd7a7296d7dbdd0050dfc846e95febeb7"
  file: "Controller.sol"
  line: 767
  has: "function mint(address to, uint amount) external onlyFactory returns (bool)"
  says: "the contract mints for its factory only"
  for: [what, evidence-2, notes]
- id: new-factory
  call: "0xca06411bd7a7296d7dbdd0050dfc846e95febeb7"
  data: "0x5bb478080000000000000000000000009999999999999999999999999999999999999999"
  from: "0x972eed35781f09987a5c40f761f6a24623c570de"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "the wallet can name a new factory in one call"
  for: [what, evidence-3, justification, notes]
- id: new-factory-stranger
  call: "0xca06411bd7a7296d7dbdd0050dfc846e95febeb7"
  data: "0x5bb478080000000000000000000000009999999999999999999999999999999999999999"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [notes]
- id: replace-owner
  call: "0x972eed35781f09987a5c40f761f6a24623c570de"
  data: "0xe20056e6000000000000000000000000512fce9b07ce64590849115ee6b32fd40ec0f5f3000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x972eed35781f09987a5c40f761f6a24623c570de"
  is: "0x"
  says: "the wallet can put a contract in an owner's place"
  for: [action, justification]
- id: supply
  call: "0x2260fac5e5542a773aa44fbcfedf7c193bc2c599"
  fn: "totalSupply()(uint256)"
  is: 11748462297102
  says: "there are 117,484.62 WBTC"
  for: [notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/0edc5d8519df4f0545be6c000c0485d469494a6f/token-controllers/five/run.txt"
  says: "the run on a fork: the new factory mints 1 million WBTC, and one key fewer does nothing"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/0edc5d8519df4f0545be6c000c0485d469494a6f/token-controllers/five/Ctrl.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: read
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/0edc5d8519df4f0545be6c000c0485d469494a6f/token-controllers/five/README.md"
  says: "the supply, its price or why there is none, and the path step by step"
  for: [notes]
sources:
- who: "parithosh:01a25a43-beea, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews:
- who: "skylenet:T-01a2d5ac-5df6-745c-addc-55cae3f229e9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: All 40 checks re-read as stated at block 26,740,000. A 6-of-10 MultiSigWalletWithDailyLimit whose seven plain owners have all signed; its three contract owners need 3, 2 and 2 signers of their own, none a plain owner, so six keys is the fewest. It owns WBTC's controller, whose setFactory passes from it and is refused for a stranger, and the run mints with six and does nothing with five. The name is read from 0x2d579b86, whose runtime code hashes the same. The one failed fact, contract.code read as verified on Routescan, is Routescan serving the Similar Match's source; Etherscan shows only a Similar Match, so bytecode stays, as the census ruled on #7612 (8311278464)."
  claims: "275b31e75c5e51b836229b0623434337cc8277c0bd982ba170d037111e0e767e"
related: [wbtc-2260fac5-custodian-keys]
---

## What happens

This wallet owns the contract that mints WBTC. It obeys six of its ten owners, seven of them ECDSA keys. A quantum attacker who derives six can at once name himself the one who orders mints, and make any amount. Another wallet needs fewer: two custodian keys and one merchant's also mint WBTC.

## Evidence

- [The wallet](https://etherscan.io/address/0x972eed35781f09987a5c40f761f6a24623c570de#readContract) needs six of its ten owners to confirm an order. Seven are plain accounts that have sent transactions.
- [WBTC](https://etherscan.io/address/0x2260fac5e5542a773aa44fbcfedf7c193bc2c599#readContract) is owned by [its controller](https://etherscan.io/address/0xca06411bd7a7296d7dbdd0050dfc846e95febeb7#readContract), which mints for whatever factory the wallet names. No wait applies.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/0edc5d8519df4f0545be6c000c0485d469494a6f/token-controllers/five/run.txt), six owners' accounts name a new factory, and it mints 1 million WBTC. With five nothing happens, and a stranger is refused.

## Reviewer notes

### Mechanism

The wallet counts an owner's confirmation by who sends the transaction. A forged key signs such a transaction from the owner's account. At the sixth confirmation the wallet calls the controller's setFactory, and the controller then mints for the new factory. There is no wait.

Rating: owners replace owners, by an order of the wallet itself, and a new owner with code can confirm by calling. So they can move to post-quantum accounts without a protocol change: MEDIUM.

### Checks

- **The fewest keys are not here.** The custodian's wallet needs two of three signers, and with one merchant's key they mint WBTC: three keys (wbtc-2260fac5-custodian-keys). What six keys of this wallet add: they put a new factory in place, so that neither the custodian nor a merchant counts any more.
- `value.usd` is $0: the wallet holds nothing our tool prices. **The WBTC it can have minted are not held and not counted.** Holders could lose up to the token's supply, 117,484.62 WBTC, $5.66 billion at DefiLlama's price for the block's time, $48,211. That is a ceiling and not what an attacker gets.
- Three owners are contracts: two Safes that need three and two signatures (owner-4-need, owner-5-need), and an old BitGo wallet that needs two, the sender's and another signer's (owner-2-sender, owner-2-second). None of their signers is one of the plain owners. So six plain keys is the fewest.
- The run sends each confirmation from a real owner's account, which stands for a transaction signed with its forged key.
- The wallet's own code isn't verified at this address. Etherscan shows it only as a Similar Match of 0x2d579b86, a verified MultiSigWalletWithDailyLimit, and the two codes are the same (same-code, same-code-twin), so the name is read there (name-twin). Its behaviour is taken from calls and the run, not from source lines.

### History

- 2027-01-02: filed for #7194, from the search of who controls the large tokens.
- 2027-01-02: the contract owners' own thresholds and signers read: none is a plain owner, so six keys is the fewest (#7612).
- 2027-01-02: contract.name filled in from the source of the contract with the same code (#7612).
