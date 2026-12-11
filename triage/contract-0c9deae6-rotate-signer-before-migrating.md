---
id: contract-0c9deae6-rotate-signer-before-migrating
format: 2
title: Live token sale checks a signature against a stored role key
status: candidate
severity: INFORMATIONAL
justification: The sale is live with its roles as plain keys, so their accounts taking code would stop the signed path until re-keyed.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x0c9deae6eb9af6356deaed7b3f2270d4004466fc"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x0c9deae6eb9af6356deaed7b3f2270d4004466fc#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xbd48445b79f2baf57b3f9a3215ef6f202d63e499"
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
  bytecode: "0x0c9deae6eb9af6356deaed7b3f2270d4004466fc"
  has: 60019060a0016020604051602081039080840390855afa15
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: live-sale
  call: "0x0c9deae6eb9af6356deaed7b3f2270d4004466fc"
  fn: totalSold()(uint256)
  is: "0x00000000000000000000000000000000000000003d7a56517fb11eb7d00000"
  says: the sale has already sold tokens at the block and is not closed
  for: [what, evidence-2]
- id: lister
  call: "0x0c9deae6eb9af6356deaed7b3f2270d4004466fc"
  fn: lister()(address)
  is: "0xaecee4f1d0fc5136f56fc715e04582ecb665d4d2"
  says: the lister role is set at the block
  for: [what, evidence-2]
- id: guard
  call: "0x0c9deae6eb9af6356deaed7b3f2270d4004466fc"
  data: "0x6ad6d45b0000000000000000000000001111111111111111111111111111111111111111"
  from: "0xbd48445b79f2baf57b3f9a3215ef6f202d63e499"
  is: "0x"
  says: a read-only simulation of setLister by the admin succeeds, while a random caller reverts with the string Admin only
  for: [notes]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L449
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

An unverified tranched token sale (rounds, whitelist, a USDC/USDT and ETH price feed) is live at the block with tokens sold, a set lister and an admin, both plain keys.

## Evidence

- The [code](https://etherscan.io/address/0x0c9deae6eb9af6356deaed7b3f2270d4004466fc#code) carries `quote(uint8,address,address,uint256)`, `bought(address,uint8)`, `tranche(uint8)`, `lister()`, `setLister(address)`, `ethUsd()` and one ecrecover callsite.
- `totalSold()` reads about 44,500 units with `closed()` false, and `lister()` reads 0xaecee4f1…4d2, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0x0c9deae6eb9af6356deaed7b3f2270d4004466fc)).

## Reviewer notes

### Mechanism

The dispatch decodes to a multi-tranche sale: WHITELIST, ANGELS, TRANCHES, ROUND2, ROUND3 constants, tranche(uint8) and isOpen(uint8) windows, bought(address,uint8) per-buyer counters, quote(uint8,address,address,uint256) pricing against a Chainlink ETH feed (latestRoundData, ethUsd, maxPriceAge) with USDT and USDC as payment tokens, a treasury, sweep, and close/closed. setLister is admin-gated (the revert string "Admin only"). One OZ try-recover ecrecover site sits on the signed path, most plausibly a purchase authorization compared with the stored lister or admin, but the comparison target is not decoded from bytecode. Under EIP-8151 the role's account taking real code stops that path until the admin re-keys.

### Checks

- eth_getCode at block 26,590,000: 12,703 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- lister and admin both read plain-key accounts (0 code) at the block; paused() false
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which stored value the recovered purchase signature must match (the lister or the admin), and which entry point consumes it.
