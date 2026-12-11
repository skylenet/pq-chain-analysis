---
id: admin-732c8f84-rotate-signer-before-migrating
format: 2
title: Lend token's KYC whitelist has no backend signer while uninitialized
status: candidate
severity: INFORMATIONAL
justification: The backend signer is unset at the block, so no signature is checked, and the owner re-keys it without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x732c8f8406364d93fb76f0e2e2e0fd8fd48a4643"
  name: LendOperation
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x732c8f8406364d93fb76f0e2e2e0fd8fd48a4643#code
  proxy_of:
  copies: 1
  family:
  upgradeable:
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Initialize with a backend signer whose account stays a plain key, or re-key with updateBackendSigner before migrating.
evidence_level: source
checks:
- id: name
  source: "0x732c8f8406364d93fb76f0e2e2e0fd8fd48a4643"
  file: opLend.sol
  line: 12
  has: contract LendOperation is OwnableUpgradeable, ERC20Upgradeable, OFTCoreUpgradeable
  says: the verified facet names itself LendOperation, an omnichain token with a lend-operation facet
  for: [name]
- id: recover
  source: "0x732c8f8406364d93fb76f0e2e2e0fd8fd48a4643"
  file: opLend.sol
  line: 130
  has: recovered == $.backendSigner
  says: a KYC whitelist signature over user and nonce must recover to the stored backendSigner
  for: [what, evidence-1]
- id: rekey
  source: "0x732c8f8406364d93fb76f0e2e2e0fd8fd48a4643"
  file: opLend.sol
  lines: [84, 85]
  has: backendSigner = newSigner
  says: the owner alone replaces the backend signer
  for: [action, justification]
- id: signer-slot
  storage: "0x732c8f8406364d93fb76f0e2e2e0fd8fd48a4643"
  slot: "0x16be9db47268442ccdad77b4ee4cc436c730d655aaf80e0b8fead860d841ed99"
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: the ERC-7201 lend storage's backendSigner word is zero at the block, so initialize has not run
  for: [what, evidence-2, justification]
- id: maxsupply-slot
  storage: "0x732c8f8406364d93fb76f0e2e2e0fd8fd48a4643"
  slot: "0x16be9db47268442ccdad77b4ee4cc436c730d655aaf80e0b8fead860d841ed98"
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: the same storage's maxSupply is zero at the block, confirming the uninitialized state
  for: [justification, evidence-2]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L436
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

A verified omnichain lend token (a diamond running the LendOperation facet) whitelists users through backend signatures that must recover to the stored backendSigner.

## Evidence

- The [verified code](https://etherscan.io/address/0x732c8f8406364d93fb76f0e2e2e0fd8fd48a4643#code) recovers whitelist signatures over (this address, chainid, user, nonce) and requires equality with `$.backendSigner`; only the owner's updateBackendSigner re-keys it.
- The lend storage's backendSigner and maxSupply words read zero at block 26,590,000 ([the account](https://etherscan.io/address/0x732c8f8406364d93fb76f0e2e2e0fd8fd48a4643)).

## Reviewer notes

### Mechanism

A diamond (LibDiamond facets in src/Factory) whose LendOperation facet (ERC-7201 namespace lend.storage.LendOperation at 0xc34f5a01…7a100) holds maxSupply, backendSigner, usedNonces and whitelisted. whitelistUser(user, nonce, signature) verifies a packed personal-message signature and stores the whitelist; voidNonce and whitelistUserAdmin give the owner direct control. initialize sets owner, token metadata, maxSupply and the first signer. The Admin facet has its own backend-signer flow with the same shape. At the block the namespace storage is entirely zero: uninitialized. The source carries LibDiamond's facet administration, so the team can replace the facet behind the same address.

### Checks

- Sourcify full match; the ERC-7201 slot computed from the source constant 0xc34f5a01…7a100 (backendSigner at +1)
- whitelistUser simulated with a dummy signature reverts at the block; owner() has no getter on the facet set
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source and storage reads (task #536, rows 421 to 500).

### Questions

- Who will initialize the diamond and hold its owner key, and whether the Admin facet's signer shares the LendOperation one.
