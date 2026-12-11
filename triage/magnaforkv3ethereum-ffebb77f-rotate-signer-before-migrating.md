---
id: magnaforkv3ethereum-ffebb77f-rotate-signer-before-migrating
format: 2
title: "Root fork links stop if the root authorizer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the root authorizer's account takes real code; the owner can set another authorizer.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xffebb77fd84af0fcdfa25b390b326b3bd9564e63"
  name: "MagnaForkV3Ethereum"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xffebb77fd84af0fcdfa25b390b326b3bd9564e63#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xe25d7fefa329f4c36d874fca45be696dad99d43f"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh root fork authorizer with updateRootForkAuthorizer before the current key takes real code."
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

This fork contract accepts a root fork link only when its signature recovers to the root fork authorizer key. If that key's account takes real code, root fork links stop until the owner sets another authorizer.

## Evidence

- [the link](https://etherscan.io/address/0xffebb77fd84af0fcdfa25b390b326b3bd9564e63#code) builds an EIP-712 digest and requires the recovered signer to equal rootForkAuthorizer (line 1694).
- [the contract](https://etherscan.io/address/0xffebb77fd84af0fcdfa25b390b326b3bd9564e63#readContract) names its root fork authorizer, a plain key, and an owner who alone can replace it.

## Reviewer notes

### Mechanism

The root fork link path (contracts/MagnaForkV3Ethereum.sol, lines 1680-1694) hashes tierId, linkId, deadline, chainid, this address and the creator, recovers at line 1693, and requires signer == rootForkAuthorizer (line 1694). updateRootForkAuthorizer (line 257, onlyOwner) writes it; owner() is 0xe25D...d43f. Under EIP-8151 a signer whose account has real code is not recovered, so links revert UnauthorizedRootForkLink.

### Checks

- Header facts at block 26,590,000; row 690 of the post-snapshot rows (#465, task #1437), family 0xe2db8780.
- rootForkAuthorizer() is 0x8133...B0C7, a plain key with nonce 0; the owner is a plain key.
- Not read here: whether a root fork link is expected.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

