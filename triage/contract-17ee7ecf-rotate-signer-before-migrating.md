---
id: contract-17ee7ecf-rotate-signer-before-migrating
format: 2
title: Session-key modules verify against keys whose accounts must stay plain
status: candidate
severity: INFORMATIONAL
justification: Five live sessions verify against their stored session keys, and each module can re-key by reinstalling the session.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x17ee7ecf95172b882aca90d4a0c9ab95e0fa8e97"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x3c35c20cd5c03dcbca1d0527164205288ca70b93#code
  proxy_of: "0x3c35c20cd5c03dcbca1d0527164205288ca70b93"
  copies: 5
  family: "0x7aede64c"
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
action: Reinstall each session with a key whose account stays a plain key before any session key's account migrates.
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0x3c35c20cd5c03dcbca1d0527164205288ca70b93"
  has: 60019060a0016020604051602081039080840390855afa15
  says: the implementation's code calls the ecrecover precompile in the OZ try-recover layout
  for: [what, evidence-1]
- id: module-shape
  selector: "0x3c35c20cd5c03dcbca1d0527164205288ca70b93"
  fn: validateUserOp((address,uint256,bytes,bytes,bytes32,uint256,bytes32,bytes,bytes),bytes32)
  says: the implementation is an ERC-4337 session-key module (ERC-7579 module types, isValidSignatureWithSender, onInstall/onUninstall)
  for: [what]
- id: session
  call: "0x17ee7ecf95172b882aca90d4a0c9ab95e0fa8e97"
  fn: isInSession()(bool)
  is: true
  says: this instance's session is live at the block, with validFrom in the past and no expiry
  for: [what, evidence-2]
- id: session-code
  code: "0x7b43417c3242a383d7e0260ec18678b6e2624032"
  is: empty
  says: this instance's session key is a plain key today, as are the other four instances' keys
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L483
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

A family of five session-key module instances (EIP-1167 clones of an ERC-4337/ERC-7579 session module) each stores one live session: a subject key, a start time and no expiry, with user operations and signature checks recovered against it. The session keys are plain keys at the block.

## Evidence

- The [implementation](https://etherscan.io/address/0x3c35c20cd5c03dcbca1d0527164205288ca70b93#code) (4,633 bytes, shared by the five clones) carries `validateUserOp`, `isValidSignatureWithSender`, `getSession`, `subject()` and an ecrecover callsite.
- This instance reads `isInSession()` true with its subject 0x7b43417c…4032, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0x17ee7ecf95172b882aca90d4a0c9ab95e0fa8e97)).

## Reviewer notes

### Mechanism

The family is five EIP-1167 clones of one 4,633-byte session module (ERC-7579 module types, onInstall/onUninstall): each clone holds one session (subject, validFrom, validUntil) in its own storage, and its validateUserOp and isValidSignatureWithSender recover the caller's signature and require the signer to equal the stored subject within the window (the sweep's eq_storage). The five subjects (0x7b43417c…, 0x4a5f77dd…, 0x4a1c87d9…, 0xee4984f1…, 0x2ed87a88…) are all plain keys at the block. Under EIP-8151 a session key's account with real code fails the recovery; the smart account that installed the module can re-install it with a new key.

### Checks

- eth_getCode at block 26,590,000: 45 bytes on each clone (EIP-1167 to 0x3c35c20c…0b93), 4,633 bytes on the implementation; Sourcify and Blockscout hold no verified source
- All five subjects read plain-key accounts (0 code) at the block
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0 on each

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which smart accounts installed these five sessions, and what the sessions authorize.
