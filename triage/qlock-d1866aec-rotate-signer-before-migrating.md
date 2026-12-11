---
id: qlock-d1866aec-rotate-signer-before-migrating
format: 2
title: Vault NFT's mint vouchers stop verifying if its signer's account takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xd1866aec345c085ba786b56e7cf7e41eae3df3f0"
  name: QLock
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xd1866aec345c085ba786b56e7cf7e41eae3df3f0#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x82782942e06bc9da074fa6364e18b1d8c2583ad1"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new voucherSigner before replacing the signer account's code; the owner can do it at once.
evidence_level: source
checks:
- id: name
  source: "0xd1866aec345c085ba786b56e7cf7e41eae3df3f0"
  file: QLock.sol
  line: 37
  has: contract QLock is ERC721, ERC2981, EIP712, Ownable
  says: the verified contract names itself QLock, a vault NFT with a Winternitz one-time-signature vault
  for: [name]
- id: recover
  source: "0xd1866aec345c085ba786b56e7cf7e41eae3df3f0"
  file: QLock.sol
  line: 122
  has: ECDSA.recover(digest, signature) != voucherSigner
  says: minting against a voucher requires the signature to recover to the stored voucherSigner
  for: [what, evidence-1]
- id: wots
  source: "0xd1866aec345c085ba786b56e7cf7e41eae3df3f0"
  file: QLock.sol
  lines: [212, 228]
  has: WOTS.commitmentOf(sig, m, vaultKeyTag(tokenId, nonce)) != key
  says: unlocking a locked token verifies a hash-based Winternitz signature against the stored commitment, which ecrecover never touches
  for: [what, justification]
- id: rekey
  source: "0xd1866aec345c085ba786b56e7cf7e41eae3df3f0"
  file: QLock.sol
  lines: [99, 101]
  has: voucherSigner = signer_
  says: the owner alone replaces the voucher signer
  for: [action, justification]
- id: signer
  call: "0xd1866aec345c085ba786b56e7cf7e41eae3df3f0"
  fn: voucherSigner()(address)
  is: "0xb8317041520362170b285ab25c54a3652f131d27"
  says: the stored voucher signer at the block
  for: [what, evidence-2]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L456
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

A verified vault NFT mints against vouchers signed by the stored voucherSigner, a plain key at the block, and lets owners lock tokens behind hash-based Winternitz commitments that survive the migration.

## Evidence

- The [verified code](https://etherscan.io/address/0xd1866aec345c085ba786b56e7cf7e41eae3df3f0#code) reverts BadVoucher unless `ECDSA.recover` equals `voucherSigner`, and unlockVault verifies a 67-word WOTS signature against the stored commitment.
- `voucherSigner()` reads 0xb8317041…1d27, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0xd1866aec345c085ba786b56e7cf7e41eae3df3f0)).

## Reviewer notes

### Mechanism

QLock is an ERC721 whose holders can deposit the token into an on-chain vault locked behind a Winternitz one-time-signature commitment (WOTS.commitmentOf over the vault key tag), unlocked later by a 67-word WOTS signature — a hash-based, post-quantum-safe path beside the ECDSA one. The ECDSA path is the mint voucher: hashVoucher over the minter, deadline and entries, recovered and compared with the stored `voucherSigner` (the sweep's eq_storage). The owner is an EIP-7702-delegated account at the block, whose direct calls keep working under EIP-8151; it re-keys the voucher signer.

### Checks

- Sourcify full match; the owner reads a 23-byte EIP-7702-delegated account at the block
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who operates the voucher-signer key, and whether mints ran after the block.
