---
id: nxv-6319563f-admin-owner-keys
format: 2
title: "Three forged keys can replace HSK's code and take any holder's tokens"
status: candidate
severity: MEDIUM
justification: "Three forged keys rewrite HSK at once; the wallet can hand HSK's proxy to a contract that checks other signatures."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  name: "NXV"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22#code
  proxy_of: "0x3f99439d9e9bbc961cf3a25ed53309c8c42e14da"
  copies: 1
  family:
  upgradeable:
  admin:
value:
  usd: 2
  whose: operator
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Call HSK's changeOwner to hand its proxy to a wallet that checks post-quantum signatures."
evidence_level: executed
checks:
- id: singleton
  storage: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  slot: "0x0"
  is: "0x0000000000000000000000003f99439d9e9bbc961cf3a25ed53309c8c42e14da"
  says: "slot 0 names the code the wallet runs, whose source is cited"
  for: [proxy_of, evidence-1, notes]
- id: ecdsa
  source: "0x3f99439d9e9bbc961cf3a25ed53309c8c42e14da"
  file: contracts/NXV.sol
  line: 169
  has: "currentOwner = ecrecover(txHash, v, r, s);"
  says: "every approval is an ECDSA signature: there is no other branch"
  for: [what, evidence-1, justification, notes]
- id: member
  source: "0x3f99439d9e9bbc961cf3a25ed53309c8c42e14da"
  file: contracts/NXV.sol
  line: 171
  has: "owners[currentOwner] != address(0)"
  says: "and the signer must be an owner"
  for: [what, evidence-1, notes]
- id: threshold
  call: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three signatures run an order"
  for: [what, evidence-1, justification, notes]
- id: owners
  call: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  fn: "getOwners()(address[])"
  is: ["0x517ccc76ca500b8a666f882df046a40095d1ac96", "0x580d00635068b22b3926cf336ff4b676018ba3fd", "0x90b90a14c571c81e6da1a5b03b6e5fafb7d27a8e", "0x99dc858db29b04c2d8536fec607c605166e13f34", "0xf7b6831036646446c65a42a4c0fe2be1006811b8"]
  says: "the five owners"
  for: [what, evidence-1, notes]
- id: owner-1
  code: "0x517ccc76ca500b8a666f882df046a40095d1ac96"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x580d00635068b22b3926cf336ff4b676018ba3fd"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3
  code: "0x90b90a14c571c81e6da1a5b03b6e5fafb7d27a8e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4
  code: "0x99dc858db29b04c2d8536fec607c605166e13f34"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5
  code: "0xf7b6831036646446c65a42a4c0fe2be1006811b8"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xa671ab4f3e726464fa4e2d4e3018a90060fa2a0209c17144ac95f848e8dab19d000000000000000000000000000000000000000000000000000000000000001c8be4d8f370cc86ddfc3bc8aacd2956b305b0553b55413db48b8a1533454e971055c441e577ba6aefd730fa330daeec95d64dd3cd109742f353a550641d26d017"
  is: "0x000000000000000000000000517ccc76ca500b8a666f882df046a40095d1ac96"
  says: "this owner signed the order of transaction 0xeb6a308a, so its public key is known"
  for: [what, notes]
- id: owner-2-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xa671ab4f3e726464fa4e2d4e3018a90060fa2a0209c17144ac95f848e8dab19d000000000000000000000000000000000000000000000000000000000000001be403bcdc989b206e0d0684090aad8c69db079b200b92114b7eeefcad2ca6be1f322bc2a7eeffefabb399b94db9c04cb1b2797d3244ad9289c7b8f1eddf900728"
  is: "0x000000000000000000000000580d00635068b22b3926cf336ff4b676018ba3fd"
  says: "this owner signed the order of transaction 0xeb6a308a, so its public key is known"
  for: [what, notes]
- id: owner-4-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xa671ab4f3e726464fa4e2d4e3018a90060fa2a0209c17144ac95f848e8dab19d000000000000000000000000000000000000000000000000000000000000001cbccea39a527c9ac7c62d1c63fadbd3b038619258019bdfad6196a07bcc2a75f10ab9315b7c63c80c6c473fdd11fa0e2b3c7152af2814fc56bebc5bc36ac723b5"
  is: "0x00000000000000000000000099dc858db29b04c2d8536fec607c605166e13f34"
  says: "this owner signed the order of transaction 0xeb6a308a, so its public key is known"
  for: [what, notes]
- id: owner-5-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x14761c53674de6219b33735a4063e28dbc320174536a4eaecb4b834f0699378a000000000000000000000000000000000000000000000000000000000000001cec1089684bd20a3853476c5a96b1e8e10fa76b4adb17e7233d4ba43fe790cd2b68f7e32236013d495d93d3a21e69d224a76c9f7b280a49d356be70feac3d397a"
  is: "0x000000000000000000000000f7b6831036646446c65a42a4c0fe2be1006811b8"
  says: "this owner signed the order of transaction 0xdc9fe178, so its public key is known"
  for: [what, notes]
- id: token
  call: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  fn: "symbol()(string)"
  is: "HSK"
  says: "the token is HSK"
  for: [what, notes]
- id: token-name
  call: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  fn: "name()(string)"
  is: "HashKey Platform Token"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  fn: "totalSupply()(uint256)"
  is: 1000000000000000000000000000
  says: "1,000,000,000 HSK exist"
  for: [what, notes]
- id: proxy-owner
  call: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  fn: "proxyOwner()(address)"
  is: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  says: "this wallet owns the proxy of HSK"
  for: [what, evidence-2, justification, action, notes]
- id: can-upgrade
  source: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  file: contracts/Proxy.sol
  line: 39
  has: "require(msg.sender == _owner() || _isUpgrader(msg.sender)"
  says: "whose owner may change the code"
  for: [what, evidence-2, notes]
- id: upgrade
  call: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  data: "0x3659cfe6000000000000000000000000557683a5fa469d00516dee63fbf345c450cf647a"
  from: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  is: "0x"
  says: "called by this wallet, HSK accepts an order to set its code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other
  call: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  data: "0x3659cfe6000000000000000000000000557683a5fa469d00516dee63fbf345c450cf647a"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: hand-over
  call: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  data: "0xa6f9dae1000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  is: "0x"
  says: "called by this wallet, HSK takes a contract as the new owner of its proxy"
  for: [justification, action, notes]
- id: hand-over-other
  call: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  data: "0xa6f9dae1000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [action, notes]
- id: taken
  call: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  data: "0xf6cc15d0000000000000000000000000e7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000309000000000000000000000000000000000000000000000000000000000000012000000000000000000000000000000000000000000000000000000000000000243659cfe6000000000000000000000000557683a5fa469d00516dee63fbf345c450cf647a0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39a450e871eefffa7d4122fa993dcdd6766c0234faaf4ca482168e103a61d37682015317db8c6227bd65c93b0c701c27e679f72437dba9b0d293c1cbba8b0e75b1cfa045b91da8922404ed655ee2fe0cd35467c0600c1e2ce492df2af15dc1653c229f35000c0f891b95b444b0d0a401c120d54f6bb8c456eee3e91869382c144ab1c66e60e9f338cc9c596382cfedda3f6a41f4c2697fcd8a1a50f9c9decd15900db493ec26d585119addd2cc6dea4e25933378e53d4ed0827f7e404ed1f4ad4e7561b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22":
      stateDiff:
        "0x6bc06774220d9b40a3b1bf563447ebe41d527e6a0c95868093e813b50e086915": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0xfbdef668a6c0500eb70aee4058127bb7800d381961dc80750d154458489f1dc6": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x8f21c2a29ff1dadd99aef657dfe8ed23fb98b5875be4a6d9e8a4215bb7b92763": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order to set HSK's code goes through"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  data: "0xf6cc15d0000000000000000000000000e7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000309000000000000000000000000000000000000000000000000000000000000012000000000000000000000000000000000000000000000000000000000000000243659cfe6000000000000000000000000557683a5fa469d00516dee63fbf345c450cf647a0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39a450e871eefffa7d4122fa993dcdd6766c0234faaf4ca482168e103a61d37682015317db8c6227bd65c93b0c701c27e679f72437dba9b0d293c1cbba8b0e75b1cfa045b91da8922404ed655ee2fe0cd35467c0600c1e2ce492df2af15dc1653c229f35000c0f891b95b444b0d0a401c120d54f6bb8c456eee3e91869382c144ab1c66e60e9f338cc9c596382cfedda3f6a41f4c2697fcd8a1a50f9c9decd15900db493ec26d585119addd2cc6dea4e25933378e53d4ed0827f7e404ed1f4ad4e7561b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  data: "0xf6cc15d0000000000000000000000000e7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000309000000000000000000000000000000000000000000000000000000000000012000000000000000000000000000000000000000000000000000000000000000243659cfe6000000000000000000000000557683a5fa469d00516dee63fbf345c450cf647a0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39a450e871eefffa7d4122fa993dcdd6766c0234faaf4ca482168e103a61d37682015317db8c6227bd65c93b0c701c27e679f72437dba9b0d293c1cbba8b0e75b1cfa045b91da8922404ed655ee2fe0cd35467c0600c1e2ce492df2af15dc1653c229f35000c0f891b95b444b0d0a401c120d54f6bb8c456eee3e91869382c144ab1c66e60e9f338cc9c596382cfedda3f6a41f4c2697fcd8a1a50f9c9decd15900db493ec26d585119addd2cc6dea4e25933378e53d4ed0827f7e404ed1f4ad4e7561b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22":
      stateDiff:
        "0x6bc06774220d9b40a3b1bf563447ebe41d527e6a0c95868093e813b50e086915": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0xfbdef668a6c0500eb70aee4058127bb7800d381961dc80750d154458489f1dc6": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: token-owner
  call: "0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a"
  fn: "owner()(address)"
  is: "0xb321dec8b39b54a740bbd0fbbd14d48fa9cc8f65"
  says: "another wallet owns HSK inside its code"
  for: [notes]
- id: other-owners
  call: "0xb321dec8b39b54a740bbd0fbbd14d48fa9cc8f65"
  fn: "getOwners()(address[])"
  is: ["0x20186c51123167d167678fb258400cf26a43871b", "0x24893c9ceecce0fb851851b548b7dfa984a8d2e9", "0x86af901100325229767b0f0fb8bbd3eed8777f8a", "0xd537d80e39333377bc0f9b794fdc1e235737859f", "0x6701d3254b5d1ffcc02b99d73d650393620e9b39"]
  says: "its owners are five other accounts"
  for: [notes]
- id: other-need
  call: "0xb321dec8b39b54a740bbd0fbbd14d48fa9cc8f65"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "it needs three of them"
  for: [notes]
- id: paid-in
  tx: "0x3f9fabe37025813239af4d73ee4f4be1668834aa142462022bd42042cdfe7d84"
  to: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  ok: true
  says: "0x76d12b02 pays 0.003 ETH into this wallet"
  for: [whose, notes]
- id: payer-sends
  tx: "0x4e8a5c66c93dc71bc969d75048f6b011ca1d1e71a4c924d46cd1fcf48a45a75d"
  to: "0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22"
  ok: true
  says: "the same account sends an order that this wallet's owners signed"
  for: [whose, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/93da09c0fa072ff6aec00fcefb83d1bd287b89db/token-controllers/runs/HSK.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/93da09c0fa072ff6aec00fcefb83d1bd287b89db/token-controllers/runs/TenD.t.sol"
  says: "the test that made it"
  for: [notes]
sources:
- who: "parithosh:01a257b2-46d3, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: [nxv-4aa4568e-owner-ecdsa-keys]
---

## What happens

This wallet can replace the code of HSK, the HashKey Platform Token. It runs an order that three of its five owners sign, all with ECDSA. A quantum attacker who derives three takes any holder's HSK and writes itself new ones without limit, at once; market sales bring about $1,100.

## Evidence

- [The wallet](https://etherscan.io/address/0x3f99439d9e9bbc961cf3a25ed53309c8c42e14da#code) recovers each approval with ecrecover and needs three of its five owners, all plain ECDSA keys.
- [HSK](https://etherscan.io/address/0xe7c6bf469e97eeb0bfb74c8dbff5bd47d4c1c98a#readContract) names this wallet as the owner of its proxy, who may change its code.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/93da09c0fa072ff6aec00fcefb83d1bd287b89db/token-controllers/runs/HSK.txt), three test keys replace the code, take a holder's 75.8 million HSK and sell new ones. Two are refused.

## Reviewer notes

### Mechanism

execTransaction is open to any caller. It recovers a signer from each signature and needs three owners. The forged owners sign one order that puts their own code in HSK's place. That code keeps HSK working and adds two functions only the attacker can call: one writes new tokens to any account, the other moves any holder's tokens.

Rating: this wallet accepts only ECDSA owners, but one order of it gives HSK's proxy to a new owner, which can be a contract that checks a post-quantum signature (hand-over). MEDIUM.

### Checks

- Sourcify for 0x6319563fd2b6ac5dbd5c946e74f9dad60d028f22: verified, name NXVProxy
- Sourcify for 0x3f99439d9e9bbc961cf3a25ed53309c8c42e14da: verified, name NXV
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $2
- `value.usd` is what the wallet holds: $2.
- Market sales, not counted in `value.usd`: new HSK sold in the exchange pools pay 985.57 USDC, 39.84 USDT, 0.02 ETH in the run. Every Uniswap pool of HSK against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take HSK were not run.
- Ceiling: all 1,000,000,000 HSK in existence are within reach, and new ones without limit. That is the token's supply, not money this wallet holds, so it stays out of `value.usd`.
- No wait: one order, one transaction.
- The keys can be forged: no owner has sent a transaction, but four of the five have signed orders of this wallet, which shows their public keys (owner-N-signed).
- A second wallet of the same kind, 0xb321dec8, owns HSK inside its code (token-owner, other-owners, other-need). It needs three of five other owners. What it can mint was not run.
- Who paid in: 0.003 ETH for gas from 0x76d12b02, which also sends this wallet's orders (paid-in, payer-sends). `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
