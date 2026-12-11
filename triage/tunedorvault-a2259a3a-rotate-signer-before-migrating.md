---
id: tunedorvault-a2259a3a-rotate-signer-before-migrating
format: 2
title: Deposit vault's voucher credits stop verifying if its signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xa2259a3aa7e2da3ccf67234b76fd12963d47524d"
  name: TunedorVault
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xa2259a3aa7e2da3ccf67234b76fd12963d47524d#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xb44c90db167a36df09892b53f144262010c3810c"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new signer with setSigner before the backend key's account moves to code.
evidence_level: source
checks:
- id: name
  source: "0xa2259a3aa7e2da3ccf67234b76fd12963d47524d"
  file: TunedorVault.sol
  line: 38
  has: contract TunedorVault
  says: the verified contract names itself TunedorVault
  for: [name]
- id: recover
  source: "0xa2259a3aa7e2da3ccf67234b76fd12963d47524d"
  file: TunedorVault.sol
  line: 236
  has: _recover(hashVoucher(msg.sender, deadline, entries), sig) == signer
  says: crediting pots needs a voucher over the caller, deadline and entries recovering to the stored signer, which can never withdraw
  for: [what, evidence-1]
- id: rekey
  source: "0xa2259a3aa7e2da3ccf67234b76fd12963d47524d"
  file: TunedorVault.sol
  lines: [89, 93]
  has: signer = newSigner
  says: the owner alone replaces the signer
  for: [action, justification]
- id: signer
  call: "0xa2259a3aa7e2da3ccf67234b76fd12963d47524d"
  fn: signer()(address)
  is: "0x9f341197d5abb17100417706e47deb7ee2e6165f"
  says: the stored signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x9f341197d5abb17100417706e47deb7ee2e6165f"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L452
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

A verified deposit-pot vault credits owed balances only against vouchers signed by the stored signer, a plain key at the block, and the signer can never withdraw. When that account takes real code, credits stop until the owner re-keys with setSigner; the holder should rotate the key first.

## Evidence

- The [verified code](https://etherscan.io/address/0xa2259a3aa7e2da3ccf67234b76fd12963d47524d#code) reverts "bad voucher" unless the recovered signer equals the stored `signer`; only the owner's setSigner re-keys it.
- `signer()` reads 0x9f341197…165f, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0xa2259a3aa7e2da3ccf67234b76fd12963d47524d)).

## Reviewer notes

### Mechanism

TunedorVault holds per-pot deposits from funders; the backend signer may move value from a pot to an owed balance through vouchers (per-caller digest with deadline and entries), credit and creditMany paths, bounded by dailyRewardCap for non-funders, and refunds go to the pot's funder. The owner (a plain key) pauses, caps and rotates the signer; renouncing ownership ends rotation and caps forever. Under EIP-8151 the signer's account taking real code stops credits until re-keyed; withdrawals out are never in the signer's power.

### Checks

- Sourcify full match; the owner reads a plain-key account (0 code) at the block
- paused() reads false; value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who operates the backend key, and whether pots hold value after the block.
