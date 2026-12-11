---
id: contract-e80f64d0-rotate-signer-before-migrating
format: 2
title: USDC position's stored key signs through a verifier of undecoded kind
status: candidate
severity: INFORMATIONAL
justification: A key and verifier are configured and the position is in use, but which primitive signs for it is not established.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xe80f64d0668992c821991181e0a2df26680688b4"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xe80f64d0668992c821991181e0a2df26680688b4#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x70062d6d4dcf61fe428c86202dbc5827b8445034"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action:
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0xe80f64d0668992c821991181e0a2df26680688b4"
  has: ffffffffffffffffffffffff16602083602481845afa9283
  says: the code runs a masked-address staticcall beside its verifier delegation, an ecrecover-shaped site the fixed-gas scan misses
  for: [what, evidence-1]
- id: pq-key
  call: "0xe80f64d0668992c821991181e0a2df26680688b4"
  data: "0xd8aa95b8"
  is: "0x000000000000000000000000bb6a93f74e72556d12444fa330538c55ff76f5e4"
  says: a key (pqKey) is stored at the block
  for: [what, evidence-2]
- id: key-hash
  call: "0xe80f64d0668992c821991181e0a2df26680688b4"
  fn: pqKeyHash()(bytes32)
  is: "0x143f45ad51a80a3d1a2a915a81ee1e0143f88700a85d8b2b920da01babb22b72"
  says: the key's hash is set at the block
  for: [what, evidence-2]
- id: verifier
  call: "0xe80f64d0668992c821991181e0a2df26680688b4"
  fn: verifier()(address)
  is: "0x3da6f4c5d9f9f9e462b679988604c8642747a7c2"
  says: signature checks delegate to a verifier contract whose only selector is verify(address,bytes,bytes)
  for: [what]
- id: used
  call: "0xe80f64d0668992c821991181e0a2df26680688b4"
  fn: nonce()(uint256)
  is: "0x0000000000000000000000000000000000000000000000000000000000000003"
  says: the replay nonce reads 3, so the signed flow has run
  for: [what, evidence-2]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L442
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

An unverified USDC position contract stores a key (pqKey and its hash) and delegates signature checks to a verifier contract, beside an ecrecover-shaped call; its replay nonce reads 3, so the signed flow has run.

## Evidence

- The [code](https://etherscan.io/address/0xe80f64d0668992c821991181e0a2df26680688b4#code) carries `pqKey()`, `pqKeyHash()`, `verifier()`, `adapter()`, `asset()` (USDC), `TYPEHASH()`, `nonce()` and a masked-address staticcall.
- `pqKey()` reads 0xbb6a93f7…f5e4, `pqKeyHash()` and `nonce()` (3) are set, and `verifier()` reads 0x3da6f4c5…7a7c2 at block 26,590,000 ([the account](https://etherscan.io/address/0xe80f64d0668992c821991181e0a2df26680688b4)).

## Reviewer notes

### Mechanism

A 4,929-byte position contract: asset is USDC, MAX_NATIVE bounds a native balance, adapter (0x4fc1debf…, 2,651 bytes) and verifier (0x3da6f4c5…, 24,032 bytes, single selector verify(address,bytes,bytes)) are fixed. The only recent inbound calls use selector 0x95bff582, absent from every signature database, which now reverts empty (it takes arguments). The sweep's eq_storage flag and the ecrecover-shaped staticcall suggest a recovered-vs-stored comparison, while the pqKey naming suggests a post-quantum key design; both may serve different paths. The owner (0x70062d6d…) is a plain key. Until the entry point and the verifier's primitive are decoded, the card carries the state and the open question.

### Checks

- eth_getCode at block 26,590,000: 4,929 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- TYPEHASH() reads 0x50df1118…1294; MAX_NATIVE() reads 500,000,000,000,000,000,000; asset() reads the USDC contract 0xa0b86991…eb48
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- What selector 0x95bff582 does, which value the recovered signer compares against, and whether the verifier checks an ECDSA or a post-quantum key.
