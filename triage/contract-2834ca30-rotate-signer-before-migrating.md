---
id: contract-2834ca30-rotate-signer-before-migrating
format: 2
title: Liquidity hook's signed path verifies against its stored owner
status: candidate
severity: INFORMATIONAL
justification: The hook's owner is a plain key at the block, and the owner re-keys by its own setter before any migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x2834ca30bc8b6767544d799751edda218e50bacc"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x2834ca30bc8b6767544d799751edda218e50bacc#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x41a8d4ec910311b3eb0a5255745db9b7c0215572"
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
  bytecode: "0x2834ca30bc8b6767544d799751edda218e50bacc"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: hook-shape
  selector: "0x2834ca30bc8b6767544d799751edda218e50bacc"
  fn: beforeAddLiquidity(address,(address,address,uint24,int24,address),(int24,int24,int256,bytes32),bytes)
  says: the code is a Uniswap v4 hook (before/after liquidity hooks, donate, poolKey, HookNotImplemented) with an owner and a treasury
  for: [what]
- id: owner
  call: "0x2834ca30bc8b6767544d799751edda218e50bacc"
  fn: owner()(address)
  is: "0x41a8d4ec910311b3eb0a5255745db9b7c0215572"
  says: the stored owner at the block, which also reads as the treasury
  for: [what, evidence-2]
- id: owner-code
  code: "0x41a8d4ec910311b3eb0a5255745db9b7c0215572"
  is: empty
  says: the owner's account is a plain key today, so it still signs
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L493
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

An unverified Uniswap v4 liquidity hook (before/after add and remove liquidity, donate, a partner token and treasury, an allowed-liquidity list) recovers signatures with the ecrecover precompile and compares them with its stored owner, a plain key at the block.

## Evidence

- The [code](https://etherscan.io/address/0x2834ca30bc8b6767544d799751edda218e50bacc#code) carries `beforeAddLiquidity`, `beforeRemoveLiquidity`, `donate((address,address,uint24,int24,address),uint256,uint256,bytes)`, `poolKey()`, `TREASURY()` and one ecrecover callsite.
- `owner()` reads 0x41a8d4ec…5572, a plain key that also reads as the treasury, at block 26,590,000 ([the account](https://etherscan.io/address/0x2834ca30bc8b6767544d799751edda218e50bacc)).

## Reviewer notes

### Mechanism

The contract is a Uniswap v4 hook managing liquidity incentives for a partner pool: it gates which liquidity may be added (setAllowedLiquidity, liquidityAddedAt), accepts donations, and routes fees to a treasury (the owner address). The ecrecover site and the sweep's eq_storage flag point to a signed path compared against storage — most plausibly the owner's authorization over hook configuration. Under EIP-8151 the owner's account taking real code stops that path until re-keyed; the hook's core gating continues.

### Checks

- eth_getCode at block 26,590,000: 24,564 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- PARTNER_TOKEN() reads the zero address at the block; pendingOwner() zero
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which function consumes the signature (hook configuration or donation routing), and who holds the owner key.
