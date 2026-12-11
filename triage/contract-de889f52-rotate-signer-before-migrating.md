---
id: contract-de889f52-rotate-signer-before-migrating
format: 2
title: Game's backend signature path has no role keys while in its setup phase
status: candidate
severity: INFORMATIONAL
justification: The game is in genesis with its role addresses unset, so no signature is checked and nothing breaks by migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xde889f5236eb085785d72fdf64507fcdad6ba510"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xde889f5236eb085785d72fdf64507fcdad6ba510#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action:
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0xde889f5236eb085785d72fdf64507fcdad6ba510"
  has: 600160a01b03165afa
  says: the code calls the ecrecover precompile through a masked-address helper (13 sites), one layout the fixed-gas scan misses
  for: [what, evidence-1]
- id: domain
  call: "0xde889f5236eb085785d72fdf64507fcdad6ba510"
  data: "0x84b0196e"
  is: "0x0f0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000001000000000000000000000000de889f5236eb085785d72fdf64507fcdad6ba51000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000160000000000000000000000000000000000000000000000000000000000000000844696e655265646f000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000131000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  says: the account names its EIP-712 domain DineRedo 1
  for: [what, evidence-1]
- id: game-phase
  call: "0xde889f5236eb085785d72fdf64507fcdad6ba510"
  fn: game()(uint8)
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: the game phase reads 0 (genesis) at the block, with endSetup not called
  for: [what, evidence-2, justification]
- id: brains
  call: "0xde889f5236eb085785d72fdf64507fcdad6ba510"
  fn: brains()(address)
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: the brains role reads the zero address at the block
  for: [what, evidence-2, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L439
  says: the post-snapshot bytecode sweep found this account comparing an ecrecover result with a stored address
  for: [what]
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for: [what]
sources:
- who: "skylenet:T-01a25f62-501b-7426-8751-299c03618695 (Claude)"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

An unverified on-chain game whose EIP-712 domain names DineRedo recovers signatures with the ecrecover precompile and compares them with stored role addresses (the sweep's flag).

## Evidence

- The [code](https://etherscan.io/address/0xde889f5236eb085785d72fdf64507fcdad6ba510#code) carries `game()`, `brains()`, `engines()`, `roundAt`, `seatsOf`, `isRegistered(bytes32)` and `eip712Domain()` naming DineRedo 1.
- `game()` reads 0 and `brains()` reads the zero address at block 26,590,000 ([the account](https://etherscan.io/address/0xde889f5236eb085785d72fdf64507fcdad6ba510)).

## Reviewer notes

### Mechanism

The dispatch decodes to a phased game: GENESIS, OPENING, SEALING, FIGHTING phases (game(), setup(), endSetup()), rounds and hours (roundAt, mintHourOf, DRAW_DELAY, OPEN_TIME), seats and tickets (seatsOf, tickets, payBook, feeDesk, fightPurse), and registered participants (isRegistered, rootsOf, beacon(uint64)) — the shape of a commit-reveal game whose backend key ("brains") signs moves or results that the contract recovers and compares with a stored role (the sweep's eq_storage). At the block the game is in genesis with the roles unset, so the signed path cannot run. payBook reads 0x75d410b1…0300 (a companion contract).

### Checks

- eth_getCode at block 26,590,000: 20,588 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- eip712Domain() returns the DineRedo domain with fields 0x0f; payBook() reads 0x75d410b10bf52e4cc0d4d9b221366a760ded0300
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which functions consume the recovered signature and which storage value each compares against, and who sets brains and engines when setup ends.
