---
id: contract-e11bcc9f-rotate-signer-before-migrating
format: 2
title: Flash-loan executor's policy signature path is closed while uninitialized
status: candidate
severity: INFORMATIONAL
justification: The policy signer and guardian are unset at the block, so no signature is checked and nothing breaks by migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xe11bcc9fd55b3957d4a45280ff5d379929a9e9da"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xe11bcc9fd55b3957d4a45280ff5d379929a9e9da#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xe4754d8237c9528fc23e81f9bb8f0aee9b646bf8"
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
  bytecode: "0xe11bcc9fd55b3957d4a45280ff5d379929a9e9da"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: policy-shape
  selector: "0xe11bcc9fd55b3957d4a45280ff5d379929a9e9da"
  fn: policySigner()
  says: the code stores a policy signer beside usedIntents(bytes32), configVersion, route limits and keeper controls
  for: [what]
- id: roles
  call: "0xe11bcc9fd55b3957d4a45280ff5d379929a9e9da"
  fn: policySigner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the policy signer is unset at the block, as is the guardian
  for: [what, evidence-2, justification]
- id: wiring
  call: "0xe11bcc9fd55b3957d4a45280ff5d379929a9e9da"
  fn: pool()(address)
  is: "0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2"
  says: the Aave v3 pool is wired (weth constant beside it), while the signing roles lag
  for: [what, evidence-2]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L481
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

An unverified flash-loan and swap executor wired to Aave v3 (flashLoan, executeOperation, swapExactIn with route limits and intent nonces) stores a policySigner for its signed policy path and keeper and guardian controls.

## Evidence

- The [code](https://etherscan.io/address/0xe11bcc9fd55b3957d4a45280ff5d379929a9e9da#code) carries `flashLoan`, `executeOperation`, `swapExactIn`, `policySigner()`, `usedIntents(bytes32)`, `configVersion()`, `routeLimits(bytes32)` and one ecrecover callsite.
- `policySigner()` and `guardian()` read the zero address while `pool()` reads the Aave v3 pool at block 26,590,000 ([the account](https://etherscan.io/address/0xe11bcc9fd55b3957d4a45280ff5d379929a9e9da)).

## Reviewer notes

### Mechanism

The dispatch decodes to an Ownable2Step + Pausable executor: Aave v3 flash loans (flashLoan, executeOperation with Unexpected guards), swaps with per-route limits and a config version, WETH deposits and withdrawals, keeper and profit-recipient controls, rescue paths, and a policySigner whose signature gates a policy path the sweep's eq_storage flagged (the recovered-compared-with-stored shape; the exact consumer is not decoded). At the block the pool wiring is set but the signing roles are not. Under EIP-8151 the policy signer's account taking real code would stop that path until re-keyed.

### Checks

- eth_getCode at block 26,590,000: 11,240 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- weth() reads the canonical WETH; the owner (0xe4754d82…) is set at the block
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which path consumes the policy signer's signature, and who will hold that key.
