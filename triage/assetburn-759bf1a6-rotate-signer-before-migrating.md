---
id: assetburn-759bf1a6-rotate-signer-before-migrating
format: 2
title: Token migration's access signature stops verifying if its signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner can rotate the signer or turn the check off.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x759bf1a61a6f8549499433a557c75e39feb71127"
  name: AssetBurn
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x759bf1a61a6f8549499433a557c75e39feb71127#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x66a0b1cebcf96bbc085f540adafc82a684dcc73a"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new signer with setSigner, or turn the requirement off, before the signer's account moves to code.
evidence_level: source
checks:
- id: name
  source: "0x759bf1a61a6f8549499433a557c75e39feb71127"
  file: AssetBurn.sol
  line: 17
  has: contract AssetBurn is IAssetBurn, Pausable, EIP712
  says: the verified contract names itself AssetBurn
  for: [name]
- id: recover
  source: "0x759bf1a61a6f8549499433a557c75e39feb71127"
  file: AssetBurn.sol
  lines: [346, 347]
  has: recovered != signer
  says: while the access requirement is on, a migration needs a signature over the caller and deadline recovering to the stored signer
  for: [what, evidence-1]
- id: rekey
  source: "0x759bf1a61a6f8549499433a557c75e39feb71127"
  file: AssetBurn.sol
  lines: [288, 292]
  has: signer = newSigner
  says: the owner replaces the signer, voiding every signature of the old one, and can also turn the requirement off
  for: [action, justification]
- id: required
  call: "0x759bf1a61a6f8549499433a557c75e39feb71127"
  fn: requireSignature()(bool)
  is: true
  says: the access-signature requirement is on at the block
  for: [what, evidence-2, justification]
- id: signer
  call: "0x759bf1a61a6f8549499433a557c75e39feb71127"
  fn: signer()(address)
  is: "0xd53da90b0feea796a1bbc079fb41bd29c3ae6976"
  says: the stored access signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0xd53da90b0feea796a1bbc079fb41bd29c3ae6976"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L433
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

A verified token-migration contract burns old tokens for a new one and requires, at the block, an access signature over the caller and deadline that must recover to the stored signer, a plain key.

## Evidence

- The [verified code](https://etherscan.io/address/0x759bf1a61a6f8549499433a557c75e39feb71127#code) reverts InvalidAccessSignature unless the recovered signer equals `signer`; only the owner's setSigner re-keys it.
- `requireSignature()` reads true and `signer()` reads 0xd53da90b…6976, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0x759bf1a61a6f8549499433a557c75e39feb71127)).

## Reviewer notes

### Mechanism

AssetBurn migrates an old token into a new one by burning: the four migrate functions call _checkAccess, which returns at once while `requireSignature` is false and otherwise recovers an EIP-712 signature over (caller, deadline) with OZ ECDSA.tryRecoverCalldata and requires it to equal the stored `signer` (the sweep's eq_storage; low-s and 65-byte rules). The owner (a plain key at the block) re-keys with setSigner — every signature of the old signer stops — or lifts the requirement. Under EIP-8151 the signer's account taking real code blocks migrations until one of those runs.

### Checks

- Sourcify full match; the constructor set the first signer and emitted SignerSet once
- paused() reads false at the block; value 0.00 ETH + 0 priced tokens = $0
- owner() reads 0x66a0b1ce…c73a, also a plain key

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who operates the access-signer key, and how much of the old supply still awaits migration.
