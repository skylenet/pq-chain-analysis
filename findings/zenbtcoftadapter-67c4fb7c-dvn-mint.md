---
id: zenbtcoftadapter-67c4fb7c-dvn-mint
format: 2
title: Forged bridge messages mint zenBTC without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x67c4fb7c4129342c0fcb95f5fab9908870f7af99'
  name: ZenBTCOFTAdapter
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x67c4fb7c4129342c0fcb95f5fab9908870f7af99#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0xb12d6488c083c009cf92f040d6524144e27d34b4'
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
  source: '0x67c4fb7c4129342c0fcb95f5fab9908870f7af99'
  file: contracts/MintBurnOFTAdapter.sol
  line: 111
  has: minterBurner.mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: token
  call: '0x67c4fb7c4129342c0fcb95f5fab9908870f7af99'
  fn: token()(address)
  is: '0x2fe9754d5d28bac0ea8971c0ca59428b8644c776'
  says: the token this adapter mints
  for: [what]
- id: symbol
  call: '0x2fe9754d5d28bac0ea8971c0ca59428b8644c776'
  fn: symbol()(string)
  is: zenBTC
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x2fe9754d5d28bac0ea8971c0ca59428b8644c776'
  fn: totalSupply()(uint256)
  is: 2999592
  says: the supply here is 0.03 zenBTC
  for: [evidence-3, notes]
- id: self-token
  call: '0x67c4fb7c4129342c0fcb95f5fab9908870f7af99'
  fn: token()(address)
  is: '0x2fe9754d5d28bac0ea8971c0ca59428b8644c776'
  says: the adapter mints and burns the token it names, rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x67c4fb7c4129342c0fcb95f5fab9908870f7af99'
  fn: peers(uint32)(bytes32)
  args: [30168]
  is: '0x9e21e7d832eccfba0e336fa08c84c2b10c284793ee3ef426f24611ab4588a958'
  says: a sender is set for Solana, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x67c4fb7c4129342c0fcb95f5fab9908870f7af99', 30168]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Solana counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa900000000000000000000000067c4fb7c4129342c0fcb95f5fab9908870f7af9900000000000000000000000000000000000000000000000000000000000075d8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000000000000000000000000000000000000000000200000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d'
  says: a message from Solana counts with 1 required verifier and 1 of 2 optional
  for: [what, evidence-2, justification]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-06559ee3
  call: '0x06559ee34d85a88317bf0bfe307444116c631b67'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: signer-589dedbd-1
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x03429038953855beec609022284894049746c164']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: signer-589dedbd-2
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x238fc6e3ffa0615925c96b23633f446881978ab5']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: signer-589dedbd-3
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x9b16cf4574c8e1084a3b38c9d8da3631bb200190']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: size-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signerSize()(uint64)
  is: 3
  says: its signer set is exactly 3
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
  says: its signer set is exactly 1
  for: [what, notes]
- id: not-e437-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0xe437caabe4da93f93a278aa47bc83495aacdf2d2']
  is: false
  says: a signer of 0x06559ee3 is not a signer of 0x589dedbd
  for: [what, notes]
- id: dvn-ecdsa-589dedbd
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 91
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: dvn-duplicates-589dedbd
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 94
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0x67c4fb7c4129342c0fcb95f5fab9908870f7af99']
  is: '0x13345517bd8e866277c4aadb8c150eac05907243'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f9000000000000000000000000067c4fb7c4129342c0fcb95f5fab9908870f7af99000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000000000000000000000000000000000000000000200000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d'
  from: '0x13345517bd8e866277c4aadb8c150eac05907243'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f9000000000000000000000000067c4fb7c4129342c0fcb95f5fab9908870f7af99000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000000000000000000000000000000000000000000200000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-key
  code: '0x13345517bd8e866277c4aadb8c150eac05907243'
  is: empty
  says: that account is a plain key
  for: [notes]
- id: delegate-sent
  nonce: '0x13345517bd8e866277c4aadb8c150eac05907243'
  min: 10
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0x67c4fb7c4129342c0fcb95f5fab9908870f7af99'
  fn: owner()(address)
  is: '0xb12d6488c083c009cf92f040d6524144e27d34b4'
  says: the owner, who sets the senders and the delegate
  for: [notes]
- id: run
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt
  says: 'the run on a fork: minted with test keys, and refused with one verifier missing'
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/MintersBelow40.t.sol
  says: the test that made it
  for: [evidence-3, notes]
- id: peers-read
  ref: https://github.com/skylenet/pq-chain-analysis/blob/f850653da524d7dc3db21f64557ffd3f7a886d5f/minter-peers-7613/README.md
  says: 'the one peer set on Ethereum at the block, on Solana, read on its own chain: a Native store that mints and burns and holds none'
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
  note: "tools/verify_card.py, another model, from --prepare: The Solana route read with three verifier keys, the delegate's one plain key can switch first, and every check re-ran ok at block 26,740,000."
  claims: "ad6a465216928ec8ccabf53111b3a8f5fad9d4efb7285b9ee24b668ad3a3a832"
related: []
---

## What happens

This LayerZero adapter mints zenBTC when a message from Solana says so. Three forged verifier keys are enough, or one key of the delegate 0x13345517, which can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0x67c4fb7c4129342c0fcb95f5fab9908870f7af99#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x13345517bd8e866277c4aadb8c150eac05907243) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Solana through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 0.03 zenBTC, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The adapter then checks the sender it has on file for that chain and mints at MintBurnOFTAdapter.sol line 111.

A sender is set for one chain, Solana; the route asks for one required verifier (0x589dedbd, quorum 2 of its 3 signers) and one of two optional verifiers (0x06559ee3 quorum 1 of its 1, or 0x38027580 quorum 2 of its 2). The cheapest is 0x06559ee3: 2 + 1 = three keys, and the two verifiers share no signer. Who can change it: 0x13345517, a plain key that has sent 10 transactions, is the endpoint delegate (switch; refused from another account), and one key of it is fewer than the route's three. Its owner is the plain key 0xb12d6488 (nonce 5).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 11,213 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xb12d6488c083c009cf92f040d6524144e27d34b4
- Sourcify for 0x67c4fb7c4129342c0fcb95f5fab9908870f7af99: verified, name ZenBTCOFTAdapter
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0x13345517, the delegate (plain key, 10 transactions sent), can set the verifiers at once (switch); the route needs three (0x589dedbd quorum 2 plus 0x06559ee3 quorum 1), so one key is fewer.
- Peers on other chains (peers-read): the Solana peer is a Native store (program GQ7Kst2C, upgrade authority DG5oGv3t) whose mint authority is E7AxNdSt: it mints on inbound and burns on outbound, its escrow holds 0, and no originals are locked.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the delegate's one key; the Solana peer read.
