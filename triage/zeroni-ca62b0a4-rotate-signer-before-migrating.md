---
id: zeroni-ca62b0a4-rotate-signer-before-migrating
format: 2
title: "Voucher mints stop if the voucher signer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the voucher signer's account takes real code; the owner can set another signer.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xca62b0a45587554f57b70063283c820c02e56e6a"
  name: "Zeroni"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xca62b0a45587554f57b70063283c820c02e56e6a#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xaeacc629afd2f18a83dcb68fa97463e2ffa7839f"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh voucher signer with setVoucherSigner before the current signer key's account takes real code."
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

This NFT sale mints with a voucher only when the voucher's signature recovers to its voucher signer key. If that key's account takes real code, voucher mints stop until the owner sets another signer.

## Evidence

- [the voucher check](https://etherscan.io/address/0xca62b0a45587554f57b70063283c820c02e56e6a#code) recovers the signer with ECDSA and returns whether it equals voucherSigner (line 249).
- [the contract](https://etherscan.io/address/0xca62b0a45587554f57b70063283c820c02e56e6a#readContract) names its voucher signer, a plain key, and an owner who alone can replace it.

## Reviewer notes

### Mechanism

_validVoucher (contracts/Zeroni.sol, line 239) recovers at line 248 and returns signer == voucherSigner (line 249). setVoucherSigner (line 291, onlyOwner) writes it; owner() is 0xaEAc...839f. This address runs a second code hash of the same source, so every check was run here. Under EIP-8151 a signer whose account has real code is not recovered, so every voucher is refused.

### Checks

- Header facts at block 26,590,000; row 685 of the post-snapshot rows (#465, task #1437), family 0xdee3aa06.
- voucherSigner() is 0xe1D0...00de, a plain key with nonce 0; the owner is a plain key.
- Not read here: whether a voucher mint is open at the block.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

