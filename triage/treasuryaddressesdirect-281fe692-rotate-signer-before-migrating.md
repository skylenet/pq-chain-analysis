---
id: treasuryaddressesdirect-281fe692-rotate-signer-before-migrating
format: 2
title: Treasury's order payments are closed while its order signer is unset
status: candidate
severity: INFORMATIONAL
justification: The order signer is unset at the block, so no payment order can verify, and the manager re-keys it through a queue.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x281fe69245cc248ecc3fcdb05da24db7d60516da"
  name: TreasuryAddressesDirect
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x281fe69245cc248ecc3fcdb05da24db7d60516da#code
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
evidence_level: source
checks:
- id: name
  source: "0x281fe69245cc248ecc3fcdb05da24db7d60516da"
  file: TreasuryAddressesDirect.sol
  line: 23
  has: contract TreasuryAddressesDirect is
  says: the verified contract names itself TreasuryAddressesDirect
  for: [name]
- id: recover
  source: "0x281fe69245cc248ecc3fcdb05da24db7d60516da"
  file: TreasuryAddressesDirect.sol
  lines: [825, 826]
  has: recovered != orderSigner
  says: paying an off-chain sale order requires a backend signature recovering to the stored orderSigner, as do the combined checkout paths
  for: [what, evidence-1]
- id: rekey
  source: "0x281fe69245cc248ecc3fcdb05da24db7d60516da"
  file: TreasuryAddressesDirect.sol
  lines: [378, 397]
  has: orderSigner = update.value
  says: a manager queues a new order signer and executes it after an unlock time
  for: [justification]
- id: signer
  call: "0x281fe69245cc248ecc3fcdb05da24db7d60516da"
  fn: orderSigner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the order signer is unset at the block, so every payment order reverts InvalidOrderSigner
  for: [what, evidence-2, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L455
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

A verified treasury contract pays off-chain sale orders and combined checkouts only against backend signatures that must recover to the stored orderSigner. The signer is unset at the block, so every payment reverts and nothing breaks by migration.

## Evidence

- The [verified code](https://etherscan.io/address/0x281fe69245cc248ecc3fcdb05da24db7d60516da#code) reverts InvalidOrderSigner unless the recovered signer equals `orderSigner`; a manager re-keys through queueOrderSigner and executeOrderSigner after an unlock time.
- `orderSigner()` reads the zero address at block 26,590,000, confirmed by block hash and neighbouring blocks ([the account](https://etherscan.io/address/0x281fe69245cc248ecc3fcdb05da24db7d60516da)).

## Reviewer notes

### Mechanism

TreasuryAddressesDirect (OZ AccessControlUpgradeable + Initializable) pays sale orders and combined checkouts to per-order treasuries: three recover sites (payOrder, payCombined and a third path) bind the order digest with a validity bound and require the signer to equal the stored `orderSigner` (the sweep's eq_storage), marking paidOrderIds. Rotation runs through a queued update with an unlock time (queueOrderSigner, executeOrderSigner, MANAGER_ROLE). At the block the signer is zero, so payments revert; who set it zero (a zero initialization or an update) is not established. Under EIP-8151 a signer whose account takes real code stops payments until re-keyed.

### Checks

- Sourcify full match; paused() reads false at the block; EIP-1967 slots empty (a direct deployment of the upgradeable base)
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Whether the deployer intended the zero signer, and who holds the MANAGER_ROLE that re-keys it.
