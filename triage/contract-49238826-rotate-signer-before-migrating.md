---
id: contract-49238826-rotate-signer-before-migrating
format: 2
title: Signature-checking contract's stored compare is not decodable
status: candidate
severity: INFORMATIONAL
justification: The code recovers signatures and compares them with stored values, but no selector or getter is decodable from bytecode.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x49238826361cc369e23619c513cfc240a5d8cbd2"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x49238826361cc369e23619c513cfc240a5d8cbd2#code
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
action:
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0x49238826361cc369e23619c513cfc240a5d8cbd2"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: code
  code: "0x49238826361cc369e23619c513cfc240a5d8cbd2"
  is: contract
  says: the address runs deployed code, not a delegation
  for: [what, evidence-1]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L490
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

An unverified contract recovers signatures with the ecrecover precompile and compares the results with stored values (the sweep's flag), but no selector or getter is decodable, so which paths check signatures and against what is not established.

## Evidence

- The [code](https://etherscan.io/address/0x49238826361cc369e23619c513cfc240a5d8cbd2#code) is 9,913 bytes of deployed bytecode with one ecrecover callsite and no EIP-7702 designator.
- The sweep's eq_storage flag fired on this address at block 26,590,000 ([the account](https://etherscan.io/address/0x49238826361cc369e23619c513cfc240a5d8cbd2)).

## Reviewer notes

### Mechanism

The dispatch selector space holds no entry a signature database names beyond the Panic and LOCK errors, so the ABI is unknown: the contract may dispatch by fallback or use private tables. The one ecrecover callsite and the sweep's eq_storage flag agree that a recovered value is compared with storage, but which function consumes it, which storage slot holds the match target, and whether the path is live at the block are not established from bytecode. The row is filed to keep the contract on the board for a confirmer with source or traces.

### Checks

- eth_getCode at block 26,590,000: 9,913 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- No getter in the probe list (owner, signer, admin and 20 more) answered
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode (task #536, rows 421 to 500).

### Questions

- Which function consumes the ecrecover result, which storage slot holds the match target, and whether the path is live at the block.
