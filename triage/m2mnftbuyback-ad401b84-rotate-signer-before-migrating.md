---
id: m2mnftbuyback-ad401b84-rotate-signer-before-migrating
format: 2
title: "Buyback price updates stop if the price signer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the price signer's account takes real code; the owner can set another signer.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xad401b844706ae3542e2e99d98038b8ac3e6355d"
  name: "M2MNFTBuyback"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xad401b844706ae3542e2e99d98038b8ac3e6355d#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x98bb7e50ccde5b1812c88be024be3b01b3894d1f"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh price signer with setPriceSigner before the current signer key's account takes real code."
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

This buyback contract accepts a price snapshot only with a signature from its price signer key, recovered with ECDSA. If that key's account takes real code, price updates stop until the owner sets another signer.

## Evidence

- [the snapshot](https://etherscan.io/address/0xad401b844706ae3542e2e99d98038b8ac3e6355d#code) recovers the price signer with ECDSA and requires it to equal the stored priceSigner (line 658).
- [the contract](https://etherscan.io/address/0xad401b844706ae3542e2e99d98038b8ac3e6355d#readContract) names its price signer, a plain key, and an owner who alone can replace it.

## Reviewer notes

### Mechanism

_verifySnapshot (contracts/M2MNFTBuybackV9.sol, line 638) recovers at line 657 and requires rec == priceSigner (line 658). setPriceSigner (line 963) is onlyOwner. priceSigner() is 0x8EC6...7eD4. Under EIP-8151 a signer whose account has real code is not recovered, so snapshots revert InvalidSignature.

### Checks

- Header facts at block 26,590,000; row 671 of the post-snapshot rows (#465, task #1437), family 0xd755ad15.
- priceSigner() is 0x8EC6...7eD4, a plain key.
- Not read here: whether a price update is expected.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

