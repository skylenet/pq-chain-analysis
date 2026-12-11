---
id: contract-0b0b77f1-rotate-signer-before-migrating
format: 2
title: Payout vault's live operator stops verifying if its account takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the operator's account takes real code, and the owner re-keys the operator without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x0b0b77f15370efa3a8138f19fde20067015d8456"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x0b0b77f15370efa3a8138f19fde20067015d8456#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x8eacebc4dd5416807f5491bee4354f3e0fdf9ab4"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new operator before replacing the operator account's code; the owner can do it at once.
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0x0b0b77f15370efa3a8138f19fde20067015d8456"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: payout-shape
  selector: "0x0b0b77f15370efa3a8138f19fde20067015d8456"
  fn: payout(bytes32,address,address,uint256)
  says: the code pays out against CLAIM_TYPEHASH signatures beside claimUsed(bytes32), per-address limits and a cold wallet
  for: [what]
- id: operator
  call: "0x0b0b77f15370efa3a8138f19fde20067015d8456"
  fn: operator()(address)
  is: "0xe58d54296937ad25462aaa028d24c8a40b486ed8"
  says: the stored operator at the block
  for: [what, evidence-2]
- id: operator-code
  code: "0xe58d54296937ad25462aaa028d24c8a40b486ed8"
  is: empty
  says: the operator's account is a plain key today, so it still signs
  for: [justification]
- id: owner-code
  code: "0x8eacebc4dd5416807f5491bee4354f3e0fdf9ab4"
  is: empty
  says: the owner is a plain key at the block, so it can re-key
  for: [justification]
- id: no-upgrade
  selector: "0x0b0b77f15370efa3a8138f19fde20067015d8456"
  fn: upgradeToAndCall(address,bytes)
  absent: true
  says: the code has no upgrade selector, so the deployment is not upgradeable
  for: [upgradeable]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L501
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

An unverified payout vault pays claims against CLAIM_TYPEHASH signatures, one-use by claim hash, under per-address limits, with a cold wallet for sweeps. The stored operator signs the payouts and is a plain key at the block.

## Evidence

- The [code](https://etherscan.io/address/0x0b0b77f15370efa3a8138f19fde20067015d8456#code) carries `payout(bytes32,address,address,uint256)`, `CLAIM_TYPEHASH()`, `claimUsed(bytes32)`, `limits(address)`, `coldWallet()`, `setOperator(address)` and one ecrecover callsite.
- `operator()` reads 0xe58d5429…6ed8, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0x0b0b77f15370efa3a8138f19fde20067015d8456)).

## Reviewer notes

### Mechanism

The dispatch decodes to an Ownable2Step + Pausable payout vault (the same shape as 0x657e8cb8, deployed live): payout executes a claim signed under the EIP-712 domain and consumed once (claimUsed, ClaimAlreadyUsed), bounded by per-address daily limits (setLimit, spentToday), sweeping to a cold wallet. The stored `operator` backs the signature path the sweep's eq_storage flagged (the recovered-compared-with-stored shape). setOperator is owner-gated; both roles are plain keys at the block. Under EIP-8151 the operator's account taking real code stops payouts until re-keyed.

### Checks

- eth_getCode at block 26,590,000: 6,365 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- limits and spentToday read their defaults; paused() false
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Who operates the operator key, and whether payouts ran after the block.
