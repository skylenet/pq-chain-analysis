---
id: floorammgovv2-d6744fe6-rotate-signer-before-migrating
format: 2
title: Uninitialized AMM governance's referral signatures are closed
status: candidate
severity: INFORMATIONAL
justification: Uninitialized at the block, so no signature is checked, and the authority re-keys before any migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xd6744fe6c991fc14fb96a199b3b745816f030c07"
  name: FloorAmmGovV2
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xd6744fe6c991fc14fb96a199b3b745816f030c07#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Initialize with a referralAuthority whose account stays a plain key, or transferAuthority before migrating.
evidence_level: source
checks:
- id: name
  source: "0xd6744fe6c991fc14fb96a199b3b745816f030c07"
  file: FloorAmmGovV2.sol
  line: 22
  has: contract FloorAmmGovV2 is FloorStorage, Initializable
  says: the verified contract names itself FloorAmmGovV2
  for: [name]
- id: recover
  source: "0xd6744fe6c991fc14fb96a199b3b745816f030c07"
  file: FloorAmmGovV2.sol
  line: 236
  has: signer != _s().referralAuthority
  says: a referral authorization must recover to the referral authority stored on chain
  for: [what, evidence-1]
- id: consent
  source: "0xd6744fe6c991fc14fb96a199b3b745816f030c07"
  file: FloorAmmGovV2.sol
  line: 242
  has: isValidSignatureNow(who
  says: a user's consent signature is checked against the user's own address with OZ SignatureChecker
  for: [what]
- id: rekey
  source: "0xd6744fe6c991fc14fb96a199b3b745816f030c07"
  file: FloorAmmGovV2.sol
  lines: [33, 39]
  has: s.authority = authority_
  says: initialize sets the authority and referral authority, and transferAuthority replaces them later
  for: [action, justification]
- id: authority
  call: "0xd6744fe6c991fc14fb96a199b3b745816f030c07"
  fn: authority()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the authority is unset at the block, so initialize has not run
  for: [what, evidence-2, justification]
- id: referral
  call: "0xd6744fe6c991fc14fb96a199b3b745816f030c07"
  fn: referralAuthority()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the referral authority is unset at the block, so the signed path is closed
  for: [what, evidence-2, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L427
  says: the post-snapshot bytecode sweep found this account comparing an ecrecover result with a stored address
  for: [what]
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for: [what]
sources:
- who: "skylenet:T-01a25f62-501b-7426-8751-299c03618695 (Claude)"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

A verified Floor AMM governance contract recovers referral signatures against the referralAuthority it stores, and checks user consents with OZ SignatureChecker.

## Evidence

- The [verified code](https://etherscan.io/address/0xd6744fe6c991fc14fb96a199b3b745816f030c07#code) reverts BadReferralSig unless the recovered signer equals the stored referralAuthority, with a deadline and a used-hash guard.
- `authority()` and `referralAuthority()` read the zero address at block 26,590,000, and no EIP-1967 slot is set ([the account](https://etherscan.io/address/0xd6744fe6c991fc14fb96a199b3b745816f030c07)).

## Reviewer notes

### Mechanism

FloorAmmGovV2 governs Floor's AMM quotes: the authority sets fees, caps, price updaters and metadata; setTraderRef records referral tiers for a trader when two signatures pass. `_authorized` recovers the referral authority's signature over a domain-pinned hash (chainid, this address, trader, tiers, deadline) with a deadline and a used-hash store, and requires the signer to equal the stored `s.referralAuthority` (the sweep's eq_storage). `_consented` verifies the trader's own signature when a caller acts for them. Under EIP-8151 a referral authority whose account takes real code stops verifying; the authority re-keys by initialize or transferAuthority before the migration.

### Checks

- Sourcify full match; EIP-1967 implementation and admin slots read zero at the block, so the deployment is the implementation itself, not behind a proxy
- createPaused() and timelock() read their defaults at the block
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Which deployment initializes this contract (the authority, timelock, referral authority and holder destination), and does any proxy point here later?
