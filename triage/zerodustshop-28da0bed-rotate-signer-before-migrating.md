---
id: zerodustshop-28da0bed-rotate-signer-before-migrating
format: 2
title: "Shop orders stop if the order signer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the signer's account takes real code; the owner can set another signer.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x28da0bed6d56571329b4fcf616750d02d15e0c91"
  name: "ZeroDustShop"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x28da0bed6d56571329b4fcf616750d02d15e0c91#code
  proxy_of:
  copies: 2
  family: "0xc4ccff7db2f193de7757b2a5ae2234955c95f011979f43eb6db8d05299630533"
  upgradeable: "no"
  admin: "0xd0cba226e00b85a59073d4525395449c155470f2"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh order signer with setSigner before the current signer key's account takes real code."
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

This shop fills an order only with a signature from its signer key, recovered with ECDSA, and checks it against the stored signer. If that key's account takes real code, orders stop until the owner sets another signer.

## Evidence

- [the buy path](https://etherscan.io/address/0x28da0bed6d56571329b4fcf616750d02d15e0c91#code) recovers the order's signer and requires it to equal the stored signer (line 191).
- [the contract](https://etherscan.io/address/0x28da0bed6d56571329b4fcf616750d02d15e0c91#readContract) names its signer, a plain key, and an owner who alone can replace it.

## Reviewer notes

### Mechanism

_buy (ZeroDustShop.sol, line 182) requires _recover(digest(o), signature) == signer (line 191); _recover ecrecovers at line 222. setSigner (line 152, onlyOwner) writes it; owner() is 0xD0cb...70F2. Under EIP-8151 a signer whose account has real code is not recovered, so buys revert BadSignature.

### Checks

- Header facts at block 26,590,000; rows 642 and 643 of the post-snapshot rows (#465, task #1437), family 0xc4ccff7d; this is the family's card, copies 2.
- signer() is 0xe46E...E015, a plain key with nonce 0; the owner is a plain key.
- Not read here: whether the shop is paused or a token is accepted.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

