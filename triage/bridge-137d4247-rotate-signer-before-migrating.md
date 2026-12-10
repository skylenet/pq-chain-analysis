---
id: bridge-137d4247-rotate-signer-before-migrating
format: 2
title: "The bridge's authority quorum tolerates one migrated signer, not enough"
status: candidate
severity: "INFORMATIONAL"
justification: "Breaks only if authorities' accounts take real code; two thirds must sign, and the set is replaceable."
category: "migration-notice"
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x137d4247fe6dda542ded9e1eb617726a90f2d975"
  name: "Bridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x137d4247fe6dda542ded9e1eb617726a90f2d975#code
  proxy_of:
  copies: 1
  family: "0x4dd79a099cbd200155269ea446209aeaa8d6a78d4b39f59504c470052006fc82"
  upgradeable:
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: "funds-locked"
action: "The authorities change the set through a quorum-signed changeAuthorities before any account takes code."
evidence_level: "source"
checks:
- id: verify-quorum
  source: "0x137d4247fe6dda542ded9e1eb617726a90f2d975"
  file: contracts/Authority.sol
  lines: [20, 27]
  has: "if (!quorum(message.signatures.length, authorityLength)) {"
  says: a bridge or governance message needs two thirds of the authorities' signatures
  for: [what, evidence-1]
- id: recover
  source: "0x137d4247fe6dda542ded9e1eb617726a90f2d975"
  file: contracts/Authority.sol
  lines: [35, 36]
  has: "authority != getAuthority(signature.index)"
  says: each signature must recover to the stored authority at its index
  for: [what, evidence-1]
- id: quorum-rule
  source: "0x137d4247fe6dda542ded9e1eb617726a90f2d975"
  file: contracts/Authority.sol
  lines: [47, 49]
  has: "return 3 * sigLength >= 2 * allKeys;"
  says: the quorum is two thirds of the stored authority set
  for: [what]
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

This cross-chain bridge verifies every bridge-in and governance message against a quorum of its stored authorities: two thirds must sign, each signature recovering to the authority at its index. An authority whose account takes real code is no longer recovered, so their slot stops counting; with few enough live authorities left, messages stop verifying and bridged funds wait until the set is changed through a quorum-signed changeAuthorities.

## Evidence

- [verifyMessage](https://etherscan.io/address/0x137d4247fe6dda542ded9e1eb617726a90f2d975#code) requires the quorum and recovers each signature against the stored authority at its index; [quorum](https://etherscan.io/address/0x137d4247fe6dda542ded9e1eb617726a90f2d975#code) is two thirds of the set.

## Reviewer notes

### Mechanism

The bridge's bridge-in, batch bridge-out and governance paths verify a Structs.VSM message through Authority.verifyMessage: it requires quorum(signatures, authoritiesLength) — 3 × sigLength ≥ 2 × allKeys — then each signature, in ascending index order, must recover with ECDSA.tryRecover to getAuthority(index). The set changes only through a changeAuthorities message, itself verified by the same quorum. Under EIP-8151 an authority whose account has real code fails its slot; the bridge tolerates losing signatures down to the quorum, and below it, incoming funds wait until the remaining authorities change the set. An EIP-7702 delegation still recovers.

### Checks

- Header facts at block 26,590,000; row 389 of the post-snapshot rows (#465 scan, #527 file, task #535), family `0x4dd79a09`, 1 address of the sweep runs this code.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the verified source (task #535).
