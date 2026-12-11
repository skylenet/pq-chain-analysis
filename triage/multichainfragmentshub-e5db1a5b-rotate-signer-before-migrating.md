---
id: multichainfragmentshub-e5db1a5b-rotate-signer-before-migrating
format: 2
title: Passkey hub's owner-signature path has no owner while uninitialized
status: candidate
severity: INFORMATIONAL
justification: The owner is unset at the block, so no signature is checked, and the passkey path never depends on the owner account.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xe5db1a5b74222631892fbde85f185c01f199d058"
  name: MultiChainFragmentsHub
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe5db1a5b74222631892fbde85f185c01f199d058#code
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
action: Initialize with an owner whose account stays a plain key, or rely on the registered passkey after setup.
evidence_level: source
checks:
- id: name
  source: "0xe5db1a5b74222631892fbde85f185c01f199d058"
  file: MultiChainFragmentsHub_flat.sol
  line: 348
  has: contract MultiChainFragmentsHub
  says: the verified contract names itself MultiChainFragmentsHub
  for: [name]
- id: recover
  source: "0xe5db1a5b74222631892fbde85f185c01f199d058"
  file: MultiChainFragmentsHub_flat.sol
  lines: [790, 799]
  has: _recover(hash, signature) == _s().owner
  says: a 65-byte ERC-1271 signature must recover to the stored owner, while a WebAuthn assertion is checked against the registered passkey
  for: [what, evidence-1]
- id: passkey
  source: "0xe5db1a5b74222631892fbde85f185c01f199d058"
  file: MultiChainFragmentsHub_flat.sol
  lines: [776, 787]
  has: WebAuthnVerifier.verify
  says: passkey assertions verify with the P-256 precompile or the configured fallback, never with the owner's account
  for: [what, justification]
- id: init
  source: "0xe5db1a5b74222631892fbde85f185c01f199d058"
  file: MultiChainFragmentsHub_flat.sol
  lines: [467, 474]
  has: $.owner = owner_
  says: initialize sets the owner once, by the proxy factory
  for: [action, justification]
- id: owner
  call: "0xe5db1a5b74222631892fbde85f185c01f199d058"
  fn: owner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the owner is unset at the block, so initialize has not run
  for: [what, evidence-2, justification]
- id: passkey-count
  call: "0xe5db1a5b74222631892fbde85f185c01f199d058"
  fn: passkeySignCount()(uint256)
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: no passkey has signed at the block, so the passkey path is unused too
  for: [what, evidence-2, justification]
- id: upgrade
  selector: "0xe5db1a5b74222631892fbde85f185c01f199d058"
  fn: proxiableUUID()
  says: the hub is a UUPS proxy implementation, so it is upgradeable
  for: [upgradeable]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L438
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

A verified multichain fragment vault (a UUPS account) answers ERC-1271 checks two ways: a 65-byte secp256k1 signature must recover to the stored owner, or a WebAuthn assertion must verify against the registered passkey through the P-256 precompile.

## Evidence

- The [verified code](https://etherscan.io/address/0xe5db1a5b74222631892fbde85f185c01f199d058#code) recovers 65-byte signatures against `_s().owner` and verifies passkey assertions with the P-256 precompile or a fallback contract.
- `owner()` reads the zero address and `passkeySignCount()` reads 0 at block 26,590,000 ([the account](https://etherscan.io/address/0xe5db1a5b74222631892fbde85f185c01f199d058)).

## Reviewer notes

### Mechanism

MultiChainFragmentsHub shards encrypted fragments across chains: passkeys authorize mirror unlocks (mirrorUnlockChallenge, authorizeMirrorUnlock), ERC-1180 swaps and ERC-1155 approvals are coordinated, and upgrades run through a scheduled UUPS delay. HubStorage is a fixed namespaced slot; initialize (called by the proxy's constructor) sets owner, modules and the p256Fallback verifier. The owner-signature path of isValidSignature compares the recovered address with the stored owner (the sweep's eq_storage; the compiled ecrecover call at code offset 0x3b6b evades the fixed-gas scan). Under EIP-8151 an owner whose account takes real code stops that path, but the passkey path keeps working, so the account keeps its key material; re-keying runs through the owner or passkey flow.

### Checks

- Sourcify full match (a flattened build: contracts/src/p256/P256.sol, WebAuthn.sol, WebAuthnVerifier.sol, the hub)
- implementation() reads the zero address and the EIP-1967 slot is empty at the block: the deployment is an uninitialized hub, not a live proxy
- speckKey() and the mirror nonce read zero; value 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Whether any proxy of this implementation initializes later, and who holds its owner key then.
