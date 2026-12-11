---
id: contract-b33de7e4-rotate-signer-before-migrating
format: 2
title: Smart account's authorized keys stop verifying once their accounts take code
status: candidate
severity: INFORMATIONAL
justification: No key is registered at the block, and the account can replace any key its holder authorizes before migrating.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xb33de7e47d898a8460c2d62fe4e1869af650f0e5"
  name: IthacaAccount
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xb33de7e47d898a8460c2d62fe4e1869af650f0e5#code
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
action: Rotate an authorized key before its account takes real code; the account's super-admin path replaces keys.
evidence_level: bytecode
checks:
- id: erc1271
  selector: "0xb33de7e47d898a8460c2d62fe4e1869af650f0e5"
  fn: isValidSignature(bytes32,bytes)
  says: the account implements ERC-1271 signature checks, with unwrapAndValidateSignature and a key registry (getKey, getKeys, keyAt)
  for: [what]
- id: ecrecover
  bytecode: "0xb33de7e47d898a8460c2d62fe4e1869af650f0e5"
  has: 845f526020600160805f60015afa51
  says: the code calls the ecrecover precompile through its signature helper in two sites
  for: [what, evidence-1]
- id: domain
  call: "0xb33de7e47d898a8460c2d62fe4e1869af650f0e5"
  data: "0x84b0196e"
  is: "0x0f0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000001000000000000000000000000b33de7e47d898a8460c2d62fe4e1869af650f0e500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000160000000000000000000000000000000000000000000000000000000000000000d4974686163614163636f756e74000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006302e352e313100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  says: the account names itself IthacaAccount 0.5.11 in its eip712Domain
  for: [name, evidence-1]
- id: keys
  call: "0xb33de7e47d898a8460c2d62fe4e1869af650f0e5"
  data: "0x2150c518"
  is: "0x0000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  says: the key registry is empty at the block, so no signature path has a key to check against
  for: [what, evidence-2, justification]
- id: context
  call: "0xb33de7e47d898a8460c2d62fe4e1869af650f0e5"
  data: "0xbe766d15"
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: the context key hash is zero at the block, so no delegating account's key is bound either
  for: [justification]
- id: no-upgrade
  selector: "0xb33de7e47d898a8460c2d62fe4e1869af650f0e5"
  fn: upgradeToAndCall(address,bytes)
  absent: true
  says: the code has no upgrade selector, so the deployment is not upgradeable
  for: [upgradeable]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L447
  says: the post-snapshot bytecode sweep found this account comparing an ecrecover result with a stored value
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

An unverified IthacaAccount smart account (0.5.11) recovers signatures with the ecrecover precompile and compares against the key it stores. No key is registered at the block, so nothing is checked and nothing breaks by migration.

## Evidence

- The [code](https://etherscan.io/address/0xb33de7e47d898a8460c2d62fe4e1869af650f0e5#code) carries the key registry (`getKey`, `getKeys`, `keyAt`), `unwrapAndValidateSignature` and two ecrecover sites; its eip712Domain names IthacaAccount 0.5.11.
- `getKeys()` and `getContextKeyHash()` read empty at block 26,590,000 ([the account](https://etherscan.io/address/0xb33de7e47d898a8460c2d62fe4e1869af650f0e5)).

## Reviewer notes

### Mechanism

The same IthacaAccount shape as the sibling card on 0x6a5bafc2 (0.5.12 there, 0.5.11 here): a registry of authorized keys (P-256, WebAuthn P-256, secp256k1, external) in storage, `isValidSignature` unwrapping a wrapped signature and requiring the recovered signer to match the stored key under a super-admin or checker guard, and rotation through `execute` with a signed authorization. This deployment is a standalone contract (no EIP-7702 designator). The sweep also files this address as a 7702-own-key-only row earlier in the same sweep file, a different issue and task; this card covers only the rotate-signer issue. Under EIP-8151 a secp256k1 key's account taking real code stops verifying; if it is the only key the account locks until a new deployment, so the holder rotates first.

### Checks

- eth_getCode at block 26,590,000: 24,529 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- `getKey(bytes32)` reverts on the zero hash; the EIP-712 domain typehash constant appears in the runtime code
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which of the two ecrecover sites serves `isValidSignature` and which the signed `execute` path.
