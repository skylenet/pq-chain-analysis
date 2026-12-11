---
id: contract-05b07f49-rotate-signer-before-migrating
format: 2
title: Paymaster's timelocked signer is unset, so its signed path is closed
status: candidate
severity: INFORMATIONAL
justification: The signer is unset at the block, so no signature is checked, and the owner re-keys it through a scheduled delay.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x05b07f492dc2f2f98ebbd7e7817afe5256d3976f"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x05b07f492dc2f2f98ebbd7e7817afe5256d3976f#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x899c9031d08f8c488468911f0a1c21e9a64b3cc9"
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
- id: signer-shape
  selector: "0x05b07f492dc2f2f98ebbd7e7817afe5256d3976f"
  fn: proposeSigner(address)
  says: the paymaster re-keys its signer through proposeSigner, applySigner and cancelSigner with a pending eta, bounded by MAX_DELAY
  for: [what]
- id: signer
  call: "0x05b07f492dc2f2f98ebbd7e7817afe5256d3976f"
  fn: signer()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the signer is unset at the block, so no signature path has a key to check against
  for: [what, evidence-2, justification]
- id: no-pending
  call: "0x05b07f492dc2f2f98ebbd7e7817afe5256d3976f"
  fn: pendingSigner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: no signer rotation is pending at the block either
  for: [what, evidence-2, justification]
- id: owner-code
  code: "0x899c9031d08f8c488468911f0a1c21e9a64b3cc9"
  is: delegation
  says: the owner is an EIP-7702-delegated account at the block, which still calls directly
  for: [justification, notes]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L451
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

An unverified ERC-4337-style sponsorship paymaster (addStake, deposit, withdrawTo, linked accounts with a qualification window) carries a timelocked signer flow, but the signer is unset and no rotation is pending at the block, so no signature is checked and nothing breaks by migration.

## Evidence

- The [code](https://etherscan.io/address/0x05b07f492dc2f2f98ebbd7e7817afe5256d3976f#code) carries `signer()`, `proposeSigner(address)`, `applySigner()`, `cancelSigner()`, `pendingSignerEta()`, `MAX_DELAY()`, `addStake(uint32)` and `linkNonce(address)`.
- `signer()` and `pendingSigner()` read the zero address at block 26,590,000 ([the account](https://etherscan.io/address/0x05b07f492dc2f2f98ebbd7e7817afe5256d3976f)).

## Reviewer notes

### Mechanism

The contract couples a paymaster (stake, deposits, sponsored qualification windows, linked addresses with nonces) with a delayed-signer module of the same shape as the 0x4f353ba2 family: the owner proposes a signer, it applies after an eta bounded by MAX_DELAY (2,592,000 seconds), and the signer then authorizes the paymaster's sponsored operations by signature (the sweep's eq_storage). At the block the module is dormant: signer zero, no pending rotation, guardian zero. The owner is an EIP-7702-delegated account, whose direct calls keep working under EIP-8151.

### Checks

- eth_getCode at block 26,590,000: 16,064 bytes; no EIP-7702 designator on the account itself; not a proxy; Sourcify and Blockscout hold no verified source
- MAX_DELAY() reads 2,592,000 seconds; the EIP-712 domain typehash constant appears once
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which sponsored path consumes the signer's signature once set, and who will hold it.
