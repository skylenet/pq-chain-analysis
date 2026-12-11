---
id: avoqnumbers-668479e9-rotate-signer-before-migrating
format: 2
title: "Number assignments stop if the allocator key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the allocator's account takes real code; governance can set another allocator.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x668479e9dc67daff404bffeb22368ba45bfc6c98"
  name: "AvoqNumbers"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x668479e9dc67daff404bffeb22368ba45bfc6c98#code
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
action: "Have the governor propose a fresh allocator before the current allocator key's account takes real code."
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

This NFT number contract assigns numbers only with a signature from its allocator key, recovered with ECDSA. If that key's account takes real code, assignments stop until governance proposes another allocator and its timelock elapses.

## Evidence

- [the assignment](https://etherscan.io/address/0x668479e9dc67daff404bffeb22368ba45bfc6c98#code) recovers the allocator with ECDSA and requires it to equal the stored allocator (line 625).
- [the contract](https://etherscan.io/address/0x668479e9dc67daff404bffeb22368ba45bfc6c98#readContract) names its allocator, a plain key; a governor proposes another and a timelock applies it.

## Reviewer notes

### Mechanism

_checkAllocatorSignature (src/AvoqNumbers.sol, line 612) recovers at line 624 and requires signer == allocator (line 625). proposeAllocator (line 421, onlyGovernor) queues a change, applyAllocator (line 428) applies it after TIMELOCK, and revokeAllocator (line 446, onlyGovernor) clears it. allocator() is 0x34dA...5461. Under EIP-8151 a signer whose account has real code is not recovered, so assignments revert BadAllocatorSignature.

### Checks

- Header facts at block 26,590,000; row 631 of the post-snapshot rows (#465, task #1437), family 0xbcd768cb.
- allocator() is 0x34dA...5461, a plain key with nonce 0.
- Not read here: who holds the governor role.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

