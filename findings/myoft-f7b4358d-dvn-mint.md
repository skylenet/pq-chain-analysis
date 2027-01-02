---
id: myoft-f7b4358d-dvn-mint
format: 2
title: "Forged bridge messages mint TRUMP without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754"
  name: "MyOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xb29ad9eaabd4a00c1ef28a1806f03957b5fcafd8"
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
  source: "0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754"
  fn: "symbol()(string)"
  is: "TRUMP"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754"
  fn: "totalSupply()(uint256)"
  is: 3178998000000000000
  says: "the supply here is 3.179 TRUMP"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0x5579be065b9544d151404c2c356c373488542270bfb2765b69cf07c3ca47da1b"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754", 30168]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Solana counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000f7b4358d2c6b05a1bb98c947a56df64b5d6e675400000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Solana counts with two required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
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
  args: ["0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754"]
  is: "0xb29ad9eaabd4a00c1ef28a1806f03957b5fcafd8"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000f7b4358d2c6b05a1bb98c947a56df64b5d6e6754000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0xb29ad9eaabd4a00c1ef28a1806f03957b5fcafd8"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000f7b4358d2c6b05a1bb98c947a56df64b5d6e6754000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0xb29ad9eaabd4a00c1ef28a1806f03957b5fcafd8"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "delegate-threshold"
  call: "0xb29ad9eaabd4a00c1ef28a1806f03957b5fcafd8"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "it is a Safe that needs 3 of its 5 owners"
  for: [notes]
- id: "owner"
  call: "0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754"
  fn: "owner()(address)"
  is: "0xb29ad9eaabd4a00c1ef28a1806f03957b5fcafd8"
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
- id: "peers-read-7590"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/peers.txt"
  says: "what each peer is: burn-and-mint or an adapter, and what it holds"
  for: [what, notes]
- id: "home"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/README.md"
  says: "where forged tokens can go: the originals locked at the other end, paid to whoever sends the token home"
  for: [what, notes]
- id: "home-solana"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/release.txt"
  says: "Solana's store is an adapter (type 1) holding the escrow, accepts this token as its Ethereum peer, not paused, no rate limit"
  for: [what, notes]
- id: "safe-owners"
  call: "0xb29ad9eaabd4a00c1ef28a1806f03957b5fcafd8"
  fn: "getOwners()(address[])"
  is: ["0x0cb72c1f6a36c225a7e2b21712e8853a4a1acc47", "0x5bc6aa6ad117a8b50abf9e1658971f5da1968c5c", "0x73e9c017ad37e2113e709d8070cc9e1b28180e1e", "0x771dcacb96024d1e55fd21fe8a8187aa7ec9e77e", "0xe67db04d7eff4e9ec282ed929632d4ff058112d7"]
  says: "the Safe's owners"
  for: [what, notes]
- id: "owner-sent-5bc6"
  nonce: "0x5bc6aa6ad117a8b50abf9e1658971f5da1968c5c"
  min: 1
  says: "transactions this owner has sent"
  for: [what, notes]
- id: "owner-sent-73e9"
  nonce: "0x73e9c017ad37e2113e709d8070cc9e1b28180e1e"
  min: 1
  says: "transactions this owner has sent"
  for: [what, notes]
- id: "owner-sent-771d"
  nonce: "0x771dcacb96024d1e55fd21fe8a8187aa7ec9e77e"
  min: 1
  says: "transactions this owner has sent"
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
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: Solana and Base each need four keys (0x589dedbd 2, 0xd56e4eab 2); the Safe 0xb29ad9ea needs 3 of 5 owners, three of whom have sent transactions (nonces 1, 7, 16), so three keys switch the verifiers first; the Solana store is an adapter holding 24,238.676095 TRUMP, accepts this token as its peer for 30101, is not paused and has no rate limit; about $16,600, under $1 million so value.basis stays held; the Base peer burns and mints. MEDIUM holds."
  claims: "9174ccc2f0e56ab4aab7f50de13b75386c268889a7b9972c0520a94ab91d8973"
related: []
---

## What happens

TRUMP is a LayerZero token minted on a message from Solana or Base. Each route needs four forged verifier keys, or three keys of the Safe that sets them (3 of 5 owners), which can switch the verifiers first. Sent home to Solana, forged TRUMP releases the 24,238.68 TRUMP locked there.

## Evidence

- [Its code](https://etherscan.io/address/0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Solana through once two verifiers' quorums sign it: four keys. [Its delegate](https://etherscan.io/address/0xb29ad9eaabd4a00c1ef28a1806f03957b5fcafd8), a Safe that needs 3 of 5 owners, may replace them.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt), test keys in the verifiers' place mint 3.179 TRUMP, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Routes and the fewest keys each needs (routes): Solana and Base, two required verifiers each, 0x589dedbd (2 signers) and 0xd56e4eab (2): four keys. Who can change it: 0xb29ad9ea, a Safe that needs 3 of 5 owners; three of its owners have sent transactions (nonces 1, 7 and 16), so three keys switch the verifiers first (switch; refused from another account).

Where forged TRUMP can go: its store on Solana (6kfKnGubFEyX2GA1yrLS2RRbD1CBRnzVxSGepXMiR266) is an adapter (type 1) holding 24,238.676095 TRUMP in its escrow, accepts this token as its Ethereum peer for 30101, is not paused, has no rate limit, and the program's lz_receive pays an Adapter store from the escrow (home-solana). Its admin is 6cANSjymQoDWDbkVtjHFAfc3xWuwPy4jj2r9NyZi1wHp, also the program's upgrade authority. The Base peer burns and mints (peers-read-7590).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,493 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xb29ad9eaabd4a00c1ef28a1806f03957b5fcafd8
- Etherscan for 0xf7b4358d2c6b05a1bb98c947a56df64b5d6e6754: verified, name MyOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Every mainnet LayerZero v2 chain id in LayerZero's list read for a peer at block 26,740,000 (routes): Solana and Base.
- Fewest keys: 4 on each route; the switch: three keys of the Safe (3 of 5), fewer than any route needs.
- Runs: Solana (run). Not run: a pause by the team.
- Where forged TRUMP can go: its Solana store locks 24,238.676095 TRUMP and pays it on a message from here (home-solana).
- What it is worth: about $16,600 at a market price that no feed here checks, under $1 million, so `value.basis` stays `held`. `value.usd` leaves it out, because our price list has no feed for it.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7590): every open route read; the front gives the fewest forged keys by either path, the weakest route or switching the verifiers first (#7194), and where forged tokens can go.
