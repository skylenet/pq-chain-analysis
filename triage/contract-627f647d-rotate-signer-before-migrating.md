---
id: contract-627f647d-rotate-signer-before-migrating
format: 2
title: Owner-set wallet's executes stop verifying if enough owners take code
status: candidate
severity: INFORMATIONAL
justification: Executes verify against a stored owner-set tree, and the delayed addOwner re-keys it before any migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x627f647d2571c439dc99540cac6e8781acf74466"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x627f647d2571c439dc99540cac6e8781acf74466#code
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
  bytecode: "0x627f647d2571c439dc99540cac6e8781acf74466"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: owner-shape
  selector: "0x627f647d2571c439dc99540cac6e8781acf74466"
  fn: addOwner(bytes32,address,uint256)
  says: the code registers owners into a hashed set (LEAF_TYPEHASH, hasOwner) with a DELAY, and executes batches of calls
  for: [what]
- id: delay
  call: "0x627f647d2571c439dc99540cac6e8781acf74466"
  fn: DELAY()(uint256)
  is: "0x0000000000000000000000000000000000000000000000000000000000015180"
  says: owner changes carry an 86,400-second delay, so rotation must be scheduled early
  for: [what, notes]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L488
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

An unverified owner-set wallet registers owners into a hashed set (LEAF_TYPEHASH, hasOwner, a domain separator) and executes call batches against signatures recovered with the ecrecover precompile, with owner changes delayed by a day.

## Evidence

- The [code](https://etherscan.io/address/0x627f647d2571c439dc99540cac6e8781acf74466#code) carries `addOwner(bytes32,address,uint256)`, `hasOwner(bytes32)`, `execute((address,uint256,bytes)[])`, `LEAF_TYPEHASH()`, `DOMAIN_SEPARATOR()` and one ecrecover callsite.
- `DELAY()` reads 86,400 seconds and the domain separator is configured at block 26,590,000 ([the account](https://etherscan.io/address/0x627f647d2571c439dc99540cac6e8781acf74466)).

## Reviewer notes

### Mechanism

The dispatch decodes to a key-set wallet: register and addOwner grow a hashed owner set (each leaf bound by LEAF_TYPEHASH over the domain), PendingExists guards one pending change, and DELAY times it. The execute paths recover signatures and require the signer to be in the stored owner set (the sweep's eq_storage; the exact comparison is not decoded). The ADMIN constant reads a sentinel (0x…0100…0). At the block the set is live. Under EIP-8151 an owner's account with real code fails recovery; once enough owners are affected, executions stop until the delayed re-key applies.

### Checks

- eth_getCode at block 26,590,000: 7,032 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- ADMIN() reads 0x…0001 followed by zeros, a flag-shaped constant; value 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- How many owners are registered and which value the recovered signature must match (a leaf hash or the owner address), and who holds the keys.
