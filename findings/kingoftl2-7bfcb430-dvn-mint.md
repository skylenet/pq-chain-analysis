---
id: kingoftl2-7bfcb430-dvn-mint
format: 2
title: Forged bridge messages mint wOP without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x7bfcb430d3167297e3f19f325801cb3b80130f08'
  name: KingOFTL2
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x7bfcb430d3167297e3f19f325801cb3b80130f08#code
  proxy_of: '0xd0d6655b69d5589402593a854836bbe5305ab09b'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0x8653143625cca777754260c3d280789c5a7ac616'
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
  source: '0xd0d6655b69d5589402593a854836bbe5305ab09b'
  file: layerzero-v2/oapp/contracts/oft/OFTUpgradeable.sol
  line: 105
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x7bfcb430d3167297e3f19f325801cb3b80130f08'
  fn: symbol()(string)
  is: wOP
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x7bfcb430d3167297e3f19f325801cb3b80130f08'
  fn: totalSupply()(uint256)
  is: 20000000000000000
  says: the supply the token reports is 0.020000 wOP
  for: [evidence-3, notes]
- id: self-token
  call: '0x7bfcb430d3167297e3f19f325801cb3b80130f08'
  fn: token()(address)
  is: '0x7bfcb430d3167297e3f19f325801cb3b80130f08'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x7bfcb430d3167297e3f19f325801cb3b80130f08'
  fn: peers(uint32)(bytes32)
  args: [30101]
  is: '0x000000000000000000000000ddf9e575086eef4963602747c330b777d2bac60c'
  says: a sender is set for Ethereum, so its messages are accepted
  for: [what, notes]
- id: peer-30111
  call: '0x7bfcb430d3167297e3f19f325801cb3b80130f08'
  fn: peers(uint32)(bytes32)
  args: [30111]
  is: '0x000000000000000000000000ddf9e575086eef4963602747c330b777d2bac60c'
  says: a sender is set for Optimism, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x7bfcb430d3167297e3f19f325801cb3b80130f08', 30101]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Ethereum counts
  for: [evidence-2, notes]
- id: library-30111
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x7bfcb430d3167297e3f19f325801cb3b80130f08', 30111]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Optimism counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000007bfcb430d3167297e3f19f325801cb3b80130f080000000000000000000000000000000000000000000000000000000000007595'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Ethereum counts with 4 required verifiers, no optional one
  for: [what, evidence-2, justification]
- id: verifiers-30111
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000007bfcb430d3167297e3f19f325801cb3b80130f08000000000000000000000000000000000000000000000000000000000000759f'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Optimism counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: quorum-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-a4fe5a5b
  call: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-a59ba433
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-d56e4eab
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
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
- id: signer-d56e4eab-1
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signers(address)(bool)
  args: ['0x0d099360a069359fe7c9503ab44cbcb9eb2a7466']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0xd56e4eab
  for: [what, notes]
- id: signer-d56e4eab-2
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signers(address)(bool)
  args: ['0x94bc8ba19b4cce7aac14e2679942fc567e027c67']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0xd56e4eab
  for: [what, notes]
- id: signer-d56e4eab-3
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signers(address)(bool)
  args: ['0xddbdc840164da20bcf6aa85c3957396c14642ab1']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0xd56e4eab
  for: [what, notes]
- id: size-d56e4eab
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signerSize()(uint64)
  is: 3
  says: its signer set is exactly 3
  for: [what, notes]
- id: not-0d09-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x0d099360a069359fe7c9503ab44cbcb9eb2a7466']
  is: false
  says: a signer of 0xd56e4eab is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-94bc-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x94bc8ba19b4cce7aac14e2679942fc567e027c67']
  is: false
  says: a signer of 0xd56e4eab is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-ddbd-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0xddbdc840164da20bcf6aa85c3957396c14642ab1']
  is: false
  says: a signer of 0xd56e4eab is not a signer of 0x589dedbd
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
- id: dvn-ecdsa-d56e4eab
  source: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  file: contracts/uln/MultiSig.sol
  line: 65
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: dvn-duplicates-d56e4eab
  source: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  file: contracts/uln/MultiSig.sol
  line: 68
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0x7bfcb430d3167297e3f19f325801cb3b80130f08']
  is: '0x44102929b2248b1cefe2e65e9d580893b6d6823a'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f900000000000000000000000007bfcb430d3167297e3f19f325801cb3b80130f08000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x44102929b2248b1cefe2e65e9d580893b6d6823a'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f900000000000000000000000007bfcb430d3167297e3f19f325801cb3b80130f08000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-key
  code: '0x44102929b2248b1cefe2e65e9d580893b6d6823a'
  is: empty
  says: that account is a plain key
  for: [notes]
- id: delegate-sent
  nonce: '0x44102929b2248b1cefe2e65e9d580893b6d6823a'
  min: 72
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0x7bfcb430d3167297e3f19f325801cb3b80130f08'
  fn: owner()(address)
  is: '0x44102929b2248b1cefe2e65e9d580893b6d6823a'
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
  says: 'peers read on their own chains: the Optimism peer locks 0.02 OP, far under $1M; the Ethereum peer holds no wOP'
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
  note: "tools/verify_card.py, another model, from --prepare: Both routes read (four keys on Optimism, six on Ethereum), the owner's one key switches first, and every check re-ran ok at block 26,740,000."
  claims: "f1e6ae3d3a41c473a24eeb1c1e9e2c8c07dfd8bd488db694931859abe8e9534f"
related: []
---

## What happens

This LayerZero bridge mints wOP when a message from Ethereum or Optimism says so. Four forged verifier keys are enough on the Optimism route (six on the Ethereum one), or one key of the owner 0x44102929, which is also the delegate and can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0xd0d6655b69d5589402593a854836bbe5305ab09b#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x44102929b2248b1cefe2e65e9d580893b6d6823a) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Optimism through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 0.02 wOP, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 105.

Peers are set for 2 chains. Optimism asks for two required verifiers (0x589dedbd quorum 2 and 0xd56e4eab quorum 2: four keys, and the two share no signer); Ethereum asks for four required verifiers (0x38027580 quorum 2, 0x589dedbd quorum 2, 0xa4fe5a5b quorum 1 and 0xa59ba433 quorum 1: six keys). The weakest route is Optimism, four keys. The run uses Optimism. Who can change it: 0x44102929, a plain key that has sent 72 transactions, is the owner and the endpoint delegate (switch; refused from another account), and one key of it is fewer than the weakest route's four.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 1,159 bytes
- EIP-1967 implementation slot at block 26,740,000: 0xd0d6655b69d5589402593a854836bbe5305ab09b
- EIP-1967 admin slot at block 26,740,000: 0x8653143625cca777754260c3d280789c5a7ac616
- Sourcify for 0x7bfcb430d3167297e3f19f325801cb3b80130f08: verified, name UUPS
- Etherscan for 0xd0d6655b69d5589402593a854836bbe5305ab09b: verified, name KingOFTL2
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0x44102929, the owner and delegate (plain key, 72 transactions sent), can set the verifiers at once (switch); the weakest route, Optimism, needs four (0x589dedbd quorum 2 plus 0xd56e4eab quorum 2), the Ethereum route six, so one key is fewer.
- Peers on other chains (peers-read): the Optimism peer 0xddf9e575 is an adapter whose token() is OP (0x4200000000000000000000000000000000000042) and it holds 0.02 OP in a lockbox, far under $1M; the Ethereum peer 0xddf9e575 holds 0 wOP (it is a RetailCore vault, not a bridge adapter). `value.basis` stays held.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the owner's one key; peers scanned.
