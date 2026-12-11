---
id: zerodustshop-6bd47b01-rotate-signer-before-migrating
format: 2
title: Shop's signed orders stop verifying if its signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x6bd47b0150d104a902cf285b7d513bbaa17504fb"
  name: ZeroDustShop
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x6bd47b0150d104a902cf285b7d513bbaa17504fb#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xa119f30c8aa80b26bf17c5e553a1f4c18a648333"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new signer with setSigner before replacing the signer account's code; the owner can do it at once.
evidence_level: source
checks:
- id: name
  source: "0x6bd47b0150d104a902cf285b7d513bbaa17504fb"
  file: ZeroDustShop.sol
  line: 16
  has: contract ZeroDustShop
  says: the verified contract names itself ZeroDustShop
  for: [name]
- id: recover
  source: "0x6bd47b0150d104a902cf285b7d513bbaa17504fb"
  file: ZeroDustShop.sol
  line: 234
  has: _recover(digest(o), signature) != signer
  says: buying needs an order signature over the order digest that recovers to the stored signer
  for: [what, evidence-1]
- id: rekey
  source: "0x6bd47b0150d104a902cf285b7d513bbaa17504fb"
  file: ZeroDustShop.sol
  lines: [184, 187]
  has: signer = signer_
  says: the owner alone replaces the signer, refusing the zero address
  for: [action, justification]
- id: signer
  call: "0x6bd47b0150d104a902cf285b7d513bbaa17504fb"
  fn: signer()(address)
  is: "0x91ea55bf9433823452a426243c8c1bde74f7385b"
  says: the stored signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x91ea55bf9433823452a426243c8c1bde74f7385b"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L498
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

A verified shop sells tokens against signed orders whose digest must recover to the stored signer, a plain key at the block. When that account takes real code, orders stop verifying until the owner re-keys with setSigner; the holder should rotate the key first.

## Evidence

- The [verified code](https://etherscan.io/address/0x6bd47b0150d104a902cf285b7d513bbaa17504fb#code) reverts BadSignature unless `_recover(digest(o), signature)` equals `signer`; only the owner's setSigner re-keys it.
- `signer()` reads 0x91ea55bf…385b, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0x6bd47b0150d104a902cf285b7d513bbaa17504fb)).

## Reviewer notes

### Mechanism

ZeroDustShop sells accepted tokens (constructor-set list) for payment to a treasury: each order carries an EIP-712 digest over its terms, recovered with the ecrecover precompile and compared with the stored `signer` (the sweep's eq_storage). The owner pauses, changes the signer, the treasury and the token list; the deployer keeps no rights. Both the owner and the signer are plain keys at the block. Under EIP-8151 the signer's account taking real code stops orders until re-keyed.

### Checks

- Sourcify full match; paused() reads false at the block
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who operates the order-signer key, and whether orders ran after the block.
