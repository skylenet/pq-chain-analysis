---
id: contract-b1a40a9e-rotate-signer-before-migrating
format: 2
title: Ticket game's stored signer stops verifying if its account takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xb1a40a9efc6f9ffc8f2c2840dea1229f2453e875"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xb1a40a9efc6f9ffc8f2c2840dea1229f2453e875#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x09d373c4b269dbf64eb6e31cc34df3fe31e87547"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new signer before replacing the signer account's code; the owner can do it at once.
evidence_level: bytecode
checks:
- id: signer-getter
  selector: "0xb1a40a9efc6f9ffc8f2c2840dea1229f2453e875"
  fn: signer()
  says: the code has a stored signer beside the ECDSA invalid-signature errors
  for: [what]
- id: set-signer
  selector: "0xb1a40a9efc6f9ffc8f2c2840dea1229f2453e875"
  fn: setSigner(address)
  says: the code has a function that replaces the signer
  for: [action]
- id: signer
  call: "0xb1a40a9efc6f9ffc8f2c2840dea1229f2453e875"
  fn: signer()(address)
  is: "0x7974cda045fd708ebe4c5e5e1780c72cb568c151"
  says: the stored signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x7974cda045fd708ebe4c5e5e1780c72cb568c151"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: guard
  call: "0xb1a40a9efc6f9ffc8f2c2840dea1229f2453e875"
  data: "0x6c19e7830000000000000000000000001111111111111111111111111111111111111111"
  from: "0x09d373c4b269dbf64eb6e31cc34df3fe31e87547"
  is: "0x"
  says: a read-only simulation of setSigner by the owner succeeds, while a random caller reverts with OwnableUnauthorizedAccount
  for: [action, justification]
- id: owner-code
  code: "0x09d373c4b269dbf64eb6e31cc34df3fe31e87547"
  is: delegation
  says: the owner is an EIP-7702-delegated account at the block, which still calls directly
  for: [justification, notes]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L440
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

An unverified ticket-and-levels game stores a signer that the sweep's flag ties to an ecrecover comparison, and the ECDSA invalid-signature errors show a live verification path. The signer is a plain key at the block.

## Evidence

- The [code](https://etherscan.io/address/0xb1a40a9efc6f9ffc8f2c2840dea1229f2453e875#code) carries `signer()`, `setSigner(address)`, `draw(address)`, `claim()`, `hook()` and `router()`, with the ECDSA invalid-signature errors.
- `signer()` reads 0x7974cda0…c151, a plain key, and a simulated setSigner succeeds only from the owner, at block 26,590,000 ([the account](https://etherscan.io/address/0xb1a40a9efc6f9ffc8f2c2840dea1229f2453e875)).

## Reviewer notes

### Mechanism

The contract runs a ticketed game (ticketsOf, MAX_TICKETS, cfgOf with MIN_CAP/MAX_CAP, levels, kingOf, lightOf, owed, totalHeld) with a hook (hook() reads 0x0bc6f633…, a 23,912-byte companion) and a router. The stored `signer` backs an ECDSA path somewhere in the draw/claim flow (the sweep's eq_storage; a simulated draw without a signature succeeds, and claim reverts 0x969bf728 for an unentitled caller, so the exact gated function is not decoded). setSigner is owner-gated; the owner is an EIP-7702-delegated account, whose direct calls keep working under EIP-8151, so re-keying stays possible.

### Checks

- eth_getCode at block 26,590,000: 17,982 bytes; no EIP-7702 designator on the account itself; not a proxy; Sourcify and Blockscout hold no verified source
- unit() reads 2,450,000,000,000,000; pendingOwner() reads zero
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which function consumes the stored signer's signature (a draw authorization, a claim, or the hook), and who operates that key.
