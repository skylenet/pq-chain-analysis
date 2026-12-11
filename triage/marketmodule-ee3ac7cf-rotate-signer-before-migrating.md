---
id: marketmodule-ee3ac7cf-rotate-signer-before-migrating
format: 2
title: "Verifier signatures stop if the verifier key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the verifier's account takes real code; the governor's owner can set another.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xee3ac7cf865a3d917132d9f09653b45950764ff8"
  name: "MarketModule"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xee3ac7cf865a3d917132d9f09653b45950764ff8#code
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
action: "Set a fresh verifier with setVerifier before the current verifier key's account takes real code."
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

This market module accepts a user's verification only with a signature from its verifier key, recovered with ECDSA. If that key's account takes real code, verifications stop until the governor's owner sets another verifier.

## Evidence

- [the verification](https://etherscan.io/address/0xee3ac7cf865a3d917132d9f09653b45950764ff8#code) recovers the signer with ECDSA and requires it to equal verifier() (line 574).
- [the contract](https://etherscan.io/address/0xee3ac7cf865a3d917132d9f09653b45950764ff8#readContract) names its verifier, a plain key; setVerifier is the governor owner's while no market is set.

## Reviewer notes

### Mechanism

The verification path (src/modules/MarketModule.sol, line 574) requires _recover(...) == verifier(); _recover ecrecovers at line 1175. setVerifier (line 438) accepts only governor.owner() and only while market() is zero; market() is zero at the block. verifier() is 0xf20C...371f. Under EIP-8151 a signer whose account has real code is not recovered, so verifications revert InvalidSignature.

### Checks

- Header facts at block 26,590,000; row 682 of the post-snapshot rows (#465, task #1437), family 0xddb804e0.
- verifier() is 0xf20C...371f, a plain key; market() is zero.
- Not read here: whether a verification is expected.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

