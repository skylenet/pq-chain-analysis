---
id: contract-4f353ba2-rotate-signer-before-migrating
format: 2
title: Timelocked-signer wallets lock if the signer's account moves to code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner can re-key it, though only through a delay.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x4f353ba2beec53f80441d173149498a92067bad7"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x4f353ba2beec53f80441d173149498a92067bad7#code
  proxy_of:
  copies: 2
  family: "0x6ed233e6dd25c2da2ba4ebe3c2af052af698350060cdf4e4b143e3a57955aa69"
  upgradeable: "no"
  admin: "0xac40822f757a8c85e72cb82d0eae0cb7bdd6ca40"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Schedule and apply a new signer before the signer's account takes code; the delay makes early rotation necessary.
evidence_level: bytecode
checks:
- id: erc1271
  selector: "0x4f353ba2beec53f80441d173149498a92067bad7"
  fn: isValidSignature(bytes32,bytes)
  says: the wallet answers ERC-1271 checks, which the signer authorizes
  for: [what]
- id: signer
  call: "0x4f353ba2beec53f80441d173149498a92067bad7"
  fn: signer()(address)
  is: "0xc7da1b9c96110b7ff3e32186826cf7d0abd94738"
  says: the stored signer of this wallet at the block; the second copy reads the same
  for: [what, evidence-2]
- id: signer-code
  code: "0xc7da1b9c96110b7ff3e32186826cf7d0abd94738"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: rotation
  selector: "0x4f353ba2beec53f80441d173149498a92067bad7"
  fn: scheduleSigner(address)
  says: the wallet re-keys its signer through scheduleSigner and applySigner with a pending eta, and cancelSigner beside them
  for: [action, justification]
- id: no-pending
  call: "0x4f353ba2beec53f80441d173149498a92067bad7"
  fn: pendingSigner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: no signer rotation is pending at the block
  for: [what, evidence-2]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L445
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

A small smart-account wallet (two identical copies in this family) answers ERC-1271 checks against its stored signer, a plain key at the block with no rotation pending.

## Evidence

- The [code](https://etherscan.io/address/0x4f353ba2beec53f80441d173149498a92067bad7#code) carries `signer()`, `scheduleSigner(address)`, `applySigner()`, `cancelSigner()`, `pendingSignerEta()` and `isValidSignature(bytes32,bytes)`.
- `signer()` reads 0xc7da1b9c…4738, a plain key, with `pendingSigner()` zero, on both copies at block 26,590,000 ([the account](https://etherscan.io/address/0x4f353ba2beec53f80441d173149498a92067bad7)).

## Reviewer notes

### Mechanism

The family is two wallets of one 2,477-byte code (family 0x6ed233e6…, copies in use: 0x4f353ba2 and 0x77e32eec): each stores its own signer and answers ERC-1271 with ecrecover compared against it (the sweep's eq_storage; the recovered call sits in one shared helper). Rotation is two-phase with an eta (scheduleSigner by the wallet's owner, applySigner after the delay, cancelSigner to abort), beside a Solady-style ownership handover (requestOwnershipHandover). The owner (0xac40822f…, a 171-byte contract wallet) is the same on both copies. Under EIP-8151 the signer's account taking real code stops the wallet's signatures until the rotation applies; the delay makes scheduling before the migration necessary.

### Checks

- eth_getCode at block 26,590,000: 2,477 bytes on both copies; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- The second copy (0x77e32eec) reads the same signer, pending signer and owner at the block
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0 on both

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- What the 171-byte owner contract is (a factory-deployed proxy), and who holds the signer keys of both copies.
