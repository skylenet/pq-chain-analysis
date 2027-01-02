---
id: bombadapter-e060ab54-dvn-mint
format: 2
title: Forged bridge messages mint BOMB without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0xe060ab5483448b961fd0cf987c09574545e07bce'
  name: BOMBAdapter
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xe060ab5483448b961fd0cf987c09574545e07bce#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x3e3b7dbc456c721a41510584c1d97bbfec1f450c'
value:
  usd: 0
  whose: null
  basis: held
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Require a verifier that checks post-quantum signatures on every route, once one exists.
evidence_level: executed
checks:
- id: mint
  source: '0xe060ab5483448b961fd0cf987c09574545e07bce'
  file: contracts/BOMBAdapter.sol
  line: 40
  has: catiToken.mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: token
  call: '0xe060ab5483448b961fd0cf987c09574545e07bce'
  fn: token()(address)
  is: '0xa976d5fd510bc46cd09d53c126f05ceaa1afb510'
  says: the token this adapter mints
  for: [what]
- id: symbol
  call: '0xa976d5fd510bc46cd09d53c126f05ceaa1afb510'
  fn: symbol()(string)
  is: BOMB
  says: the token's symbol
  for: [what]
- id: supply
  call: '0xa976d5fd510bc46cd09d53c126f05ceaa1afb510'
  fn: totalSupply()(uint256)
  is: 215539777793000000000000
  says: the supply the token reports is 215,539 BOMB
  for: [evidence-3, notes]
- id: peer
  call: '0xe060ab5483448b961fd0cf987c09574545e07bce'
  fn: peers(uint32)(bytes32)
  args: [30102]
  is: '0x000000000000000000000000ff52a97e8e7b505190972d9b1fe7d5c59fe883bb'
  says: a sender is set for BNB Chain, so its messages are accepted
  for: [what, notes]
- id: peer-30150
  call: '0xe060ab5483448b961fd0cf987c09574545e07bce'
  fn: peers(uint32)(bytes32)
  args: [30150]
  is: '0x000000000000000000000000c3d4e9ac47d7f37bb07c2f8355bb4940dea3bbc3'
  says: a sender is set for Klaytn, so its messages are accepted
  for: [what, notes]
- id: peer-30181
  call: '0xe060ab5483448b961fd0cf987c09574545e07bce'
  fn: peers(uint32)(bytes32)
  args: [30181]
  is: '0x000000000000000000000000d115c0e156fe1cea7645de017dd215cec5d86cb7'
  says: a sender is set for Mantle, so its messages are accepted
  for: [what, notes]
- id: peer-30184
  call: '0xe060ab5483448b961fd0cf987c09574545e07bce'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x00000000000000000000000037e8ca1050b22ea75110adefc71979ee3617ee02'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xe060ab5483448b961fd0cf987c09574545e07bce', 30102]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from BNB Chain counts
  for: [evidence-2, notes]
- id: library-30150
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xe060ab5483448b961fd0cf987c09574545e07bce', 30150]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Klaytn counts
  for: [evidence-2, notes]
- id: library-30181
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xe060ab5483448b961fd0cf987c09574545e07bce', 30181]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Mantle counts
  for: [evidence-2, notes]
- id: library-30184
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xe060ab5483448b961fd0cf987c09574545e07bce', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000e060ab5483448b961fd0cf987c09574545e07bce0000000000000000000000000000000000000000000000000000000000007596'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  says: a message from BNB Chain counts with 0 required verifiers, and 2 of 3 optional
  for: [what, evidence-2, justification]
- id: verifiers-30150
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000e060ab5483448b961fd0cf987c09574545e07bce00000000000000000000000000000000000000000000000000000000000075c6'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  says: a message from Klaytn counts with 0 required verifiers, and 2 of 3 optional
  for: [what, evidence-2, notes]
- id: verifiers-30181
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000e060ab5483448b961fd0cf987c09574545e07bce00000000000000000000000000000000000000000000000000000000000075e5'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  says: a message from Mantle counts with 0 required verifiers, and 2 of 3 optional
  for: [what, evidence-2, notes]
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000e060ab5483448b961fd0cf987c09574545e07bce00000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  says: a message from Base counts with 0 required verifiers, and 2 of 3 optional
  for: [what, evidence-2, notes]
- id: quorum-06559ee3
  call: '0x06559ee34d85a88317bf0bfe307444116c631b67'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-373a6e5c
  call: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-a4fe5a5b
  call: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: signer-06559ee3
  call: '0x06559ee34d85a88317bf0bfe307444116c631b67'
  fn: signers(address)(bool)
  args: ['0xe437caabe4da93f93a278aa47bc83495aacdf2d2']
  is: true
  says: the one signer of the quorum-1 verifier 0x06559ee3
  for: [what, notes]
- id: size-06559ee3
  call: '0x06559ee34d85a88317bf0bfe307444116c631b67'
  fn: signerSize()(uint64)
  is: 1
  says: its signer set is exactly that one
  for: [what, notes]
- id: signer-373a6e5c
  call: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  fn: signers(address)(bool)
  args: ['0xd031f474f7e6e28845e1d4856b9b1aef28970397']
  is: true
  says: the one signer of the quorum-1 verifier 0x373a6e5c
  for: [what, notes]
- id: size-373a6e5c
  call: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  fn: signerSize()(uint64)
  is: 1
  says: its signer set is exactly that one
  for: [what, notes]
- id: signer-a4fe5a5b
  call: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  fn: signers(address)(bool)
  args: ['0x6a2fd45c6d6070ed25e5cd7d7142b9a54afeba5a']
  is: true
  says: the one signer of the quorum-1 verifier 0xa4fe5a5b
  for: [what, notes]
- id: size-a4fe5a5b
  call: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  fn: signerSize()(uint64)
  is: 1
  says: its signer set is exactly that one
  for: [what, notes]
- id: dvn-duplicates
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 94
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: dvn-ecdsa
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 91
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: dvn2-duplicates
  source: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  file: contracts/uln/dvn/MultiSig.sol
  line: 107
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: dvn2-ecdsa
  source: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  file: contracts/uln/dvn/MultiSig.sol
  line: 104
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0xe060ab5483448b961fd0cf987c09574545e07bce']
  is: '0x462c2ae39b6b0bdb950deb2bc82082308cf8cb10'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000e060ab5483448b961fd0cf987c09574545e07bce000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  from: '0x462c2ae39b6b0bdb950deb2bc82082308cf8cb10'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000e060ab5483448b961fd0cf987c09574545e07bce000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-key
  code: '0x462c2ae39b6b0bdb950deb2bc82082308cf8cb10'
  is: empty
  says: that account is a plain key
  for: [notes]
- id: delegate-sent
  nonce: '0x462c2ae39b6b0bdb950deb2bc82082308cf8cb10'
  min: 101
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0xe060ab5483448b961fd0cf987c09574545e07bce'
  fn: owner()(address)
  is: '0x3e3b7dbc456c721a41510584c1d97bbfec1f450c'
  says: the owner, who sets the senders and the delegate
  for: [notes]
- id: run
  ref: https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt
  says: 'the run on a fork: minted with test keys, and refused with one verifier missing'
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/MintersBelow36.t.sol
  says: the test that made it
  for: [evidence-3, notes]
- id: peers-read
  ref: https://github.com/skylenet/pq-chain-analysis/blob/e0857f9d64059e4efad1c906132b1708eb6cda49/minter-peers-7577/README.md
  says: 'every peer set on Ethereum at the block, read on its own chain: no lockbox holds more than $1M'
  for: [notes]
sources:
- who: CPerezz:helper-01a2b9b9, Claude
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran at block 26,740,000: the four routes each need two forged keys (two of three quorum-1 verifiers with one distinct signer each), one plain delegate key (nonce 101) can switch the verifiers first, the run mints and refuses one verifier short, and the peers were read (a 1 BOMB lockbox on Klaytn, far under $1M)."
  claims: "0b3c298dafd828217b019e968ec1fa1ec82ff5b6c9461e1f133b4f0e913f3bad"
related: []
---

## What happens

This LayerZero adapter mints BOMB when a message from BNB Chain, Klaytn, Mantle or Base says so. Two forged verifier keys are enough on any route, or one key of the delegate 0x462c2ae3, which can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0xe060ab5483448b961fd0cf987c09574545e07bce#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x462c2ae39b6b0bdb950deb2bc82082308cf8cb10) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message through once two of three verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt), test keys in the verifiers' place mint 215,539 BOMB, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The adapter then checks the sender it has on file for that chain and mints BOMB at BOMBAdapter.sol line 40.

Peers are set for 4 chains: BNB Chain, Klaytn, Mantle and Base. Every route asks for no required verifier and two of three optional verifiers (0x06559ee3, 0x373a6e5c and 0xa4fe5a5b), each with quorum 1 and one signer, so two keys are enough on any route and the signer sets do not overlap. The run uses BNB Chain. Who can change it: 0x462c2ae3, a plain key that has sent 101 transactions, is the endpoint delegate (switch; refused from another account), and one key of it is fewer than the route's two.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 11,557 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x3e3b7dbc456c721a41510584c1d97bbfec1f450c
- Sourcify for 0xe060ab5483448b961fd0cf987c09574545e07bce: verified, name BOMBAdapter
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0x462c2ae3, the delegate (plain key, 101 transactions sent), can set the verifiers at once (switch); the four routes each need two, so one key is fewer.
- Peers on other chains (peers-read): the Klaytn peer holds 1 BOMB in a lockbox, about $0.00 at the market price found; the BNB Chain, Mantle and Base peers hold none. Far under $1M, so `value.basis` stays held.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7577): every open route read; the front names the delegate's one key; peers scanned.
