---
id: xavier-695b9797-dvn-mint
format: 2
title: "Forged bridge messages mint xavier without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x695b97972e476ad03e0b59391e0cf7bbca88c59e"
  name: "xavier"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x695b97972e476ad03e0b59391e0cf7bbca88c59e#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xbb2bb7efd5da8c3658c4b2b9095ff659bf5de256"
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
  source: "0x695b97972e476ad03e0b59391e0cf7bbca88c59e"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x695b97972e476ad03e0b59391e0cf7bbca88c59e"
  fn: "symbol()(string)"
  is: "xavier"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x695b97972e476ad03e0b59391e0cf7bbca88c59e"
  fn: "totalSupply()(uint256)"
  is: 2000000000000
  says: "the supply here is 0.000002 xavier"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x695b97972e476ad03e0b59391e0cf7bbca88c59e"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0x9db1a4043553a20942f81b4d3fa47b81ec50efeb5d683167169a0adb72017247"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x695b97972e476ad03e0b59391e0cf7bbca88c59e", 30168]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Solana counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000695b97972e476ad03e0b59391e0cf7bbca88c59e00000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Solana counts with one required verifier, no optional one"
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
  args: ["0x695b97972e476ad03e0b59391e0cf7bbca88c59e"]
  is: "0xbb2bb7efd5da8c3658c4b2b9095ff659bf5de256"
  says: "this account may change the verifiers"
  for: [justification, action, what, evidence-2]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000695b97972e476ad03e0b59391e0cf7bbca88c59e000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0xbb2bb7efd5da8c3658c4b2b9095ff659bf5de256"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action, what, evidence-2]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000695b97972e476ad03e0b59391e0cf7bbca88c59e000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, evidence-2, notes]
- id: "delegate-key"
  code: "0xbb2bb7efd5da8c3658c4b2b9095ff659bf5de256"
  is: "empty"
  says: "that account is a plain key"
  for: [what, evidence-2, notes]
- id: "delegate-sent"
  nonce: "0xbb2bb7efd5da8c3658c4b2b9095ff659bf5de256"
  min: 13
  says: "transactions it has sent"
  for: [what, evidence-2, notes]
- id: "owner"
  call: "0x695b97972e476ad03e0b59391e0cf7bbca88c59e"
  fn: "owner()(address)"
  is: "0xbb2bb7efd5da8c3658c4b2b9095ff659bf5de256"
  says: "the owner, who sets the senders and the delegate"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/MintersBelow36.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/e0857f9d64059e4efad1c906132b1708eb6cda49/minter-peers-7577/README.md"
  says: "Solana is the only chain with a peer, and the store there takes messages from 0x69b1ac63, not from this token"
  for: [what, notes]
- id: "routes-data"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/e0857f9d64059e4efad1c906132b1708eb6cda49/minter-peers-7577/solana.json"
  says: "what the store on Solana answered"
  for: [notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "parithosh:01a25a43-beea, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Read in full with its source, verified at its own address on Etherscan: the contract adds nothing to LayerZero's OFT, and line 85 mints the amount of a delivered message. One route, Solana: one verifier with quorum 2, so two keys; the owner, a plain key that has sent transactions, can set the verifiers, so one key is enough. The fork run mints the supply again and refuses one verifier short. The store on Solana takes messages from the other xavier token only, by the pinned reading."
  claims: "36b83f71d74307d2003b64b6b8b94d4f004a11627aac2b585508f40f2ce75423"
related: [xavier-69b1ac63-dvn-mint]
---

## What happens

This LayerZero bridge mints xavier when a message from Solana says so. Two forged verifier keys are enough, or one forged key of its owner, a plain key, which can switch the verifiers first. Almost none exists here today, and the store on Solana pays nothing for it: it obeys another xavier token.

## Evidence

- [Its code](https://etherscan.io/address/0x695b97972e476ad03e0b59391e0cf7bbca88c59e#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0xbb2bb7efd5da8c3658c4b2b9095ff659bf5de256) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Solana through once one verifier has signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt), test keys in the verifiers' place mint 0.000002 xavier, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

A sender is set for one chain, Solana. Who can change it: 0xbb2bb7ef, a plain account that has sent 13 transactions, sets the verifiers.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,493 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xbb2bb7efd5da8c3658c4b2b9095ff659bf5de256
- Etherscan for 0x695b97972e476ad03e0b59391e0cf7bbca88c59e: verified, name xavier
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Solana is the only route at the block (routes). One forged key of 0xbb2bb7ef, the owner, switches its verifiers first (delegate, switch).
- Where forged xavier can go: nowhere that pays. The store on Solana, which locks 19,003,820 xavier, is set to take messages from Ethereum only from the other xavier token, 0x69b1ac63 (routes).
- Not run: a pause by the team; the code has none.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed, with the source check run on Etherscan. The front gives the fewest keys by either path, and where forged tokens can go (#7577).
