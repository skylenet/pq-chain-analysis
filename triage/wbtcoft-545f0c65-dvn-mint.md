---
id: wbtcoft-545f0c65-dvn-mint
format: 2
title: "Forged bridge messages mint TEST without backing"
status: candidate
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x545f0c651652f202a61c156e5a0845dead138d4e"
  name: "WBTCOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x545f0c651652f202a61c156e5a0845dead138d4e#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x9df1e05105411914309396a30b89fa088719301e"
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
  source: "0x545f0c651652f202a61c156e5a0845dead138d4e"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x545f0c651652f202a61c156e5a0845dead138d4e"
  fn: "symbol()(string)"
  is: "TEST"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x545f0c651652f202a61c156e5a0845dead138d4e"
  fn: "totalSupply()(uint256)"
  is: 100000000
  says: "the supply here is 1 TEST"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x545f0c651652f202a61c156e5a0845dead138d4e"
  fn: "peers(uint32)(bytes32)"
  args: [30500]
  is: "0x0669cb33f644c166ec953163f28e73c30b44ebe59ca738847deb129d3166920d"
  says: "a sender is set for Starknet, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x545f0c651652f202a61c156e5a0845dead138d4e", 30500]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Starknet counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000545f0c651652f202a61c156e5a0845dead138d4e0000000000000000000000000000000000000000000000000000000000007724"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Starknet counts with one required verifier, and one of 2 optional"
  for: [what, evidence-2, justification]
- id: "quorum-c9ca319f"
  call: "0xc9ca319f6da263910fd9b037ec3d817a814ef3d8"
  fn: "quorum()(uint64)"
  is: 3
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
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
  args: ["0x545f0c651652f202a61c156e5a0845dead138d4e"]
  is: "0x9df1e05105411914309396a30b89fa088719301e"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000545f0c651652f202a61c156e5a0845dead138d4e000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000077240000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  from: "0x9df1e05105411914309396a30b89fa088719301e"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000545f0c651652f202a61c156e5a0845dead138d4e000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000077240000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-key"
  code: "0x9df1e05105411914309396a30b89fa088719301e"
  is: "empty"
  says: "that account is a plain key"
  for: [notes]
- id: "delegate-sent"
  nonce: "0x9df1e05105411914309396a30b89fa088719301e"
  min: 164
  says: "transactions it has sent"
  for: [notes]
- id: "owner"
  call: "0x545f0c651652f202a61c156e5a0845dead138d4e"
  fn: "owner()(address)"
  is: "0x9df1e05105411914309396a30b89fa088719301e"
  says: "the owner, who sets the senders and the delegate"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/b83083ea1b678eedf7152e082c322bb5fbe49a74/message-minters-below-48/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/b83083ea1b678eedf7152e082c322bb5fbe49a74/message-minters-below-48/MintersBelow48.t.sol"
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

This contract is the LayerZero bridge of TEST: it mints TEST when a message from Starknet says so. The message counts once two verifiers have signed it with ECDSA keys. A quantum attacker who recovers four keys mints TEST at will.

## Evidence

- [Its code](https://etherscan.io/address/0x545f0c651652f202a61c156e5a0845dead138d4e#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Starknet through once two verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/b83083ea1b678eedf7152e082c322bb5fbe49a74/message-minters-below-48/run-1.txt), test keys in the verifiers' place mint 1 TEST, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

A sender is set for one chain, Starknet. Who can change it: 0x9df1e051, a plain account that has sent 164 transactions, sets the verifiers.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 16,174 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x9df1e05105411914309396a30b89fa088719301e
- Sourcify for 0x545f0c651652f202a61c156e5a0845dead138d4e: verified, name WBTCOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
