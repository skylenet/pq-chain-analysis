---
id: privatevault-ffca4023-rotate-signer-before-migrating
format: 2
title: Private vaults answer 1271 against an owner they can never re-key
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the owner key's account takes code, and the vault fixes its owner at init with no setter.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xffca40232fddd8216605a02f0a60473ee20b45f6"
  name: PrivateVault
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x34c1b3f20c83f0d959ea8ff5a6d37960bd2362e3#code
  proxy_of: "0x34c1b3f20c83f0d959ea8ff5a6d37960bd2362e3"
  copies: 8
  family: "0x751954bbbd31f243a902aa3bb80c8f10356e94e8dcf00d257d01f80cbb411c26"
  upgradeable: "no"
  admin:
value:
  usd: 28
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Redeploy the vault with a new owner, or keep the owner key's account a plain key, before any migration.
evidence_level: source
checks:
- id: name
  source: "0x34c1b3f20c83f0d959ea8ff5a6d37960bd2362e3"
  file: PrivateVault.sol
  line: 22
  has: contract PrivateVault is Initializable, ReentrancyGuard, ERC721Holder, ERC1155Holder, IERC1271, IPrivateVault
  says: the verified implementation names itself PrivateVault, deployed as minimal clones
  for: [name]
- id: clone
  bytecode: "0xffca40232fddd8216605a02f0a60473ee20b45f6"
  has: 363d3d373d3d3d363d7334c1b3f20c83f0d959ea8ff5a6d37960bd2362e3
  says: the address is an EIP-1167 clone delegating to the verified implementation
  for: [what, evidence-1]
- id: recover
  source: "0x34c1b3f20c83f0d959ea8ff5a6d37960bd2362e3"
  file: PrivateVault.sol
  line: 262
  has: isValidSignatureNow(vaultOwner, hash, signature)
  says: the vault's ERC-1271 answers verify against its stored vaultOwner with OZ SignatureChecker
  for: [what, evidence-1]
- id: no-rekey
  source: "0x34c1b3f20c83f0d959ea8ff5a6d37960bd2362e3"
  file: PrivateVault.sol
  lines: [56, 62]
  has: vaultOwner = _owner
  says: initialize fixes the vaultOwner once and no function changes it, so a migration needs a new deployment
  for: [what, action, justification]
- id: owner
  call: "0xffca40232fddd8216605a02f0a60473ee20b45f6"
  fn: vaultOwner()(address)
  is: "0xb972b6939f878797001046b49978de04d7b3052f"
  says: this clone's stored vaultOwner at the block, an ERC-1967 minimal proxy account
  for: [what, evidence-2]
- id: no-upgrade
  selector: "0x34c1b3f20c83f0d959ea8ff5a6d37960bd2362e3"
  fn: upgradeToAndCall(address,bytes)
  absent: true
  says: the implementation has no upgrade selector and the clone has no admin path, so a vault cannot re-key or upgrade
  for: [upgradeable]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L466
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

A family of eight PrivateVault clones (escrow vaults holding users' tokens and native balance) answers ERC-1271 checks against the vaultOwner fixed at initialization, with no function to change it.

## Evidence

- The [verified implementation](https://etherscan.io/address/0x34c1b3f20c83f0d959ea8ff5a6d37960bd2362e3#code) verifies 1271 signatures with `SignatureChecker.isValidSignatureNow(vaultOwner, …)` and fixes `vaultOwner` once in initialize.
- This clone reads `vaultOwner()` 0xb972b693…052f, an ERC-1967 minimal proxy account, at block 26,590,000 ([the account](https://etherscan.io/address/0xffca40232fddd8216605a02f0a60473ee20b45f6)).

## Reviewer notes

### Mechanism

The family is eight EIP-1167 clones of PrivateVault (sweep/deposit escrow vaults; the clone holding the most is 0xffca4023 at about $28, the others $0 to $7). Funds move only by the vaultOwner's direct calls (onlyOwner sweeps) or whitelisted config-manager callers; the signature path is the ERC-1271 answer, which apps use to verify "the vault signed" (the sweep's eq_storage via OZ SignatureChecker: ecrecover for a plain-key owner, else the owner's own 1271). This clone's vaultOwner is an ERC-1967 minimal proxy (61 bytes) whose implementation slot reads 0x00000110dcdedc9581cb5ecb8467282f2926534d, a 17,694-byte account whose owner() and signer() read empty at the block — the effective key behind it is not decoded. Under EIP-8151 a secp256k1 key behind the vaultOwner stops the 1271 answers with no in-place re-key; the owner can still move the funds out directly.

### Checks

- eth_getCode at block 26,590,000: 45 bytes on the clone (EIP-1167); 8,014 bytes on the implementation; Sourcify full match for the implementation
- The EIP-1967 slot of 0xb972b693…052f reads 0x00000110dcdedc9581cb5ecb8467282f2926534d at the block
- value at block 26,590,000: about $28 on this clone (the family's largest), $0 to $7 on the others

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- What account implementation the vaultOwner proxy points at and which key it answers with, and whether the seven sibling clones share owner shapes.
