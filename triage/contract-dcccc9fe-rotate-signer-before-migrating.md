---
id: contract-dcccc9fe-rotate-signer-before-migrating
format: 2
title: "The account's ERC-1271 signatures stop if its owner key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the owner's account takes real code; the owner is fixed once initialize ran.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xdcccc9fe03f1bf43e5d70de93c6c7402dccc302a"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xdcccc9fe03f1bf43e5d70de93c6c7402dccc302a#code
  proxy_of:
  copies: 1
  family:
  upgradeable:
  admin: "0xc1fffcc6cf0ab72f4bec3a54845031728d73da87"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Move the account to delegate code with a replaceable owner before the owner key's account takes real code."
evidence_level: bytecode
sources:
- who: "CPerezz:01a257fe (post-snapshot scan, #465)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
  rating: INFORMATIONAL
- who: "skylenet:T-01a261d8-cdfb-7694-8f39-e9ea814d49bd"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This account delegates to EIP-7702 code that validates its ERC-1271 signature against a stored owner key. initialize set that owner once, signed by the account's own key, and cannot run again. If the owner's account takes real code, the account's ERC-1271 signatures stop validating.

## Evidence

- [the delegate's code](https://etherscan.io/address/0x2e2bae80771e8cf332e2d3bfd14f6e23f87b08c7#code) loads the stored owner (0x8fa-0x909) and recovers the signature (0xc25); initialize writes the owner once (0x490).
- [the account](https://etherscan.io/address/0xdcccc9fe03f1bf43e5d70de93c6c7402dccc302a#readContract) delegates to that code, names its owner, a plain key, and refuses a second initialize.

## Reviewer notes

### Mechanism

The account's code is an EIP-7702 delegation to 0x2e2bae80 (0xef0100 followed by that address at the block). In the delegate, isValidSignature (0x1626ba7e) reads the owner from the namespaced slot 0xcefbf1ce...4900 (0x8fa-0x909) and recovers the signature with ecrecover at 0xc25. initialize (0xd1f57894) requires the signature to recover to ADDRESS (0x44a-0x456), refuses when the owner is set (0x382-0x39f, AlreadyInitialized), and writes the owner once (0x490). No other function writes that slot; the owner getter (0x140) and withdrawETH (0x50a) read it. Under EIP-8151 a signer whose account has real code is not recovered, so the account's ERC-1271 validation fails once its owner's key takes code, and nothing replaces the owner.

### Checks

- Header facts at block 26,590,000; row 675 of the post-snapshot rows (#465, task #1437), family 0xd95f0a52. The row's address is the delegate 0x2e2bae80, which refuses to run at its own address (NotDelegated, 0x9ccd6d76); the account in use is 0xdcccc9fe.
- owner() is 0xc1FF...dA87, a plain key with nonce 70; the account holds 0 ETH.
- initialize reverts AlreadyInitialized (0x0dc149f0) for a foreign caller.

### Questions

- What the owner key authorizes beyond the ERC-1271 validation was not followed: the isValidSignature path's second check (0x65c-0x6bf) was not read.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the bytecode at the block (task #1437).

