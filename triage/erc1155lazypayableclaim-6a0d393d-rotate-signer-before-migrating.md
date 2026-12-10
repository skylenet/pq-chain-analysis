---
id: erc1155lazypayableclaim-6a0d393d-rotate-signer-before-migrating
format: 2
title: "Lazy claim signature mints stop when the claim's signing address takes code"
status: candidate
severity: "INFORMATIONAL"
justification: "Breaks only if the signing address's account takes real code; updateClaim replaces it."
category: "migration-notice"
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x6a0d393d439fb7c4953cefed400498985f10ce03"
  name: "ERC1155LazyPayableClaim"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x6a0d393d439fb7c4953cefed400498985f10ce03#code
  proxy_of:
  copies: 1
  family: "0x5490a04b1a5fc583807e421ff896e301843490486a9e7f92b3bb8f6f367e015d"
  upgradeable: "no"
  admin: "0x7ef0d682280193fb1fb8dc6174f8a0c5bc4f02b0"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: "liveness"
action: "The claim's admin updates the signing address through updateClaim before its account takes code."
evidence_level: "source"
checks:
- id: mint-recover
  source: "0x6a0d393d439fb7c4953cefed400498985f10ce03"
  file: contracts/lazyclaim/LazyPayableClaimCore.sol
  lines: [269, 270]
  has: "if (message != expectedMessage || signer != signingAddress) revert ILazyPayableClaimCore.InvalidSignature();"
  says: a signature mint must recover to the claim instance's stored signingAddress
  for: [what, evidence-1]
- id: claim-update
  source: "0x6a0d393d439fb7c4953cefed400498985f10ce03"
  file: contracts/lazyclaim/ERC1155LazyPayableClaimCore.sol
  lines: [102, 104]
  has: "function updateClaim(address creatorContractAddress, uint256 instanceId, ClaimParameters memory claimParameters)"
  says: the claim's admin updates the instance, including its signing address
  for: [justification, action]
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for: [what]
sources:
- who: "skylenet:T-01a25f62-47ed-75c4-8250-1a50dd6b1c07"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
- who: "CPerezz:01a257fe (post-snapshot scan, #465)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This lazy-mint claim contract pays and mints a claim instance's tokens only against a signature that recovers to the instance's stored signing address. A signing address whose account takes real code is no longer recovered by ecrecover, so that instance's signature mints stop until its admin updates the claim with another signing address; merkle mints keep working.

## Evidence

- [_checkSignatureAndUpdate](https://etherscan.io/address/0x6a0d393d439fb7c4953cefed400498985f10ce03#code) requires the signature to recover to the instance's signingAddress; [updateClaim](https://etherscan.io/address/0x6a0d393d439fb7c4953cefed400498985f10ce03#code) replaces it.

## Reviewer notes

### Mechanism

mintSignature checks the claim's window, hashes the expected message over (creator contract, instance id, nonce, mintFor, expiration, mintCount), requires the nonce unused, and requires message.recover(signature) to return the instance's stored signingAddress. The signing address is fixed per instance at initializeClaim and changed only by updateClaim (admin of the instance). Under EIP-8151 a signing address whose account has real code is not recovered, and the instance's signature mints revert InvalidSignature until the update; an EIP-7702 delegation still recovers.

### Checks

- Header facts at block 26,590,000; row 397 of the post-snapshot rows (#465 scan, #527 file, task #535), family `0x5490a04b`, 1 address of the sweep runs this code.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the verified source (task #535).
