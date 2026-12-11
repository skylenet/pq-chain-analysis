---
id: contract-1092818d-rotate-signer-before-migrating
format: 2
title: NFT sale's signed orders stop verifying if the order signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes code, and the operator Safe re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x1092818d8f75a0de3d2e152e8d8488eb992ba738"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x1092818d8f75a0de3d2e152e8d8488eb992ba738#code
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
action: Set a new orderSigner before replacing the signer account's code; the operator Safe can do it at once.
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0x1092818d8f75a0de3d2e152e8d8488eb992ba738"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile with the address pushed 21 bytes ahead, a layout the fixed-gas scan misses
  for: [what, evidence-1]
- id: signer-getter
  selector: "0x1092818d8f75a0de3d2e152e8d8488eb992ba738"
  fn: orderSigner()
  says: the code has a stored order signer
  for: [what]
- id: set-signer
  selector: "0x1092818d8f75a0de3d2e152e8d8488eb992ba738"
  fn: setOrderSigner(address)
  says: the code has a function that replaces the order signer
  for: [action]
- id: signer
  call: "0x1092818d8f75a0de3d2e152e8d8488eb992ba738"
  fn: orderSigner()(address)
  is: "0x9e310ae817e43ffb34d1308dae6404f62755766b"
  says: the stored order signer at the block
  for: [what, evidence-2, justification]
- id: signer-code
  code: "0x9e310ae817e43ffb34d1308dae6404f62755766b"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: operator-set
  call: "0x1092818d8f75a0de3d2e152e8d8488eb992ba738"
  data: "0x937832f90000000000000000000000001111111111111111111111111111111111111111"
  from: "0xd9e5f111958aae476a0f130d556db705b1d2b8e5"
  is: "0x"
  says: a read-only simulation of setOrderSigner by the operator succeeds, while a random caller reverts with 0xae5e3e00
  for: [action, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L424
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

An unverified ERC-721 sale recovers mint orders with the ecrecover precompile and compares against the orderSigner it stores; the signer is a plain key at the block. When that account takes real code, orders stop verifying until the operator Safe calls setOrderSigner.

## Evidence

- The [code](https://etherscan.io/address/0x1092818d8f75a0de3d2e152e8d8488eb992ba738#code) carries `orderSigner()`, `setOrderSigner(address)`, `usedOrder(bytes32)` and the ECDSA invalid-signature errors, and calls the ecrecover precompile.
- `orderSigner()` reads 0x9e310ae8…766b, a plain key, and a simulated setOrderSigner by the operator Safe succeeds at block 26,590,000 ([the account](https://etherscan.io/address/0x1092818d8f75a0de3d2e152e8d8488eb992ba738)).

## Reviewer notes

### Mechanism

The contract sells an ERC-721 collection against signed orders: the buyer presents a signature over an order (EIP-712 domain present), the code recovers the signer with the ecrecover precompile and requires it to equal the stored `orderSigner`, marks the order hash used in `usedOrder(bytes32)`, and prices by `priceWei(uint256)` with `QuoteExpired`, `InvalidOrder` and `SupplyExhausted` guards. The operator (`operator()`, a SafeProxy with masterCopy 0xff51a589…, threshold 2 of 3 owners) is the only caller `setOrderSigner(address)` accepts. Under EIP-8151 a signer account with real code stops recovering, so orders fail until the operator re-keys; rotation by the operator before the migration avoids the gap.

### Checks

- eth_getCode at block 26,590,000: 10,231 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- setOrderSigner simulated from a random address reverts with 0xae5e3e00; from the current orderSigner, the same error
- getThreshold() on the operator Safe: 2; getOwners(): 3 addresses
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which entry point carries the signed-order check (the mint or a separate claim), and whether the sale is open (`saleEpoch` reads 1)?
