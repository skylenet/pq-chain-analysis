---
id: treasuryaddresses-f18e53b5-rotate-signer-before-migrating
format: 2
title: "Treasury sales paid only on the order signer's signature"
status: candidate
severity: "INFORMATIONAL"
justification: "Breaks only if the order signer's account takes real code; the manager rotates it by timelock."
category: "migration-notice"
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xf18e53b5b568b0349dc12535c920e96273bfd62c"
  name: "TreasuryAddresses"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xf18e53b5b568b0349dc12535c920e96273bfd62c#code
  proxy_of:
  copies: 1
  family: "0x542de52a2e2ee0a459c93fcdbc9d4c1b5a643b4d4c249853e23b1841f77ccc63"
  upgradeable: "no"
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: "liveness"
action: "The manager queues and executes another order signer before the signer's account takes code."
evidence_level: "source"
checks:
- id: order-recover
  source: "0xf18e53b5b568b0349dc12535c920e96273bfd62c"
  file: project/contracts/TreasuryAddresses.sol
  lines: [793, 794]
  has: "if (recovered != orderSigner) revert InvalidOrderSigner(recovered);"
  says: a sale or combined order is paid only when its signature recovers to the stored orderSigner
  for: [what, evidence-1]
- id: signer-queue
  source: "0xf18e53b5b568b0349dc12535c920e96273bfd62c"
  file: project/contracts/TreasuryAddresses.sol
  lines: [369, 377]
  has: "function queueOrderSigner(address newOrderSigner) external onlyRole(MANAGER_ROLE) {"
  says: the manager queues the new order signer and executes it after a delay
  for: [justification, action]
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for: [what]
sources:
- who: "skylenet:T-01a25f62-47ed-75c4-8250-1a50dd6b1c07"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
- who: "CPerezz:01a257fe (post-snapshot scan, #465)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This treasury contract takes a buyer's payment for a sale order only against a signature from its stored order signer, recovered with ecrecover over the order. An order signer whose account takes real code is no longer recovered, so orders stop paying until the manager queues and executes another signer through the timelock.

## Evidence

- [_pay](https://etherscan.io/address/0xf18e53b5b568b0349dc12535c920e96273bfd62c#code) requires the stored orderSigner's signature; [queueOrderSigner and executeOrderSigner](https://etherscan.io/address/0xf18e53b5b568b0349dc12535c920e96273bfd62c#code) are the manager's delayed rotation.

## Reviewer notes

### Mechanism

The sale, combined and direct order paths hash the EIP-712 sale order (with the treasury) and require ECDSA.recover to return the stored orderSigner before pulling the buyer's payment into the treasury. queueOrderSigner (MANAGER_ROLE) schedules the new signer at _unlockTime() and executeOrderSigner applies it. Under EIP-8151 an order signer whose account has real code is not recovered, and every order reverts InvalidOrderSigner until rotation; an EIP-7702 delegation still recovers.

### Checks

- Header facts at block 26,590,000; row 396 of the post-snapshot rows (#465 scan, #527 file, task #535), family `0x542de52a`, 1 address of the sweep runs this code.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the verified source (task #535).
