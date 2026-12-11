---
id: contract-c0248a56-rotate-signer-before-migrating
format: 2
title: Payment contract's quote signatures stop verifying if its signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes code, and the owner re-keys it, keeping old quotes valid for a window.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xc0248a56411938f22c150b06bb8744d9278d7751"
  name: BoltUtilSplitRouter
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc0248a56411938f22c150b06bb8744d9278d7751#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xc381ab6549a97475e8a4086bc8725c7f21c9d833"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new quoteSigner before replacing the signer account's code; the owner can do it at once.
evidence_level: bytecode
checks:
- id: name
  source: "0xc0248a56411938f22c150b06bb8744d9278d7751"
  file: BoltUtilSplitRouter.sol
  line: 19
  has: contract BoltUtilSplitRouter is ReentrancyGuard, Ownable2Step
  says: the verified contract names itself BoltUtilSplitRouter
  for: [name]
- id: recover
  source: "0xc0248a56411938f22c150b06bb8744d9278d7751"
  file: BoltUtilSplitRouter.sol
  line: 87
  has: isQuoteSigner(ECDSA.recover(digest, signature))
  says: paying an invoice needs a signature recovering to the current or grace-window quote signer
  for: [what, evidence-1]
- id: rekey
  source: "0xc0248a56411938f22c150b06bb8744d9278d7751"
  file: BoltUtilSplitRouter.sol
  lines: [56, 64]
  has: quoteSigner = next
  says: the owner rotates the signer with a grace window of at most one day for old invoices, or revokes the old key at once
  for: [action, justification]
- id: signer
  call: "0xc0248a56411938f22c150b06bb8744d9278d7751"
  fn: quoteSigner()(address)
  is: "0xab0d2cb23e680dcd0290d132ba7385ad15de607e"
  says: the stored quote signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0xab0d2cb23e680dcd0290d132ba7385ad15de607e"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: chain-guard
  call: "0xc0248a56411938f22c150b06bb8744d9278d7751"
  fn: expectedChainId()(uint256)
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: the quotes are bound to mainnet's chain id
  for: [what]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L453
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

An unverified payment contract records payments (paid(bytes32)) against quotes signed by the stored quoteSigner, a plain key at the block, with a previous-signer grace window for rotation.

## Evidence

- The [verified code](https://etherscan.io/address/0xc0248a56411938f22c150b06bb8744d9278d7751#code) reverts "signature" unless the recovered signer passes isQuoteSigner, which honors the previous signer for a grace window.
- `quoteSigner()` reads 0xab0d2cb2…607e, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0xc0248a56411938f22c150b06bb8744d9278d7751)).

## Reviewer notes

### Mechanism

Verified on Blockscout (BoltUtilSplitRouter.sol, 46 lines). The contract prices and records payments in allowed tokens (setToken, allowedToken, balanceOf, transferFrom) against a typed domain (DOMAIN, expectedChainId 1), with the quote signer's signature recovered and compared against the stored `quoteSigner` (the sweep's eq_storage) — the previous-signer window keeps old quotes valid briefly after a rotation. The owner (a plain key) re-keys. Under EIP-8151 the quote signer's account taking real code stops quotes until re-keyed.

### Checks

- Sourcify holds none; Blockscout verified the contract mid-session (BoltUtilSplitRouter.sol)
- previousQuoteSigner() reads zero and previousSignerValidUntil() reads zero (no rotation has run); paused() false
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode; re-judged from verified source the same day when Blockscout verified the contract (task #536, rows 421 to 500).

### Questions

- Who operates the quote-signer key, and which entry point takes the signed quote.
