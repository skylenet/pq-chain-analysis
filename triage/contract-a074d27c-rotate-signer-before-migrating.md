---
id: contract-a074d27c-rotate-signer-before-migrating
format: 2
title: NFT voucher claims close until the owner sets a voucher signer
status: candidate
severity: INFORMATIONAL
justification: The voucher signer is unset at the block, so no signature is checked, and the owner Safe re-keys it without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x364f35332833a7533148f53797d26a2ed5cd48aa"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a voucherSigner whose account stays a plain key, or re-key before the signer's account takes code.
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: setter
  selector: "0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6"
  fn: setVoucherSigner(address)
  says: the code has a function that replaces the voucher signer
  for: [action]
- id: claim
  selector: "0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6"
  fn: claim((address,uint256,uint8,uint256,uint64),bytes,uint8)
  says: the code has a claim path over an EIP-712 voucher digest, keyed by voucherClaimed(uint256)
  for: [what]
- id: signer
  call: "0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6"
  fn: voucherSigner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the voucher signer is unset at the block, so no claim can pass a signature check
  for: [what, evidence-2, justification]
- id: guard
  call: "0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6"
  data: "0xaf6e40d00000000000000000000000001111111111111111111111111111111111111111"
  from: "0x364f35332833a7533148f53797d26a2ed5cd48aa"
  is: "0x"
  says: a read-only simulation of setVoucherSigner by the owner succeeds, while a random caller reverts with OwnableUnauthorizedAccount
  for: [action, justification]
- id: owner-code
  code: "0x364f35332833a7533148f53797d26a2ed5cd48aa"
  is: contract
  bytes: 123
  says: the owner is a Safe proxy (threshold 2, masterCopy 0xff51a589…) at the block
  for: [justification]
- id: no-upgrade
  selector: "0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6"
  fn: upgradeToAndCall(address,bytes)
  absent: true
  says: the code has no upgrade selector and no delegatecall, so the deployment is not upgradeable
  for: [upgradeable]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L429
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

An unverified NFT collection ("Catfooding Catgents") mints against EIP-712 vouchers: the code recovers a signature with the ecrecover precompile and compares it with the voucherSigner it stores. The signer is unset at the block, so no signature is checked and nothing breaks by migration.

## Evidence

- The [code](https://etherscan.io/address/0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6#code) carries `claim((address,uint256,uint8,uint256,uint64),bytes,uint8)`, `voucherDigest`, `setVoucherSigner(address)` and one ecrecover callsite.
- `voucherSigner()` reads the zero address, and a simulated `setVoucherSigner` succeeds only from the owner Safe, at block 26,590,000 ([the account](https://etherscan.io/address/0xa074d27c3050cc231ef0ac9e05a7eb19e7b73bd6)).

## Reviewer notes

### Mechanism

The contract mints an ERC-721 collection through signed vouchers: claim takes a voucher struct (recipient, amount, kind, price, deadline), checks voucherClaimed nonces and litter caps, hashes the voucher with voucherDigest over an EIP-712 domain, recovers with the ecrecover precompile, and requires the signer to equal the stored voucherSigner (the sweep's eq_storage). setVoucherSigner is owner-gated (OZ Ownable2Step; the owner is a Safe proxy with threshold 2 at the block). Pausable with EnforcedPause and BundleOff, LitterFull guards. Under EIP-8151 a voucher signer whose account takes real code stops verifying; claims fail until the owner Safe re-keys.

### Checks

- eth_getCode at block 26,590,000: 14,703 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- getThreshold() on the owner Safe: 2; feeWallet() reads 0xb88a1cdb…; litterAdopted() reads 4
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Who holds the owner Safe's keys, and whether a voucher signer was set after the block.
