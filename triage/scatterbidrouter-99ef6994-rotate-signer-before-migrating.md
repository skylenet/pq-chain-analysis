---
id: scatterbidrouter-99ef6994-rotate-signer-before-migrating
format: 2
title: "Affiliate fee authorizations stop if the fee authorizer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the fee authorizer's account takes real code; the owner can set another authorizer.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x99ef699424e3311bf22fa752dc295d2cfbfe87d8"
  name: "ScatterBidRouter"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x99ef699424e3311bf22fa752dc295d2cfbfe87d8#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x8952caf7e5bf1fe63ebe94148ca802f3ef127c98"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh fee authorizer with setFeeAuthorizer before the current key's account takes real code."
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

This bid router accepts an affiliate's fee only with an authorization signed by its fee authorizer key, recovered with ECDSA. If that key's account takes real code, affiliate fee authorizations fail until the owner sets another; fills without an affiliate still work.

## Evidence

- [the fee check](https://etherscan.io/address/0x99ef699424e3311bf22fa752dc295d2cfbfe87d8#code) recovers the authorizer with ECDSA and requires it to equal the stored feeAuthorizer (line 601).
- [the contract](https://etherscan.io/address/0x99ef699424e3311bf22fa752dc295d2cfbfe87d8#readContract) names its fee authorizer, a plain key, and an owner who alone can replace it.

## Reviewer notes

### Mechanism

_validateFeeAuthorization (src/ScatterBidRouter.sol, line 588) is called from the fill path at line 556; it recovers the signature's signer (line 601) and requires it to equal feeAuthorizer. setFeeAuthorizer (line 604) is onlyOwner and refuses a zero address; owner() is 0x8952...7c98. Under EIP-8151 a signer whose account has real code is not recovered, so a fill that names an affiliate reverts InvalidFeeAuthorization.

### Checks

- Header facts at block 26,590,000; row 622 of the post-snapshot rows (#465, task #1437), family 0xb92fe2ad.
- feeAuthorizer() is 0x1f28...9383, a plain key with nonce 1; the owner is a plain key.
- Not read here: whether a fill with an affiliate ran recently.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

