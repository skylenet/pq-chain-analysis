---
id: signedonchaingenartrenderingcontract-89c83ce9-rotate-signer-before-migrating
format: 2
title: "Signed token URIs stop if the URI signer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the URI signer's account takes real code; the NFT's owner or an admin can set another.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x89c83ce99cc522a2ef8f8b2c03f37b7ed08edcae"
  name: "SignedOnchainGenArtRenderingContract"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x89c83ce99cc522a2ef8f8b2c03f37b7ed08edcae#code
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
action: "Set a fresh URI signer with setOnchainTokenUriSigner before the current signer key's account takes real code."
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

This renderer accepts a token URI only with a signature from its URI signer key, recovered with ECDSA. If that key's account takes real code, signed URI submissions stop until the NFT's owner or an admin sets another signer.

## Evidence

- [the submission](https://etherscan.io/address/0x89c83ce99cc522a2ef8f8b2c03f37b7ed08edcae#code) recovers the URI signer with ECDSA and requires it to equal the stored signer (line 231).
- [the contract](https://etherscan.io/address/0x89c83ce99cc522a2ef8f8b2c03f37b7ed08edcae#readContract) names its URI signer, a plain key; setOnchainTokenUriSigner is open to the NFT's owner or an admin.

## Reviewer notes

### Mechanism

The submission path (src/SignedOnchainGenArtRenderingContract.sol, around line 220) recovers at line 231 and requires recovered == signer. setOnchainTokenUriSigner (line 197) calls _isApprovedSender, which accepts the NFT's owner() or an ADMIN_ROLE holder (line 341). getOnchainTokenUriSigner() is 0x7275...1453. Under EIP-8151 a signer whose account has real code is not recovered, so submissions revert InvalidSignature.

### Checks

- Header facts at block 26,590,000; row 630 of the post-snapshot rows (#465, task #1437), family 0xbcae915e.
- getOnchainTokenUriSigner() is 0x7275...1453, a plain key.
- Not read here: whether a URI submission window is open.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

