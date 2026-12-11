---
id: zxoblockrewards-524288c1-rotate-signer-before-migrating
format: 2
title: "Reward claims stop if the reward signer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the signer's account takes real code; the owner can set another signer.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x524288c1c88469f77dfa52fe1370e9a1e5d3b76b"
  name: "ZxoBlockRewards"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x524288c1c88469f77dfa52fe1370e9a1e5d3b76b#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x443e8183c38ac58a27490e8fabe031b0342395e9"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh reward signer with setSigner before the current signer key's account takes real code."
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

This rewards contract pays a cumulative reward only with a claim signed by its signer key, recovered with ECDSA. If that key's account takes real code, claims stop until the owner sets another signer.

## Evidence

- [the claim](https://etherscan.io/address/0x524288c1c88469f77dfa52fe1370e9a1e5d3b76b#code) recovers the claim's signer with ECDSA and requires it to equal the stored signer (line 136).
- [the contract](https://etherscan.io/address/0x524288c1c88469f77dfa52fe1370e9a1e5d3b76b#readContract) names its signer, a plain key, and an owner who alone can replace it.

## Reviewer notes

### Mechanism

claim (src/ZxoBlockRewards.sol, line 118) builds an EIP-712 digest and recovers the signer at line 135; line 136 requires it to equal the state variable signer (line 61). setSigner (line 182, onlyOwner) calls _setSigner (line 232) which writes it; owner() is 0x443e...95e9. Under EIP-8151 a signer whose account has real code is not recovered, so claims revert BadSignature.

### Checks

- Header facts at block 26,590,000; row 626 of the post-snapshot rows (#465, task #1437), family 0xba9c649f.
- signer() is 0x728a...6202, a plain key with nonce 0; the owner is a plain key.
- The claim path has a pause switch and a per-claim cap; not read here whether it is open.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

