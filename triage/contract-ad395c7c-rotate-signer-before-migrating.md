---
id: contract-ad395c7c-rotate-signer-before-migrating
format: 2
title: Router token's backend signature stops verifying if its signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner Safe re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xad395c7cf7e7b3389516861e051db3aed2422dba"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xad395c7cf7e7b3389516861e051db3aed2422dba#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x11d0d7084fd7918d9466db822a7a23d9b13f5458"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new backendSigner before replacing the signer account's code; the owner Safe can do it at once.
evidence_level: bytecode
checks:
- id: setter
  selector: "0xad395c7cf7e7b3389516861e051db3aed2422dba"
  fn: setBackendSigner(address)
  says: the code has a function that replaces the backend signer
  for: [action]
- id: erc1271
  selector: "0xad395c7cf7e7b3389516861e051db3aed2422dba"
  fn: isValidSignature(bytes32,bytes)
  says: the account answers ERC-1271 checks, beside the ECDSA-shaped backend signer flow
  for: [what]
- id: signer
  call: "0xad395c7cf7e7b3389516861e051db3aed2422dba"
  fn: backendSigner()(address)
  is: "0xd79a41f281ef6016b7c8b050927afe3a69ae0c9e"
  says: the stored backend signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0xd79a41f281ef6016b7c8b050927afe3a69ae0c9e"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: guard
  call: "0xad395c7cf7e7b3389516861e051db3aed2422dba"
  data: "0x36f956700000000000000000000000001111111111111111111111111111111111111111"
  from: "0x11d0d7084fd7918d9466db822a7a23d9b13f5458"
  is: "0x"
  says: a read-only simulation of setBackendSigner by the owner succeeds, while a random caller reverts with OwnableUnauthorizedAccount
  for: [action, justification]
- id: owner-code
  code: "0x11d0d7084fd7918d9466db822a7a23d9b13f5458"
  is: contract
  bytes: 123
  says: the owner is a Safe proxy (123 bytes) at the block
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L448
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

An unverified token with a router, roles and a price oracle stores a backendSigner that the sweep's flag ties to an ecrecover comparison, and answers ERC-1271 checks. The signer is a plain key at the block.

## Evidence

- The [code](https://etherscan.io/address/0xad395c7cf7e7b3389516861e051db3aed2422dba#code) carries `backendSigner()`, `setBackendSigner(address)`, `setRoles`, `setGuardian`, `primaryOracle()`, `router()` and `isValidSignature(bytes32,bytes)`.
- `backendSigner()` reads 0xd79a41f2…0c9e, a plain key, and a simulated setBackendSigner succeeds only from the owner Safe, at block 26,590,000 ([the account](https://etherscan.io/address/0xad395c7cf7e7b3389516861e051db3aed2422dba)).

## Reviewer notes

### Mechanism

The contract is a router-gated token: roles as a bitmask per address (roles, setRoles, ROLE_HOOK, ROLE_CHECKER, ROLE_ORACLE), guardians (setGuardian), an OnlyRouter guard on transfers (router() reads 0xbeb0009a…bf2a), a primaryOracle, a treasury, pause with per-address unpause, a beacon blob parser (MalformedBlob), and an ERC-1271 isValidSignature. The stored `backendSigner` backs the signed path the sweep's eq_storage flagged (the recovered-compared-with-stored shape; the exact consumer is not decoded). setBackendSigner is owner-gated (OZ Ownable2Step; the owner is a Safe proxy). Under EIP-8151 the signer's account taking real code stops its path until re-keyed.

### Checks

- eth_getCode at block 26,590,000: 4,643 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- treasury() and primaryOracle() read configured addresses at the block; totalSupply() reverts (supply tracked in the router)
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which path consumes the backend signer's signature (quote pricing, guardian recovery, or transfers), and who operates that key.
