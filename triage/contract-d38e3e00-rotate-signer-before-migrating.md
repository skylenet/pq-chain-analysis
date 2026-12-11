---
id: contract-d38e3e00-rotate-signer-before-migrating
format: 2
title: Claims contract's stored signer stops verifying if its account takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xd38e3e00e1c81298fe98213fab11f2b363c4c6e2"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xd38e3e00e1c81298fe98213fab11f2b363c4c6e2#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x412d847eab04001f85d0d4c02ebbab6caf73ec22"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new signer with setSigner before replacing the signer account's code; the owner can do it at once.
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0xd38e3e00e1c81298fe98213fab11f2b363c4c6e2"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: setter
  selector: "0xd38e3e00e1c81298fe98213fab11f2b363c4c6e2"
  fn: setSigner(address)
  says: the code has a function that replaces the signer, beside claimers(uint8) and token wiring (cigToken, usdcToken, punksV2)
  for: [action]
- id: signer
  call: "0xd38e3e00e1c81298fe98213fab11f2b363c4c6e2"
  fn: signer()(address)
  is: "0x1468d204143f926cd4cd9e4710301251c29a6145"
  says: the stored signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x1468d204143f926cd4cd9e4710301251c29a6145"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L475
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

An unverified claims contract over an NFT collection and USDC carries a signature path against the stored signer, a plain key at the block, re-keyable only by the owner.

## Evidence

- The [code](https://etherscan.io/address/0xd38e3e00e1c81298fe98213fab11f2b363c4c6e2#code) carries `signer()`, `setSigner(address)`, `claimers(uint8)`, `cigToken()`, `usdcToken()`, `punksV2()` and one ecrecover callsite.
- `signer()` reads 0x1468d204…6145, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0xd38e3e00e1c81298fe98213fab11f2b363c4c6e2)).

## Reviewer notes

### Mechanism

The contract wires an NFT collection (punksV2 with a legacy wrapper), a delegate registry, a cigToken and USDC for per-tier claims (claimers(uint8)); the stored `signer` backs the signed claim path the sweep's eq_storage flagged (the recovered-compared-with-stored shape). setSigner is owner-gated (OZ Ownable2Step; both the owner and the signer are plain keys at the block). Under EIP-8151 the signer's account taking real code stops the claims until re-keyed.

### Checks

- eth_getCode at block 26,590,000: 7,363 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- cigToken() reads 0xcb56b523…c629; the EIP-712 domain is configured
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which entry point consumes the signer's signature (a claim voucher or a transfer authorization), and who operates that key.
