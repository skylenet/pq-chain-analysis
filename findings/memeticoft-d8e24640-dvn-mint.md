---
id: memeticoft-d8e24640-dvn-mint
format: 2
title: "Forged bridge messages mint memetic without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677"
  name: "MemeticOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x3c58e2925aa4d63d7b2eb9442d5eeac1e5608fa6"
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
  source: "0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677"
  fn: "symbol()(string)"
  is: "memetic"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677"
  fn: "totalSupply()(uint256)"
  is: 466426805132653000000000000
  says: "the supply here is 466,426,805 memetic"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x000000000000000000000000d8e24640a0b4a9af643fa7a9890e9ef3de0d5677"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677", 30184]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Base counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000d8e24640a0b4a9af643fa7a9890e9ef3de0d567700000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Base counts with two required verifiers, no optional one"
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
  args: ["0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677"]
  is: "0x3c58e2925aa4d63d7b2eb9442d5eeac1e5608fa6"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000d8e24640a0b4a9af643fa7a9890e9ef3de0d5677000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x3c58e2925aa4d63d7b2eb9442d5eeac1e5608fa6"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000d8e24640a0b4a9af643fa7a9890e9ef3de0d5677000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-key"
  code: "0x3c58e2925aa4d63d7b2eb9442d5eeac1e5608fa6"
  is: "empty"
  says: "that account is a plain key"
  for: [notes]
- id: "delegate-sent"
  nonce: "0x3c58e2925aa4d63d7b2eb9442d5eeac1e5608fa6"
  min: 24
  says: "transactions it has sent"
  for: [notes]
- id: "owner"
  call: "0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677"
  fn: "owner()(address)"
  is: "0x3c58e2925aa4d63d7b2eb9442d5eeac1e5608fa6"
  says: "the owner, who sets the senders and the delegate"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/MintersBelow38.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/routes.txt"
  says: "every route read at block 26,740,000: its peer, verifier set, quorum keys and the delegate's keys"
  for: [what, notes]
- id: "peers-read"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/peers.txt"
  says: "what each peer is: burn-and-mint or an adapter, and what it holds"
  for: [what, notes]
- id: "home"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/README.md"
  says: "where forged tokens can go: the originals locked at the other end, paid to whoever sends the token home"
  for: [what, notes]
- id: "home-release"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/release.txt"
  says: "the lockbox pays the whole escrow on a message from the Ethereum token; one more unit, another sender and another caller are refused"
  for: [what, notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: three routes (Base, Ink, Robinhood Chain) each need three keys (0x589dedbd 2, 0xa59ba433 1); one plain key, the delegate 0x3c58e292 (nonce 24), can switch the verifiers first; the Robinhood Chain adapter holds 723,157,108.724126 memetic and pays it on a message from the Ethereum token (the full escrow passes; one unit more, another sender and another caller are refused); Base and Ink peers burn and mint; no market price found, value.basis held. MEDIUM holds."
  claims: "70f78ba6fc1376536a5d8444c0f180278c9e02790b44d4d9fe3fd634a29e1e40"
related: []
---

## What happens

memetic is a LayerZero token minted on a message from Base, Ink or Robinhood Chain. Each route needs three forged verifier keys, or one forged key of the delegate, which can switch the verifiers first. Sent home to Robinhood Chain, forged memetic releases the 723,157,109 locked there.

## Evidence

- [Its code](https://etherscan.io/address/0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x3c58e2925aa4d63d7b2eb9442d5eeac1e5608fa6) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Base through once two verifiers' quorums sign it: three keys.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt), test keys in the verifiers' place mint 466,426,805 memetic, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Routes and the fewest keys each needs (routes): Base, Ink and Robinhood Chain, two required verifiers each, 0x589dedbd (2 signers) and 0xa59ba433 (1): three keys. Who can change it: 0x3c58e292, a plain key that has sent 24 transactions, sets the verifiers (switch; refused from another account) and is the owner.

Where forged memetic can go: its adapter on Robinhood Chain locks 723,157,108.724126 memetic and accepts this token as its Ethereum peer; a message from here pays it out (home-release). Its owner there is 0x2cb1468e. The Base and Ink peers burn and mint (peers-read).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 14,567 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x3c58e2925aa4d63d7b2eb9442d5eeac1e5608fa6
- Sourcify for 0xd8e24640a0b4a9af643fa7a9890e9ef3de0d5677: verified, name MemeticOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Every mainnet LayerZero v2 chain id in LayerZero's list read for a peer at block 26,740,000 (routes): Base, Ink and Robinhood Chain.
- Fewest keys: 3 on each route; the switch: one key, fewer than any route needs.
- Runs: Base (run). Not run: a pause by the team.
- Where forged memetic can go: its adapter on Robinhood Chain (0x97ca7090551f07bf19aeb6f822fe5e32bd5235e2) locks 723,157,108.724126 memetic and pays it on a message from here (home-release).
- What it is worth: no market price was found for memetic, so nothing shows it above $1 million; `value.basis` stays `held` and `value.usd` leaves it out, because our price list has no feed for it.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7590): every open route read; the front gives the fewest forged keys by either path, the weakest route or switching the verifiers first (#7194), and where forged tokens can go.
