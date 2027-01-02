---
id: oftupgradeable-e5d38547-dvn-mint
format: 2
title: "Forged bridge messages mint liquidRESERVE without backing"
status: candidate
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xe5d3854736e0d513aae2d8d708ad94d14fd56a6a"
  name: "OFTUpgradeable"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe5d3854736e0d513aae2d8d708ad94d14fd56a6a#code
  proxy_of: "0xf8afa5f5b5268d1c6afbe7a921a9652b4f97d5de"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x2aca71020de61bb532008049e1bd41e451ae8adc"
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
  source: "0xf8afa5f5b5268d1c6afbe7a921a9652b4f97d5de"
  file: "lib/lz-address-book/lib/devtools/packages/oft-evm-upgradeable/contracts/oft/OFTUpgradeable.sol"
  line: 94
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xe5d3854736e0d513aae2d8d708ad94d14fd56a6a"
  fn: "symbol()(string)"
  is: "liquidRESERVE"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xe5d3854736e0d513aae2d8d708ad94d14fd56a6a"
  fn: "totalSupply()(uint256)"
  is: 0
  says: "the supply here is 0 liquidRESERVE"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xe5d3854736e0d513aae2d8d708ad94d14fd56a6a"
  fn: "peers(uint32)(bytes32)"
  args: [30111]
  is: "0x000000000000000000000000e5d3854736e0d513aae2d8d708ad94d14fd56a6a"
  says: "a sender is set for Optimism, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xe5d3854736e0d513aae2d8d708ad94d14fd56a6a", 30111]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Optimism counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000e5d3854736e0d513aae2d8d708ad94d14fd56a6a000000000000000000000000000000000000000000000000000000000000759f"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Optimism counts with two required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-a59ba433"
  call: "0xa59ba433ac34d2927232918ef5b2eaafcf130ba5"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0xe5d3854736e0d513aae2d8d708ad94d14fd56a6a"]
  is: "0x2aca71020de61bb532008049e1bd41e451ae8adc"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000e5d3854736e0d513aae2d8d708ad94d14fd56a6a000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x2aca71020de61bb532008049e1bd41e451ae8adc"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000e5d3854736e0d513aae2d8d708ad94d14fd56a6a000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0x2aca71020de61bb532008049e1bd41e451ae8adc"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "delegate-threshold"
  call: "0x2aca71020de61bb532008049e1bd41e451ae8adc"
  fn: "getThreshold()(uint256)"
  is: 4
  says: "it is a Safe that needs 4 of its 7 owners"
  for: [notes]
- id: "owner"
  call: "0xe5d3854736e0d513aae2d8d708ad94d14fd56a6a"
  fn: "owner()(address)"
  is: "0x2aca71020de61bb532008049e1bd41e451ae8adc"
  says: "the owner, who sets the senders and the delegate"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/5be716a11e4b4b665288f401b7078f6f4becb6f9/message-minters-below-50/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/5be716a11e4b4b665288f401b7078f6f4becb6f9/message-minters-below-50/MintersBelow50.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This contract is the LayerZero bridge of liquidRESERVE: it mints liquidRESERVE when a message from Optimism says so. The message counts once two verifiers have signed it with ECDSA keys. A quantum attacker who recovers three keys mints liquidRESERVE at will.

## Evidence

- [Its code](https://etherscan.io/address/0xf8afa5f5b5268d1c6afbe7a921a9652b4f97d5de#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Optimism through once two verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/5be716a11e4b4b665288f401b7078f6f4becb6f9/message-minters-below-50/run-1.txt), test keys in the verifiers' place mint 1,000 liquidRESERVE, with no supply here before; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 94.

Peers are set for 2 chains; the run uses Optimism. Who can change it: 0x2aca7102, a Safe that needs 4 of 7 owners, sets the verifiers.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 122 bytes
- EIP-1967 implementation slot at block 26,740,000: 0xf8afa5f5b5268d1c6afbe7a921a9652b4f97d5de
- EIP-1967 admin slot empty; the implementation has an upgrade function; owner() at block 26,740,000: 0x2aca71020de61bb532008049e1bd41e451ae8adc
- the verified source of 0xf8afa5f5b5268d1c6afbe7a921a9652b4f97d5de can upgrade: _authorizeUpgrade in OFTUpgradeable does not always revert
- Sourcify and Etherscan (a Similar Match only) for 0xe5d3854736e0d513aae2d8d708ad94d14fd56a6a: not verified; Etherscan shows only a Similar Match of 0xdcb612005417dc906ff72c87df732e5a90d49e11, a lead
- Etherscan for 0xf8afa5f5b5268d1c6afbe7a921a9652b4f97d5de: verified, name OFTUpgradeable
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted 1,000 new tokens, the supply here being 0; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
