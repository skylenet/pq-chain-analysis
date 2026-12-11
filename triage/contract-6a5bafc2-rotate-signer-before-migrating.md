---
id: contract-6a5bafc2-rotate-signer-before-migrating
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
  address: "0x6a5bafc2bf124d9442f3187022c85e4d3ef920dd"
  name: IthacaAccount
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x6a5bafc2bf124d9442f3187022c85e4d3ef920dd#code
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
  selector: "0x6a5bafc2bf124d9442f3187022c85e4d3ef920dd"
  fn: isValidSignature(bytes32,bytes)
  says: the account implements ERC-1271 signature checks
  for: [what]
- id: ecrecover
  bytecode: "0x6a5bafc2bf124d9442f3187022c85e4d3ef920dd"
  has: 6020600160805f825afa511860601b
  says: the code calls the ecrecover precompile (loaded by DUP3, so the fixed-gas scan misses it) and XORs the result with a stored value
  for: [what, evidence-1]
- id: domain
  call: "0x6a5bafc2bf124d9442f3187022c85e4d3ef920dd"
  data: "0x84b0196e"
  is: "0x0f0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000e0000000000000000000000000000000000000000000000000000000000000012000000000000000000000000000000000000000000000000000000000000000010000000000000000000000006a5bafc2bf124d9442f3187022c85e4d3ef920dd00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000160000000000000000000000000000000000000000000000000000000000000000d4974686163614163636f756e74000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006302e352e313200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  says: the account names itself IthacaAccount 0.5.12 in its eip712Domain
  for: [name, evidence-1]
- id: keys
  call: "0x6a5bafc2bf124d9442f3187022c85e4d3ef920dd"
  data: "0x2150c518"
  is: "0x0000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  says: the key registry is empty at the block, so no signature path has a key to check against
  for: [what, evidence-2, justification]
- id: context
  call: "0x6a5bafc2bf124d9442f3187022c85e4d3ef920dd"
  data: "0xbe766d15"
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: the context key hash is zero at the block, so no delegating account's key is bound either
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L422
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

An unverified IthacaAccount smart account recovers signatures with the ecrecover precompile and compares against the key it stores. No key is registered at the block, so nothing is checked and nothing breaks by migration.

## Evidence

- The [code](https://etherscan.io/address/0x6a5bafc2bf124d9442f3187022c85e4d3ef920dd#code) calls the ecrecover precompile and XORs the result with the stored value; its eip712Domain names IthacaAccount 0.5.12.
- `getKeys()` and `getContextKeyHash()` read empty at block 26,590,000: no key is registered ([the account](https://etherscan.io/address/0x6a5bafc2bf124d9442f3187022c85e4d3ef920dd)).

## Reviewer notes

### Mechanism

The account matches the shape of ithacaxyz/account's IthacaAccount (EIP-7702 smart account, Porto): it keeps a registry of authorized keys (P-256, WebAuthn P-256, secp256k1, external) in storage, and `isValidSignature` unwraps a wrapped signature, recovers it, and requires the result to match the stored key, plus a super-admin or checker-allowance guard. Key rotation runs through `execute` with a signed authorization, so if the only key is a secp256k1 one whose account takes real code, ecrecover stops returning and the account locks until a new deployment; rotating before the migration avoids it. The public source at main carries version 0.5.10 and keeps the name and version as constants; this build reports 0.5.12 through `eip712Domain()` and holds neither string in its runtime code, so it is a newer or private build.

### Checks

- eth_getCode at block 26,590,000: 23,414 bytes; no EIP-7702 designator; not a proxy (no DELEGATECALL, no upgrade selector)
- Sourcify and Blockscout hold no verified source for the address
- `getKeys()` returns two empty arrays; `getKey(bytes32)` reverts on the zero hash
- The EIP-712 domain typehash constant appears twice in the runtime code; the ecrecover call site once
- The sweep's eq_storage flag is right here: the recovered word is XORed with memory right after the precompile call, though not in the scan's byte layout

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which of the two ecrecover call sites serves `isValidSignature` and which the signed `execute` path, and does the second site compare against a different stored value?
