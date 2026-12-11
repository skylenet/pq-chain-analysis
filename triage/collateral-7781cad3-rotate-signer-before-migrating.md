---
id: collateral-7781cad3-rotate-signer-before-migrating
format: 2
title: Collateral's admin signatures stop verifying if an admin's account takes code
status: candidate
severity: INFORMATIONAL
justification: The path is closed at the block, admins are unset, and a signed transferTeam can replace the set before any migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x7781cad37bd00c3004cc44ae709229662723b467"
  name: Collateral
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x7781cad37bd00c3004cc44ae709229662723b467#code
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
action: Re-key via transferTeam, or initialize with admins that keep plain-key accounts, before any admin migrates.
evidence_level: source
checks:
- id: name
  source: "0x7781cad37bd00c3004cc44ae709229662723b467"
  file: Collateral.sol
  line: 92
  has: contract Collateral is Initializable
  says: the verified contract names itself Collateral
  for: [name]
- id: recover
  source: "0x7781cad37bd00c3004cc44ae709229662723b467"
  file: Collateral.sol
  lines: [597, 600]
  has: isValidSignatureNow(
  says: each signature is checked against every stored admin with OZ SignatureChecker, so the recovered signer must be one of them
  for: [what, evidence-1]
- id: init
  source: "0x7781cad37bd00c3004cc44ae709229662723b467"
  file: Collateral.sol
  lines: [216, 222]
  has: admins.push(_admin)
  says: the first admin is stored at initialization, by whoever calls the public initializer
  for: [notes]
- id: rekey
  source: "0x7781cad37bd00c3004cc44ae709229662723b467"
  file: Collateral.sol
  line: 477
  has: admins = new address[](0)
  says: a signed transferTeam empties the admin set and re-keys it, so the set is replaceable without a migration
  for: [action, justification]
- id: admins
  call: "0x7781cad37bd00c3004cc44ae709229662723b467"
  fn: admins(uint256)(address)
  args: ["0"]
  reverts: true
  says: the admins array is empty at the block, so no signature path has a signer to match
  for: [what, evidence-2, justification]
- id: factory
  call: "0x7781cad37bd00c3004cc44ae709229662723b467"
  fn: factory()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the factory is unset at the block, so the collateral is not initialized
  for: [justification, evidence-2]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L423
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

A collateral contract verifies admin signatures against its stored admins and can re-key the whole set by a signed transfer. At the block it is uninitialized: the admins array is empty and the factory unset, so no signature is checked and nothing breaks by migration.

## Evidence

- The [verified code](https://etherscan.io/address/0x7781cad37bd00c3004cc44ae709229662723b467#code) checks every signature against the stored admins with OZ SignatureChecker and re-keys them by a signed transferTeam.
- `admins(0)` reverts and `factory()` reads the zero address at block 26,590,000: not initialized ([the account](https://etherscan.io/address/0x7781cad37bd00c3004cc44ae709229662723b467)).

## Reviewer notes

### Mechanism

DebtDAO-style Collateral v2 (lib/blockchainManager/evm/v1). Admin signatures gate transferTeam, updateAdminThreshold and verifyWithdrawAdminSignatures; the recovered signer must equal a stored `admins[j]` (the sweep's eq_storage) and duplicates revert. withdrawERC20Asset and withdrawNativeAsset are gated only by the coordinator read from the factory, not by a signature. At the block the contract is uninitialized: `admins` empty, `factory()` zero, `adminThreshold()` reading the default 1. `initialize(name, admin)` is a public Initializable initializer, so until initialization anyone can claim it and set the first admin.

### Checks

- Sourcify full match; OZ SignatureChecker (the bundled lib's version) tries ECDSA for EOAs first and ERC-1271 for contract wallets
- adminThreshold() at the block: 1 (the unset default, capped at admins.length)
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Which factory deploys these collaterals and who runs its coordinator, since the coordinator moves assets without a signature?
