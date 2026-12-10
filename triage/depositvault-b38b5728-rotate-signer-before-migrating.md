---
id: depositvault-b38b5728-rotate-signer-before-migrating
format: 2
title: "The deposit vault's withdrawals wait on its committee's signatures"
status: candidate
severity: "INFORMATIONAL"
justification: "Breaks only if administrators' accounts take real code; the committee replaces itself by quorum."
category: "migration-notice"
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xb38b57285a31c92189fa49b714ed8f20e477836d"
  name: "DepositVault"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xb38b57285a31c92189fa49b714ed8f20e477836d#code
  proxy_of:
  copies: 1
  family: "0x4f2f05683b0cbe7d1f42cb2e098a2ae01025f255162ad882c97d5128c50127e9"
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
action: "The committee schedules and executes a settlement admin change before any member's account takes code."
evidence_level: "source"
checks:
- id: withdraw-quorum
  source: "0xb38b57285a31c92189fa49b714ed8f20e477836d"
  file: src/DepositVault.sol
  lines: [1090, 1096]
  has: "if (signatures.length < quorum) {"
  says: a withdrawal needs the governance snapshot's withdrawalQuorum of administrator signatures
  for: [what, evidence-1]
- id: admin-check
  source: "0xb38b57285a31c92189fa49b714ed8f20e477836d"
  file: src/DepositVault.sol
  lines: [1129, 1133]
  has: "if (!isAdministrator(signer)) revert InvalidSignature();"
  says: each signature must recover to an administrator of the governance snapshot
  for: [what, evidence-1]
- id: committee-change
  source: "0xb38b57285a31c92189fa49b714ed8f20e477836d"
  file: src/DepositVault.sol
  lines: [407, 412]
  has: "function scheduleSettlementAdminChange("
  says: the committee schedules and executes its own membership change by quorum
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

This deposit vault pays a user's withdrawal only against a quorum of signatures from its governance snapshot's administrators, each recovered with ecrecover and checked against the member keys. An administrator whose account takes real code is no longer recovered, so their approvals stop; below the quorum, withdrawals and settlements wait until the committee changes its membership through its own quorum-signed schedule-and-execute.

## Evidence

- [withdraw](https://etherscan.io/address/0xb38b57285a31c92189fa49b714ed8f20e477836d#code) requires withdrawalQuorum signatures and checks each against isAdministrator; [scheduleSettlementAdminChange](https://etherscan.io/address/0xb38b57285a31c92189fa49b714ed8f20e477836d#code) is the committee's own rotation.

## Reviewer notes

### Mechanism

withdraw() requires at least withdrawalQuorum() signatures over the WITHDRAWAL_TYPEHASH digest (token, amount, user, nonce, validUntil, epoch hash, target), each recovering through ECDSA.tryRecoverCalldata to an administrator (isAdministrator checks the governance snapshot's member keys), deduplicated; settlements check one settler signature the same way. The committee membership changes through scheduleSettlementAdminChange and executeSettlementAdminChange, themselves quorum-gated. Under EIP-8151 an administrator whose account has real code is not recovered, so their signatures fail; if the live members fall below the quorum, user withdrawals stay in the vault until the committee rotates. An EIP-7702 delegation still recovers.

### Checks

- Header facts at block 26,590,000; row 392 of the post-snapshot rows (#465 scan, #527 file, task #535), family `0x4f2f0568`, 1 address of the sweep runs this code.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the verified source (task #535).
