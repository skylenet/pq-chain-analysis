---
id: czrtraderouter-fa06a830-rotate-signer-before-migrating
format: 2
title: "Quoted trades stop if the quote signer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the quote signer's account takes real code; the owner can set another signer.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xfa06a830d7d6009338532927efe0217aea878146"
  name: "CZRTradeRouter"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xfa06a830d7d6009338532927efe0217aea878146#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x1530db949aa228e5641633026e63ca3dea0544d5"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh quote signer with setQuoteSigner before the current signer key's account takes real code."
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

This trade router fills a quote only with a signature from its quote signer key, recovered with ECDSA. If that key's account takes real code, quoted trades stop until the owner sets another signer.

## Evidence

- [the quote](https://etherscan.io/address/0xfa06a830d7d6009338532927efe0217aea878146#code) recovers the quote signer with ECDSA and requires it to equal quoteSigner (line 93).
- [the contract](https://etherscan.io/address/0xfa06a830d7d6009338532927efe0217aea878146#readContract) names its quote signer, a plain key, and an owner who alone can replace it.

## Reviewer notes

### Mechanism

The fill path (CZRTradeRouter.sol, line 93) recovers the quote's signer and requires it to equal quoteSigner. setQuoteSigner (line 74) is onlyOwner. quoteSigner() is 0xA2e8...9E05. Under EIP-8151 a signer whose account has real code is not recovered, so quotes revert InvalidQuote.

### Checks

- Header facts at block 26,590,000; row 687 of the post-snapshot rows (#465, task #1437), family 0xe00a5b8f.
- quoteSigner() is 0xA2e8...9E05, a plain key.
- Not read here: whether the router is paused.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

