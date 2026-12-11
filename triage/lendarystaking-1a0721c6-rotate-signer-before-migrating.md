---
id: lendarystaking-1a0721c6-rotate-signer-before-migrating
format: 2
title: Staking's KYC gate has no signer while the deployment is uninitialized
status: candidate
severity: INFORMATIONAL
justification: The KYC signer is unset at the block, so no signature is checked, and the owner re-keys it without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a"
  name: LendaryStaking
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a#code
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
action: Initialize with a kycSigner whose account stays a plain key, or re-key with setKycSigner before migrating.
evidence_level: source
checks:
- id: name
  source: "0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a"
  file: Staking.sol
  line: 37
  has: contract LendaryStaking is
  says: the verified contract names itself LendaryStaking
  for: [name]
- id: recover
  source: "0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a"
  file: KycSignatureGate.sol
  lines: [108, 109]
  has: recovered != signer
  says: a stake's KYC signature must recover to the stored kycSigner, with a per-wallet nonce, a deadline and single-use signatures
  for: [what, evidence-1]
- id: unset-guard
  source: "0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a"
  file: KycSignatureGate.sol
  line: 103
  has: revert SignerUnset
  says: the gate reverts before any recovery while no signer is set
  for: [what, justification]
- id: rekey
  source: "0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a"
  file: Staking.sol
  line: 336
  has: function setKycSigner(address newSigner) external onlyOwner
  says: the owner alone rotates the backend KYC signer
  for: [action, justification]
- id: signer
  call: "0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a"
  fn: kycSigner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the KYC signer is unset at the block, so no signature is checked
  for: [what, evidence-2, justification]
- id: owner
  call: "0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a"
  fn: owner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the owner is unset at the block, so the one-time initialize has not run
  for: [justification, evidence-2]
- id: no-upgrade
  selector: "0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a"
  fn: upgradeToAndCall(address,bytes)
  absent: true
  says: the code has no upgrade selector, so the deployment is not upgradeable
  for: [upgradeable]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L431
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

A verified tiered staking contract gates each stake behind a backend KYC signature that must recover to the stored kycSigner. The signer and the owner are unset at the block, so the gate reverts SignerUnset before checking anything and nothing breaks by migration.

## Evidence

- The [verified code](https://etherscan.io/address/0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a#code) reverts SignerUnset with no signer and otherwise requires `ECDSA.recover` to match it; only the owner's setKycSigner re-keys.
- `kycSigner()` and `owner()` read the zero address at block 26,590,000 ([the account](https://etherscan.io/address/0x1a0721c6c24dee390b2bf76d2529cdc079fd9e7a)).

## Reviewer notes

### Mechanism

LendaryStaking (tiered, lock-up staking) composes KycSignatureGate: `stake` takes a userId, deadline and backend signature over a digest bound to the wallet, its consumed nonce and the deadline; the recovered address must equal `$.kycSigner` (the sweep's eq_storage), the signature is marked used, and the nonce increments. A second ecrecover site serves the MetaTransaction path (meta-stake). initialize (one-time, for proxy deployments) sets tokens, KYC signer, tier defaults and admin; setKycSigner (onlyOwner) rotates later. At the block neither has run, so the signed paths are closed.

### Checks

- Sourcify full match; the deployment is the implementation itself (EIP-1967 slots zero at the block)
- paused() reads false at the block; value 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Whether a proxy points at this implementation later, and who runs the backend KYC key once initialized.
