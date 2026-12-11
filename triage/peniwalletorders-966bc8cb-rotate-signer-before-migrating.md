---
id: peniwalletorders-966bc8cb-rotate-signer-before-migrating
format: 2
title: Fill ledger's permits stop verifying if its fill authority takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the fill authority's account takes real code, and the owner re-keys it without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x966bc8cb316248e46bd6de7c09bc9774c5f4e8be"
  name: PeniwalletOrders
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x966bc8cb316248e46bd6de7c09bc9774c5f4e8be#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x43c2a3469d64da4695920eb78d62581811b0d14a"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new fillAuthority before replacing its account's code; the owner can do it at once.
evidence_level: bytecode
checks:
- id: name
  source: "0x966bc8cb316248e46bd6de7c09bc9774c5f4e8be"
  file: PeniwalletOrders.sol
  line: 93
  has: contract PeniwalletOrders is IPeniwalletOrders
  says: the verified contract names itself PeniwalletOrders
  for: [name]
- id: recover
  source: "0x966bc8cb316248e46bd6de7c09bc9774c5f4e8be"
  file: PeniwalletOrders.sol
  line: 733
  has: _recover(permitDigest, fill.permit) != authority
  says: a fill permit must recover to the stored fill authority, read live from storage before the check
  for: [what, evidence-1]
- id: rekey
  source: "0x966bc8cb316248e46bd6de7c09bc9774c5f4e8be"
  file: PeniwalletOrders.sol
  lines: [422, 425]
  has: fillAuthority = newFillAuthority
  says: the ledger owner alone replaces the fill authority, and the cancel authority beside it; zero switches the path off
  for: [action, justification]
- id: fill-auth
  call: "0x966bc8cb316248e46bd6de7c09bc9774c5f4e8be"
  fn: fillAuthority()(address)
  is: "0xe864372037b3ac2ac8d128cece146917a45d2eaf"
  says: the stored fill authority at the block
  for: [what, evidence-2]
- id: fill-auth-code
  code: "0xe864372037b3ac2ac8d128cece146917a45d2eaf"
  is: empty
  says: the fill authority's account is a plain key today, so it still signs
  for: [justification]
- id: cancel-auth
  call: "0x966bc8cb316248e46bd6de7c09bc9774c5f4e8be"
  fn: cancelAuthority()(address)
  is: "0x2410848e00597638123ef06472971102f2bcccae"
  says: the stored cancel authority at the block
  for: [what, notes]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L454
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

An unverified fill ledger for wallet orders records fills and batches only against permits signed by the stored fillAuthority, a plain key at the block, with cancellations under a separate cancel authority.

## Evidence

- The [verified code](https://etherscan.io/address/0x966bc8cb316248e46bd6de7c09bc9774c5f4e8be#code) recovers fill permits with its own 65-byte recover and reverts FillNotPermitted unless the signer equals the stored fill authority.
- `fillAuthority()` reads 0xe8643720…2eaf and `cancelAuthority()` reads 0x2410848e…ccae, both plain keys, at block 26,590,000 ([the account](https://etherscan.io/address/0x966bc8cb316248e46bd6de7c09bc9774c5f4e8be)).

## Reviewer notes

### Mechanism

Verified on Blockscout (contracts/orders/PeniwalletOrders.sol). The contract keeps per-account order states (orderState, fillState, fillStates, filled through batchUsed and epoch): a maker's signed order is filled by a taker when the fill authority's permit (hashFillPermit with expiry, bound to the chain and the ledger) recovers to the stored `fillAuthority` (the sweep's eq_storage), with batch fills under the same authority and cancellations signed by the `cancelAuthority` or the maker. Both authorities are set and plain keys at the block; the owner (a plain key) re-keys them. Under EIP-8151 the fill authority's account taking real code stops new fills until re-keyed; cancellations keep their own path.

### Checks

- Sourcify holds none; Blockscout verified the contract mid-session (29 source files, main file contracts/orders/PeniwalletOrders.sol)
- The owner reads a plain-key account (0 code) at the block; pendingOwner zero
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode; re-judged from verified source the same day when Blockscout verified the contract (task #536, rows 421 to 500).

### Questions

- Who operates the two authority keys, and whether fills ran after the block.
