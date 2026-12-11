---
id: collectorcryptoperator-5ebca959-rotate-signer-before-migrating
format: 2
title: Mint operator's Safe-owner approvals are closed while uninitialized
status: candidate
severity: INFORMATIONAL
justification: The approver Safe and relayer are unset at the block, so no signature is checked, and the Safe re-keys its owners.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x5ebca959a8869986603219899240dde537cc5f28"
  name: CollectorCryptOperator
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x5ebca959a8869986603219899240dde537cc5f28#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action:
evidence_level: source
checks:
- id: name
  source: "0x5ebca959a8869986603219899240dde537cc5f28"
  file: CollectorCryptOperator.sol
  line: 31
  has: contract CollectorCryptOperator is Initializable, EIP712Upgradeable, UUPSUpgradeable
  says: the verified contract names itself CollectorCryptOperator
  for: [name]
- id: recover
  source: "0x5ebca959a8869986603219899240dde537cc5f28"
  file: CollectorCryptOperator.sol
  lines: [360, 370]
  has: $.approver.isOwner(signer)
  says: batch approvals recover ascending 65-byte signatures and require each signer to be the approver Safe's owner or a listed manager
  for: [what, evidence-1]
- id: init
  source: "0x5ebca959a8869986603219899240dde537cc5f28"
  file: CollectorCryptOperator.sol
  lines: [140, 150]
  has: $.approver = ISafeApprover(approver_)
  says: initialize fixes the approver Safe (checked to be a real Safe) and the relayer once
  for: [justification]
- id: roles
  call: "0x5ebca959a8869986603219899240dde537cc5f28"
  fn: approver()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the approver Safe is unset at the block, as is the relayer, so initialize has not run
  for: [what, evidence-2, justification]
- id: upgrade
  source: "0x5ebca959a8869986603219899240dde537cc5f28"
  file: CollectorCryptOperator.sol
  line: 31
  has: UUPSUpgradeable
  says: the contract is UUPS-upgradeable by its admin
  for: [upgradeable]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L467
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

A verified NFT-mint operator for a collector project takes batch orders approved by ascending signatures from the approver Safe's owners and listed managers, recovered with the ecrecover precompile.

## Evidence

- The [verified code](https://etherscan.io/address/0x5ebca959a8869986603219899240dde537cc5f28#code) recovers each signature and requires the signer to be the stored approver Safe's owner or a manager, with thresholds and an expiry guard.
- `approver()` and `relayer()` read the zero address at block 26,590,000 ([the account](https://etherscan.io/address/0x5ebca959a8869986603219899240dde537cc5f28)).

## Reviewer notes

### Mechanism

CollectorCryptOperator (OZ Initializable + UUPS) mints NFTs in batches: a relayer or the Safe submits the batch, edits and expiry are checked, and _checkApprovals recovers each 65-byte signature (ascending order, the relayer excluded) and requires the signer to be the stored approver Safe's owner (adminsRequired of them) or a listed manager up to approvalsNeeded (the sweep's eq_storage). initialize fixes the Safe (checked for code and a non-zero threshold) and the relayer; setRelayer can move the relayer later. At the block the storage is fresh: uninitialized. Under EIP-8151 a Safe owner's account with real code fails the recover; the Safe's own owner rotation replaces the key, and the contract itself is UUPS-upgradeable.

### Checks

- Verified on Blockscout (src/CollectorCryptOperator.sol, 472 lines); Sourcify holds none
- relayer() reads zero; paused-style guards read their defaults
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who will initialize the operator (which Safe and relayer), and what the mint batches will gate.
