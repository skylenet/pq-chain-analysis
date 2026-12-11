---
id: contract-68e50ec6-rotate-signer-before-migrating
format: 2
title: Paymaster's live signer stops verifying if its account takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys it through a scheduled delay.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x68e50ec6d463ca2857224bf33d3c7f171d9346b3"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x68e50ec6d463ca2857224bf33d3c7f171d9346b3#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x899c9031d08f8c488468911f0a1c21e9a64b3cc9"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Propose a new signer early: the re-key applies after a delay, so schedule it before the signer's account takes code."
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0x68e50ec6d463ca2857224bf33d3c7f171d9346b3"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: signer-shape
  selector: "0x68e50ec6d463ca2857224bf33d3c7f171d9346b3"
  fn: proposeSigner(address)
  says: the paymaster re-keys its signer through proposeSigner, applySigner and cancelSigner with a pending eta
  for: [what, action]
- id: signer
  call: "0x68e50ec6d463ca2857224bf33d3c7f171d9346b3"
  fn: signer()(address)
  is: "0x19a689830236ed6b78395f62b6724f5fcb647c5a"
  says: the stored signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x19a689830236ed6b78395f62b6724f5fcb647c5a"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: no-pending
  call: "0x68e50ec6d463ca2857224bf33d3c7f171d9346b3"
  fn: pendingSigner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: no signer rotation is pending at the block
  for: [what, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L497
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

An unverified ERC-4337-style sponsorship paymaster (addStake, deposit, withdrawTo, linked accounts with a qualification window) carries a live signer that authorizes its sponsored operations, with the re-key running through a scheduled delay.

## Evidence

- The [code](https://etherscan.io/address/0x68e50ec6d463ca2857224bf33d3c7f171d9346b3#code) carries `signer()`, `proposeSigner(address)`, `applySigner()`, `cancelSigner()`, `pendingSignerEta()`, `addStake(uint32)` and one ecrecover callsite.
- `signer()` reads 0x19a68983…7c5a, a plain key, with `pendingSigner()` zero, at block 26,590,000 ([the account](https://etherscan.io/address/0x68e50ec6d463ca2857224bf33d3c7f171d9346b3)).

## Reviewer notes

### Mechanism

The same paymaster design as 0x05b07f49, deployed live: the stored `signer` authorizes the sponsored operations by signature (the sweep's eq_storage) — linked addresses with nonces, a qualification window, stake and deposits. The owner (an EIP-7702-delegated account, also the guardian) proposes a signer and applies it after an eta. Under EIP-8151 the signer's account taking real code stops sponsorships until the delayed rotation applies, so the rotation must be scheduled before the migration.

### Checks

- eth_getCode at block 26,590,000: 16,924 bytes; no EIP-7702 designator on the account itself; not a proxy; Sourcify and Blockscout hold no verified source
- guardian() reads the owner's delegated account; the EIP-712 domain typehash appears once
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which sponsored path consumes the signer's signature, and who operates that key.
