---
id: stonebtclayerzeroadapter-8e38a978-dvn-mint
format: 2
title: "Forged bridge messages mint SSBTC without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d"
  name: "StoneBTCLayerZeroAdapter"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xc1364ad857462e1b60609d9e56b5e24c5c21a312"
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
  source: "0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d"
  file: "StoneBTCLayerZeroAdapter.sol"
  line: 3565
  has: "IStoneBTC(address(innerToken)).mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "token"
  call: "0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d"
  fn: "token()(address)"
  is: "0xdc939bee0e1ccd198a5af5ac1f90ea0b8ee03cd0"
  says: "the token this adapter mints"
  for: [what]
- id: "symbol"
  call: "0xdc939bee0e1ccd198a5af5ac1f90ea0b8ee03cd0"
  fn: "symbol()(string)"
  is: "SSBTC"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xdc939bee0e1ccd198a5af5ac1f90ea0b8ee03cd0"
  fn: "totalSupply()(uint256)"
  is: 20000000000000
  says: "the supply here is 2e-05 SSBTC"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x0000000000000000000000002b1d947f995cdad9ee38aed2096c75fcbb47ec8d"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa90000000000000000000000008e38a978f7d14ad01f8e78573c1e5017a80ea48d0000000000000000000000000000000000000000000000000000000000007596"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from BNB Chain counts with one required verifier, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d"]
  is: "0xc1364ad857462e1b60609d9e56b5e24c5c21a312"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000008e38a978f7d14ad01f8e78573c1e5017a80ea48d000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0xc1364ad857462e1b60609d9e56b5e24c5c21a312"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000008e38a978f7d14ad01f8e78573c1e5017a80ea48d000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-key"
  code: "0xc1364ad857462e1b60609d9e56b5e24c5c21a312"
  is: "empty"
  says: "that account is a plain key"
  for: [notes]
- id: "delegate-sent"
  nonce: "0xc1364ad857462e1b60609d9e56b5e24c5c21a312"
  min: 1290
  says: "transactions it has sent"
  for: [notes]
- id: "owner"
  call: "0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d"
  fn: "owner()(address)"
  is: "0xc1364ad857462e1b60609d9e56b5e24c5c21a312"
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
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "every open route's verifier set and the fewest keys each app needs"
  for: [what, notes]
- id: "peers"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "the BNB Chain and Scroll peers hold 0 SSBTC and mint on receive; nothing is locked"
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-read at block 26,740,000: both routes need two keys, the delegate 0xc1364ad8 is one plain key that switches them, and both peers hold 0 SSBTC."
  claims: "0e991efd5a7eb4f324ee7da1737c2acc7e6465c458997432d67c85e1f50e0eb4"
related: []
---


## What happens

This LayerZero bridge mints SSBTC on a message from BNB Chain or Scroll. Two forged verifier keys are enough, or one forged key of the delegate 0xc1364ad8, a plain key, which can switch the verifiers first. Either way a quantum attacker mints SSBTC at will.

## Evidence

- [Its code](https://etherscan.io/address/0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d#code) mints whatever amount a delivered message states.
- [One key](https://etherscan.io/address/0xc1364ad857462e1b60609d9e56b5e24c5c21a312) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once one verifier has signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt), test keys in the verifiers' place mint 2e-05 SSBTC, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The adapter then checks the sender it has on file for that chain and mints at StoneBTCLayerZeroAdapter.sol line 3565.

Peers are set for 2 chains, BNB Chain and Scroll; the run uses BNB Chain. Both routes need two keys: one required verifier (589dedbd quorum 2). Who can change it: 0xc1364ad8, a plain account that has sent 1,290 transactions, is both the owner and the delegate and sets the verifiers.

A shorter way in: one forged key of the delegate switches the verifiers at once, fewer than the two the verifiers need (switch).

Where forged SSBTC could go: the BNB Chain and Scroll peers hold 0 SSBTC and mint on receive; nothing is locked.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,392 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xc1364ad857462e1b60609d9e56b5e24c5c21a312
- Sourcify for 0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d: verified, name StoneBTCLayerZeroAdapter
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Routes read at block 26,740,000: BNB Chain and Scroll, each two keys (peer, library, verifiers, quorum-589dedbd, routes); the delegate 0xc1364ad8 needs one key (delegate, switch).
- Peers on other chains (peers): on BNB Chain and Scroll token() is SSBTC and the peer holds 0; each peer's lzReceive with one unit pays, so it mints on receive and nothing is locked.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: front corrected: two forged verifier keys on BNB Chain or Scroll, or one forged key of the delegate 0xc1364ad8, which can switch the verifiers first (#7194, #7528).
