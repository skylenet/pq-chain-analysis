---
id: hamsterminer-8a14b30d-rotate-signer-before-migrating
format: 2
title: "Telemetry batches stop if the telemetry signer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the telemetry signer's account takes real code; the guardian can rotate it.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x8a14b30d77b7cd290a50f19e03062636016b1a68"
  name: "HamsterMiner"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x8a14b30d77b7cd290a50f19e03062636016b1a68#code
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
action: "Rotate the telemetry signer with rotateTelemetrySigner before the current signer key's account takes real code."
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

This mining contract accepts a batch of rounds only with a signature from its telemetry signer key, recovered with ECDSA. If that key's account takes real code, batch submissions stop until the guardian rotates the signer.

## Evidence

- [the batch](https://etherscan.io/address/0x8a14b30d77b7cd290a50f19e03062636016b1a68#code) recovers the batch's signer with ECDSA and requires it to equal the stored telemetrySigner (line 261).
- [the contract](https://etherscan.io/address/0x8a14b30d77b7cd290a50f19e03062636016b1a68#readContract) names its telemetry signer, a plain key; the guardian rotates it.

## Reviewer notes

### Mechanism

submitBatch (src/HamsterMiner.sol, line 248) recovers at line 259 and requires recovered == telemetrySigner (line 261). rotateTelemetrySigner (line 347) is guarded by _onlyGuardian() and checks the expected current value. telemetrySigner() is 0x3961...583D. Under EIP-8151 a signer whose account has real code is not recovered, so batches revert InvalidSignature.

### Checks

- Header facts at block 26,590,000; row 634 of the post-snapshot rows (#465, task #1437), family 0xbedda549.
- telemetrySigner() is 0x3961...583D, a plain key.
- Not read here: whether the contract is active (rotateTelemetrySigner requires _requireActive).

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

