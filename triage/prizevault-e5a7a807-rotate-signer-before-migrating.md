---
id: prizevault-e5a7a807-rotate-signer-before-migrating
format: 2
title: Prize vault's signed claims stop verifying if its signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xe5a7a80743abf90011d62e4d3e3cf3fbcdc66d2f"
  name: PrizeVault
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe5a7a80743abf90011d62e4d3e3cf3fbcdc66d2f#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x2689f84287c601828470b94278e54fe75145f5e7"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new signer before replacing the signer account's code; the owner can do it at once.
evidence_level: bytecode
checks:
- id: name
  source: "0xe5a7a80743abf90011d62e4d3e3cf3fbcdc66d2f"
  file: PrizeVault.sol
  line: 43
  has: contract PrizeVault is Ownable, EIP712, ReentrancyGuard
  says: the verified contract names itself PrizeVault
  for: [name]
- id: recover
  source: "0xe5a7a80743abf90011d62e4d3e3cf3fbcdc66d2f"
  file: PrizeVault.sol
  line: 310
  has: isValidSignatureNowCalldata(signer, digest, signature)
  says: a claim needs the signer's EIP-712 ticket over the cycle, opening, prize and caller, verified with Solady's SignatureCheckerLib
  for: [what, evidence-1]
- id: rekey
  source: "0xe5a7a80743abf90011d62e4d3e3cf3fbcdc66d2f"
  file: PrizeVault.sol
  lines: [273, 277]
  has: signer = signer_
  says: the owner alone replaces the signer, refusing the zero address
  for: [action, justification]
- id: signer
  call: "0xe5a7a80743abf90011d62e4d3e3cf3fbcdc66d2f"
  fn: signer()(address)
  is: "0x8405f8d124f4b1692ac19764194572adb8b7eaee"
  says: the stored signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x8405f8d124f4b1692ac19764194572adb8b7eaee"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: owner-code
  code: "0x2689f84287c601828470b94278e54fe75145f5e7"
  is: delegation
  says: the owner is an EIP-7702-delegated account at the block, which still calls directly
  for: [justification, notes]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L458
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

An unverified prize vault (its EIP-712 domain names MintABear PrizeVault) pays claims only against signatures from the stored signer, a plain key at the block, with per-winner reservations and a claim deadline.

## Evidence

- The [verified code](https://etherscan.io/address/0xe5a7a80743abf90011d62e4d3e3cf3fbcdc66d2f#code) reverts InvalidTicket unless the signature verifies against the stored `signer`; only the owner's setSigner re-keys it.
- `signer()` reads 0x8405f8d1…eaee, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0xe5a7a80743abf90011d62e4d3e3cf3fbcdc66d2f)).

## Reviewer notes

### Mechanism

Verified on Blockscout (src/PrizeVault.sol). The vault escrows prize NFTs (onERC721Received, safeTransferFrom, MAX_PRIZES, release) and pays claims (claim with deadline, per-round and per-claim-index ledgers, Overflow guard, paused) authorized by the stored `signer`'s signature (the sweep's eq_storage). It also answers ERC-1271 checks (the marker appears once). setSigner is owner-gated; the owner is an EIP-7702-delegated account, whose direct calls keep working under EIP-8151. Under EIP-8151 the signer's account taking real code stops claims until re-keyed.

### Checks

- Sourcify holds none; Blockscout verified the contract mid-session; the code comment names the signer's key "the worker's" (CQ-23)
- eip712Domain() names "MintABear PrizeVault" 1; paused() reads false
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode; re-judged from verified source the same day when Blockscout verified the contract (task #536, rows 421 to 500).

### Questions

- Who operates the claim-signer key, and whether prizes were claimed after the block.
