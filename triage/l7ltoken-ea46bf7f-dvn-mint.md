---
id: l7ltoken-ea46bf7f-dvn-mint
format: 2
title: "Forged bridge messages mint L7L without backing"
status: candidate
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c"
  name: "L7LToken"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x7e79a9b8c8cd7af4fc370713c01c5c0cdf952066"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Require a verifier that checks post-quantum signatures on every route, once one exists."
evidence_level: executed
checks:
- id: "mint"
  source: "0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c"
  file: "node_modules/@layerzerolabs/lz-evm-oapp-v2/contracts/oft/OFT.sol"
  line: 84
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c"
  fn: "symbol()(string)"
  is: "L7L"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c"
  fn: "totalSupply()(uint256)"
  is: 1544712000000000000000000
  says: "the supply here is 1,544,712 L7L"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c"
  fn: "peers(uint32)(bytes32)"
  args: [30109]
  is: "0x00000000000000000000000084a431bd2c958414b2e316cedd9f85993ace5000"
  says: "a sender is set for Polygon, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c", 30109]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from Polygon counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000ea46bf7fe6c9a2e29a97d2da2775131067b4ba0c000000000000000000000000000000000000000000000000000000000000759d"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000007800000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000300000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000004000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000007e65bdd15c8db8995f80abf0d6593b57dc8be4370000000000000000000000008ddf05f9a5c488b4973897e278b58895bf87cb24000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc"
  says: "a message from Polygon counts with four required verifiers, and three of 4 optional"
  for: [what, evidence-2, justification]
- id: "quorum-38027580"
  call: "0x380275805876ff19055ea900cdb2b46a94ecf20d"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-a4fe5a5b"
  call: "0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-a59ba433"
  call: "0xa59ba433ac34d2927232918ef5b2eaafcf130ba5"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "zkbridge-no-quorum"
  call: "0x8ddf05f9a5c488b4973897e278b58895bf87cb24"
  fn: "quorum()(uint64)"
  reverts: true
  says: "the third optional verifier keeps no signer quorum of ECDSA keys"
  for: [notes]
- id: "quorum-7e65bdd1"
  call: "0x7e65bdd15c8db8995f80abf0d6593b57dc8be437"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-d56e4eab"
  call: "0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c"]
  is: "0x7e79a9b8c8cd7af4fc370713c01c5c0cdf952066"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000ea46bf7fe6c9a2e29a97d2da2775131067b4ba0c000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759d0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000002200000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000007800000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000300000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000004000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000007e65bdd15c8db8995f80abf0d6593b57dc8be4370000000000000000000000008ddf05f9a5c488b4973897e278b58895bf87cb24000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc"
  from: "0x7e79a9b8c8cd7af4fc370713c01c5c0cdf952066"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000ea46bf7fe6c9a2e29a97d2da2775131067b4ba0c000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759d0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000002200000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000007800000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000300000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000004000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000007e65bdd15c8db8995f80abf0d6593b57dc8be4370000000000000000000000008ddf05f9a5c488b4973897e278b58895bf87cb24000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0x7e79a9b8c8cd7af4fc370713c01c5c0cdf952066"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "delegate-threshold"
  call: "0x7e79a9b8c8cd7af4fc370713c01c5c0cdf952066"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "it is a Safe that needs 3 of its 5 owners"
  for: [notes]
- id: "owner"
  call: "0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c"
  fn: "owner()(address)"
  is: "0x7e79a9b8c8cd7af4fc370713c01c5c0cdf952066"
  says: "the owner, who sets the senders and the delegate"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/29c434c362926cf47ee89d9037a30b1920bc1ca5/message-minters-below-46/run-1.txt"
  says: "the first run on a fork: five verifiers forged from test keys and a call in 0x8ddf05f9's place minted; refused with one verifier missing"
  for: [notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/29c434c362926cf47ee89d9037a30b1920bc1ca5/message-minters-below-46/MintersBelow46.t.sol"
  says: "the test that made it"
  for: [notes]
- id: "run-keys"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/13bed47bf44e7bd36d825f3fca368175e2768d08/message-minters-below-46/run-2.txt"
  says: "a second run that forges every verifier from test keys, nine keys across six verifiers: minted the supply again, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-keys-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/13bed47bf44e7bd36d825f3fca368175e2768d08/message-minters-below-46/MintersBelow46b.t.sol"
  says: "the test that made the second run: the optional verifiers 0x589dedbd, 0x7e65bdd1 and 0xd56e4eab"
  for: [evidence-3, notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews: []
related: ["l7ltoken-ea46bf7f-signed-shortcut-lost"]
---

## What happens

This contract is the LayerZero bridge of L7L: it mints L7L when a message from Polygon says so. The message counts once six verifiers have signed it with ECDSA keys, one of them on both of its lists. A quantum attacker who recovers nine keys mints L7L at will.

## Evidence

- [Its code](https://etherscan.io/address/0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Polygon through once four required and three of four optional verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/13bed47bf44e7bd36d825f3fca368175e2768d08/message-minters-below-46/run-2.txt), test keys in the verifiers' place mint 1,544,712 L7L, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 84.

The route needs four required verifiers and three of four optional ones. 0x589dedbd is on both lists and counts on each, so six verifiers suffice. Without 0x8ddf05f9, which keeps no ECDSA quorum (its card: zkbridgeoraclev2-8ddf05f9-dvn-groth16-receipt), the cheapest six hold nine keys: 0x38027580, 0x589dedbd and 0xd56e4eab need two each, and 0xa4fe5a5b, 0xa59ba433 and 0x7e65bdd1 one each. The first run took the first three optional verifiers and called in 0x8ddf05f9's place. The second forges all six from test keys.

A sender is set for one chain, Polygon. Who can change it: 0x7e79a9b8, a Safe that needs 3 of 5 owners, sets the verifiers.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 14,139 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x7e79a9b8c8cd7af4fc370713c01c5c0cdf952066
- Sourcify for 0xea46bf7fe6c9a2e29a97d2da2775131067b4ba0c: verified, name L7LToken
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: counts corrected for the verifier on both lists and the one with no ECDSA quorum; second run with every verifier forged from keys.
