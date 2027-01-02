---
id: shareoft-c6b1f32a-dvn-mint
format: 2
title: "Forged bridge messages mint vShare without backing"
status: candidate
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345"
  name: "ShareOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345#code
  proxy_of: "0x718c96b73c8f01686f039c74bcef203f81b63434"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x0fb7479c331218535b07cd1a8b2405d0ee092b47"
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
  source: "0x718c96b73c8f01686f039c74bcef203f81b63434"
  file: "lib/devtools/packages/oft-evm-upgradeable/contracts/oft/OFTUpgradeable.sol"
  line: 94
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345"
  fn: "symbol()(string)"
  is: "vShare"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345"
  fn: "totalSupply()(uint256)"
  is: 454022000000000000
  says: "the supply here is 0.454 vShare"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345"
  fn: "peers(uint32)(bytes32)"
  args: [30110]
  is: "0x000000000000000000000000f9aea09a593f83829db2fd487ea847da8c64e4a0"
  says: "a sender is set for Arbitrum, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345", 30110]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from Arbitrum counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000c6b1f32a4eca94fe8d39a4fc948001147c2ae345000000000000000000000000000000000000000000000000000000000000759e"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d80000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Arbitrum counts with two required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-c9ca319f"
  call: "0xc9ca319f6da263910fd9b037ec3d817a814ef3d8"
  fn: "quorum()(uint64)"
  is: 3
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345"]
  is: "0x5b6c34ab7cc996790511d3d83cc78a1fad3b996f"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000c6b1f32a4eca94fe8d39a4fc948001147c2ae345000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759e0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d80000000000000000000000000000000000000000000000000000000000000000"
  from: "0x5b6c34ab7cc996790511d3d83cc78a1fad3b996f"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000c6b1f32a4eca94fe8d39a4fc948001147c2ae345000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759e0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d80000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-key"
  code: "0x5b6c34ab7cc996790511d3d83cc78a1fad3b996f"
  is: "empty"
  says: "that account is a plain key"
  for: [notes]
- id: "delegate-sent"
  nonce: "0x5b6c34ab7cc996790511d3d83cc78a1fad3b996f"
  min: 476
  says: "transactions it has sent"
  for: [notes]
- id: "owner"
  call: "0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345"
  fn: "owner()(address)"
  is: "0x5b6c34ab7cc996790511d3d83cc78a1fad3b996f"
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

This contract is the LayerZero bridge of vShare: it mints vShare when a message from Arbitrum says so. The message counts once two verifiers have signed it with ECDSA keys. A quantum attacker who recovers five keys mints vShare at will.

## Evidence

- [Its code](https://etherscan.io/address/0x718c96b73c8f01686f039c74bcef203f81b63434#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Arbitrum through once two verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/b83083ea1b678eedf7152e082c322bb5fbe49a74/message-minters-below-48/run-1.txt), test keys in the verifiers' place mint 0.454 vShare, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 94.

Peers are set for 2 chains; the run uses Arbitrum. Who can change it: 0x5b6c34ab, a plain account that has sent 476 transactions, sets the verifiers.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 1,201 bytes
- EIP-1967 implementation slot at block 26,740,000: 0x718c96b73c8f01686f039c74bcef203f81b63434
- EIP-1967 admin slot at block 26,740,000: 0x0fb7479c331218535b07cd1a8b2405d0ee092b47
- Sourcify for 0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345: verified, name TransparentUpgradeableProxy
- Sourcify for 0x718c96b73c8f01686f039c74bcef203f81b63434: verified, name ShareOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
