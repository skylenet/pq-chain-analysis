---
id: apostleclaim-90ee83d3-rotate-signer-before-migrating
format: 2
title: "Claim batches stop if the claim signer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the claim signer's account takes real code; the NFT's owner or an admin can set another.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x90ee83d314e44ba65932b10cb0a50aaa1ab5706d"
  name: "ApostleClaim"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x90ee83d314e44ba65932b10cb0a50aaa1ab5706d#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh claim signer with setSigner before the current signer key's account takes real code."
evidence_level: source
sources:
- who: "CPerezz:01a257fe (post-snapshot scan, #465)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
  rating: INFORMATIONAL
- who: "skylenet:T-01a261d8-cdfb-7694-8f39-e9ea814d49bd"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This claim contract accepts a batch of claims only with a signature from its claim signer key, recovered with ECDSA. If that key's account takes real code, claim batches stop until the NFT's owner or an admin sets another signer.

## Evidence

- [the claim](https://etherscan.io/address/0x90ee83d314e44ba65932b10cb0a50aaa1ab5706d#code) recovers the batch's signer with ECDSA and requires it to equal the stored signer (line 323).
- [the contract](https://etherscan.io/address/0x90ee83d314e44ba65932b10cb0a50aaa1ab5706d#readContract) names its claim signer, a plain key; setSigner is open to the NFT's owner or an admin.

## Reviewer notes

### Mechanism

submit (src/ApostleClaim.sol, line 162) recovers the batch signer at line 322 and requires recovered == signer (line 323). setSigner (line 117) calls _isApprovedSender, which accepts the apostle NFT's owner() or an ADMIN_ROLE holder (line 271). getSigner() is 0x28F5...1428. Under EIP-8151 a signer whose account has real code is not recovered, so batches revert InvalidSignature.

### Checks

- Header facts at block 26,590,000; row 605 of the post-snapshot rows (#465, task #1437), family 0xb4c7ce6b.
- getSigner() is 0x28F5...1428, a plain key.
- Not read here: whether the claim window is open.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

