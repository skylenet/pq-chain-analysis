---
id: contract-561426b8-rotate-signer-before-migrating
format: 2
title: Vault token's co-signer stops working if two signers' accounts take code
status: candidate
severity: INFORMATIONAL
justification: The signer set is stored and below quorum nothing moves, but the guardian can re-key it before any migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x561426b8205730f00597bfde802adc549b4b16fc"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x561426b8205730f00597bfde802adc549b4b16fc#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xc4e5bb484f97a99169732931fcc0b5ab503a798d"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Re-key the signer list before any signer's account takes code; deposits and limits are unaffected.
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0x561426b8205730f00597bfde802adc549b4b16fc"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, with a second precompile call site beside it
  for: [what, evidence-1]
- id: signer-list
  call: "0x561426b8205730f00597bfde802adc549b4b16fc"
  data: "0xd24df893"
  is: "0x000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000002d9adbe827b8501dfb71e1b740f443cf38337b830000000000000000000000005b1ea69c8d8e909d6bed3e2363cae89614c1f78f0000000000000000000000008972724215d38e6b8bd3b82b4737221f9945af34"
  says: the stored signer list holds three addresses at the block
  for: [what, evidence-2]
- id: threshold
  call: "0x561426b8205730f00597bfde802adc549b4b16fc"
  fn: threshold()(uint256)
  is: "0x0000000000000000000000000000000000000000000000000000000000000002"
  says: two of the three signers must approve each vault operation
  for: [what, justification]
- id: signers-plain
  code: "0x2d9adbe827b8501dfb71e1b740f443cf38337b83"
  is: empty
  says: the first signer's account is a plain key today, as are the other two
  for: [justification]
- id: epoch
  call: "0x561426b8205730f00597bfde802adc549b4b16fc"
  fn: epoch()(uint256)
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: the spending epoch has not started at the block
  for: [what]
- id: guardian
  call: "0x561426b8205730f00597bfde802adc549b4b16fc"
  fn: guardian()(address)
  is: "0xc4e5bb484f97a99169732931fcc0b5ab503a798d"
  says: the guardian that manages limits at the block
  for: [admin, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L457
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

An unverified vault token credits deposits and moves them only on operations approved by two of three stored signers, recovered with the ecrecover precompile against the stored list. The three signers are plain keys at the block and the epoch has not started.

## Evidence

- The [code](https://etherscan.io/address/0x561426b8205730f00597bfde802adc549b4b16fc#code) carries `signerList()`, `threshold()`, `deposit`, `approve`, `move`, `invoke`, `sweep`, per-address limits and an ecrecover callsite.
- `signerList()` reads three plain-key addresses and `threshold()` reads 2 at block 26,590,000 ([the account](https://etherscan.io/address/0x561426b8205730f00597bfde802adc549b4b16fc)).

## Reviewer notes

### Mechanism

The same vault-token design as the sibling deployment 0x4d8710f7 (its separate code family, but the identical configuration): deposits (deposit, approve) credit deposited/assets per depositor, and moves (move, invoke, sweep) carry an order id and need signatures from `threshold()` of the stored `signerList()` addresses, recovered with the ecrecover precompile (the sweep's eq_storage), with per-address daily limits (limits, pendingLimits, proposeLimits, setLimits, dayWindow, OverCap, Overspent) and an epoch guard (epoch, startEpoch, TooEarly). The same three plain-key signers (0x2d9adbe8…, 0x5b1ea69c…, 0x89727242…) and the same guardian (0xc4e5bb48…) serve both deployments. Under EIP-8151, signer accounts with real code stop recovering; below quorum (2 of 3) nothing moves until re-keyed.

### Checks

- eth_getCode at block 26,590,000: 17,629 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- guardian() reads 0xc4e5bb48…798d, a plain key; deposited() and extensions() read 0; paused() false
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which function re-keys the signer list, and why two deployments share one signer set and guardian.
