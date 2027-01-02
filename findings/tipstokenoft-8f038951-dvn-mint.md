---
id: tipstokenoft-8f038951-dvn-mint
format: 2
title: "Forged bridge messages mint TPTP without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"
  name: "TipsTokenOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xbb380801eb7e2f1beb4f1f3bc849db940784b6b4"
value:
  usd: 0
  whose:
  basis: escrow
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Require a verifier that checks post-quantum signatures on every route, once one exists."
evidence_level: executed
checks:
- id: "mint"
  source: "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"
  fn: "symbol()(string)"
  is: "TPTP"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"
  fn: "totalSupply()(uint256)"
  is: 0
  says: "the supply here is 0 TPTP"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x0000000000000000000000008f038951a86040cef6e7a1af6e4fd0e5b265ed3b"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa90000000000000000000000008f038951a86040cef6e7a1af6e4fd0e5b265ed3b0000000000000000000000000000000000000000000000000000000000007596"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from BNB Chain counts with four required verifiers, no optional one"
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
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"]
  is: "0x84cf2342315903583086cf5762c996873f7c1a03"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000008f038951a86040cef6e7a1af6e4fd0e5b265ed3b000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x84cf2342315903583086cf5762c996873f7c1a03"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000008f038951a86040cef6e7a1af6e4fd0e5b265ed3b000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-key"
  code: "0x84cf2342315903583086cf5762c996873f7c1a03"
  is: "empty"
  says: "that account is a plain key"
  for: [notes]
- id: "delegate-sent"
  nonce: "0x84cf2342315903583086cf5762c996873f7c1a03"
  min: 22
  says: "transactions it has sent"
  for: [notes]
- id: "owner"
  call: "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"
  fn: "owner()(address)"
  is: "0xbb380801eb7e2f1beb4f1f3bc849db940784b6b4"
  says: "the owner, who sets the senders and the delegate"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/MintersBelow42.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: "owner-key"
  code: "0xbb380801eb7e2f1beb4f1f3bc849db940784b6b4"
  is: "empty"
  says: "the owner is a plain key"
  for: [what, evidence-2, notes]
- id: "owner-sent"
  nonce: "0xbb380801eb7e2f1beb4f1f3bc849db940784b6b4"
  min: 1
  says: "transactions the owner has sent"
  for: [what, evidence-2, notes]
- id: "owner-setdelegate"
  call: "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"
  data: "0xca5eb5e1000000000000000000000000bb380801eb7e2f1beb4f1f3bc849db940784b6b4"
  from: "0xbb380801eb7e2f1beb4f1f3bc849db940784b6b4"
  is: "0x"
  says: "called by the owner, it names itself delegate, which sets the verifiers"
  for: [what, evidence-2, notes]
- id: "owner-setdelegate-other"
  call: "0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b"
  data: "0xca5eb5e1000000000000000000000000bb380801eb7e2f1beb4f1f3bc849db940784b6b4"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "every open route's verifier set and the fewest keys each app needs"
  for: [what, notes]
- id: "peers"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "the BNB Chain lockbox holds 2 TPTP and pays it out on a genuine message"
  for: [what, notes]
- id: "home-lock"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "the contract on BNB Chain locks 2 TPTP and pays it out on a message from here; the Ethereum send to BNB Chain passes"
  for: [what, notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d5fd-af62-70d6-9e9f-158174d9f9ef, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: All checks re-read at block 26,740,000: both routes need six keys, the delegate 0x84cf2342 or its owner 0xbb380801 switches with one, and the BNB Chain lockbox pays 2 TPTP."
  claims: "06c13c760024f2181e954429cc0bb8fef4e3dc9cb65f16ebc1a68d6323c8a4a2"
related: []
---


## What happens

This LayerZero bridge mints TPTP on a message from BNB Chain or Polygon. Six forged verifier keys are enough, or one forged key of the delegate 0x84cf2342 or its owner 0xbb380801, plain keys, which can switch the verifiers first. Either way a quantum attacker mints TPTP at will.

## Evidence

- [Its code](https://etherscan.io/address/0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b#code) mints whatever amount a delivered message states.
- [One key](https://etherscan.io/address/0x84cf2342315903583086cf5762c996873f7c1a03) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once four verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt), test keys in the verifiers' place mint 1,000 TPTP, with no supply here before; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 2 chains, BNB Chain and Polygon; the run uses BNB Chain. Both routes need six keys: four required verifiers (38027580 quorum 2, 589dedbd quorum 2, a4fe5a5b quorum 1, a59ba433 quorum 1). Who can change it: 0x84cf2342, a plain account that has sent 22 transactions, is the delegate and sets the verifiers; its owner 0xbb380801, another plain account that has sent 2 transactions, sets the senders and the delegate.

A shorter way in: one forged key of the delegate switches the verifiers at once, and one forged key of the owner makes itself delegate first (switch, owner-setdelegate).

Where forged TPTP can go: the contract on BNB Chain locks 2 TPTP and pays it out on a genuine message from here (home-lock).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 21,274 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xbb380801eb7e2f1beb4f1f3bc849db940784b6b4
- Etherscan for 0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b: verified, name TipsTokenOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted 1,000 new tokens, the supply here being 0; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Routes read at block 26,740,000: BNB Chain and Polygon, each six keys (peer, library, verifiers, quorum-38027580, quorum-589dedbd, quorum-a4fe5a5b, quorum-a59ba433, routes); the delegate 0x84cf2342 needs one key and the owner 0xbb380801 makes itself delegate with one (delegate, owner-setdelegate, switch).
- Where forged TPTP can go: the contract on BNB Chain locks 2 TPTP and pays it out when TPTP is sent home (home-lock, run on 2 January 2027); the outbound send passes.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: front corrected: six forged verifier keys on BNB Chain or Polygon, or one forged key of the delegate 0x84cf2342 or its owner 0xbb380801, which can switch the verifiers first; the BNB Chain lockbox holds 2 TPTP (#7194, #7302, #7528).
