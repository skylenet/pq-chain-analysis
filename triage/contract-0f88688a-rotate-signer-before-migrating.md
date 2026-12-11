---
id: contract-0f88688a-rotate-signer-before-migrating
format: 2
title: NAV oracle's per-token signers stop verifying if their accounts take code
status: candidate
severity: INFORMATIONAL
justification: Each token's NAV signer is stored and re-keyable by setSigner, so holders rotate before their accounts take code.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x0f88688aa618028a09093ed2171e3e859177c8e8"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x0f88688aa618028a09093ed2171e3e859177c8e8#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xd57258de8e186d779734073dfbe09d23747f2f77"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new per-token signer with setSigner before the signer's account takes code; the owner can do it at once.
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0x0f88688aa618028a09093ed2171e3e859177c8e8"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: nav-shape
  selector: "0x0f88688aa618028a09093ed2171e3e859177c8e8"
  fn: getPriceData(address)
  says: the code serves signed NAV data per token (getNAV, signerOf(address), DeviationTooHigh) with an EIP-712 domain
  for: [what]
- id: rekey
  selector: "0x0f88688aa618028a09093ed2171e3e859177c8e8"
  fn: setSigner(address,address)
  says: the code replaces a token's signer, and removeSigner(address) beside it
  for: [action]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L478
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

An unverified NAV oracle serves signed price data per token, verified against the signer stored for that token (signerOf) and bounded by a deviation guard. The owner re-keys a token's signer with setSigner.

## Evidence

- The [code](https://etherscan.io/address/0x0f88688aa618028a09093ed2171e3e859177c8e8#code) carries `getNAV(address)`, `getPriceData(address)`, `signerOf(address)`, `setSigner(address,address)`, `removeSigner(address)` and one ecrecover callsite.
- `owner()` reads 0xd57258de…2f77 at block 26,590,000 ([the account](https://etherscan.io/address/0x0f88688aa618028a09093ed2171e3e859177c8e8)).

## Reviewer notes

### Mechanism

The contract is a per-token NAV oracle: each token's data (getPriceData, getNAV with a deviation bound) is signed by the key stored in `signerOf(token)`, recovered with the ecrecover precompile and compared against it (the sweep's eq_storage). setSigner(address, address) is owner-gated; the owner reads a plain-key account at the block. Under EIP-8151 a token signer's account with real code stops that token's NAV updates until re-keyed.

### Checks

- eth_getCode at block 26,590,000: 14,411 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- The ecrecover site sits at code offset 0xbab
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which tokens have signers set at the block, and who operates those keys.
