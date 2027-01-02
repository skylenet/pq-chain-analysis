---
id: xombol-c064a358-dvn-mint
format: 2
title: "Forged bridge messages mint XOM without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xc064a35898d69f2c84d0094c603985ba1490a52b"
  name: "Xombol"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc064a35898d69f2c84d0094c603985ba1490a52b#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xcdb199a0bc395cc1309b50bad54f4208b4714e64"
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
  source: "0xc064a35898d69f2c84d0094c603985ba1490a52b"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xc064a35898d69f2c84d0094c603985ba1490a52b"
  fn: "symbol()(string)"
  is: "XOM"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xc064a35898d69f2c84d0094c603985ba1490a52b"
  fn: "totalSupply()(uint256)"
  is: 100033000000000000000000
  says: "the supply here is 100,033 XOM"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xc064a35898d69f2c84d0094c603985ba1490a52b"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xc064a35898d69f2c84d0094c603985ba1490a52b", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b0000000000000000000000000000000000000000000000000000000000007596"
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
  args: ["0xc064a35898d69f2c84d0094c603985ba1490a52b"]
  is: "0xcdb199a0bc395cc1309b50bad54f4208b4714e64"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0xcdb199a0bc395cc1309b50bad54f4208b4714e64"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-key"
  code: "0xcdb199a0bc395cc1309b50bad54f4208b4714e64"
  is: "empty"
  says: "that account is a plain key"
  for: [notes]
- id: "delegate-sent"
  nonce: "0xcdb199a0bc395cc1309b50bad54f4208b4714e64"
  min: 36
  says: "transactions it has sent"
  for: [notes]
- id: "owner"
  call: "0xc064a35898d69f2c84d0094c603985ba1490a52b"
  fn: "owner()(address)"
  is: "0xcdb199a0bc395cc1309b50bad54f4208b4714e64"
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
  says: "the EVM peers are the token itself and hold only their own balances; the Solana Native store escrow holds 0"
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-read at block 26,740,000: all eight routes need two keys, the delegate 0xcdb199a0 is one plain key that switches them, and no peer holds a lockbox."
  claims: "6722f2e06ffd23629b9cecc7a363ebdda6a2becdb5fbc848e0c1a0ef85321569"
related: []
---


## What happens

This LayerZero bridge mints XOM on a message from any of its eight routes. Two forged verifier keys are enough, or one forged key of the delegate 0xcdb199a0, a plain key, which can switch the verifiers first. Either way a quantum attacker mints XOM at will.

## Evidence

- [Its code](https://etherscan.io/address/0xc064a35898d69f2c84d0094c603985ba1490a52b#code) mints whatever amount a delivered message states.
- [One key](https://etherscan.io/address/0xcdb199a0bc395cc1309b50bad54f4208b4714e64) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once one verifier has signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt), test keys in the verifiers' place mint 100,033 XOM, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 8 chains: BNB Chain, Avalanche, Polygon, Arbitrum, Optimism, Solana, Base and Sonic; the run uses BNB Chain. Every route needs two keys: one required verifier (589dedbd quorum 2). Who can change it: 0xcdb199a0, a plain account that has sent 36 transactions, is both the owner and the delegate and sets the verifiers.

A shorter way in: one forged key of the delegate switches the verifiers at once, fewer than the two the verifiers need (switch).

Where forged XOM could go: the EVM peers are the token itself and hold only their own balances (26,200 XOM on BNB Chain, 20,400 on Base, 101,200 on Sonic), not lockboxes; the Solana OFT Store is a Native store whose escrow holds 0.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,493 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xcdb199a0bc395cc1309b50bad54f4208b4714e64
- Etherscan for 0xc064a35898d69f2c84d0094c603985ba1490a52b: verified, name Xombol
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Routes read at block 26,740,000: BNB Chain, Avalanche, Polygon, Arbitrum, Optimism, Solana, Base and Sonic, each two keys (peer, library, verifiers, quorum-589dedbd, routes); the delegate 0xcdb199a0 needs one key (delegate, switch).
- Peers on other chains (peers): the EVM peers are the token itself and hold only their own balances; the Solana OFT Store is Native with escrow balance 0 and PeerConfig 30101 naming this token.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: front corrected: two forged verifier keys on every one of its eight routes, or one forged key of the delegate 0xcdb199a0, which can switch the verifiers first (#7194, #7528).
