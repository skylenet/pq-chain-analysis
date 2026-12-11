---
id: maple-3605cdc6-rotate-signer-before-migrating
format: 2
title: Swap router's signed requests stop verifying if the coin-list key takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the coin-list signer's account takes real code, and the owner re-keys it without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x3605cdc658c20ae1c07e5e9e27ebc32b4a0704c9"
  name: Maple
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x3605cdc658c20ae1c07e5e9e27ebc32b4a0704c9#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x78c7ab5b34d779d1fee5928963ac426eb5a17b1d"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new coinList address before the coin-list key's account moves to code.
evidence_level: source
checks:
- id: name
  source: "0x3605cdc658c20ae1c07e5e9e27ebc32b4a0704c9"
  file: Maple.sol
  line: 20
  has: contract Maple is IMaple, IPreview, Swap
  says: the verified contract names itself Maple, a swap router over the CoinList verification module
  for: [name]
- id: recover
  source: "0x3605cdc658c20ae1c07e5e9e27ebc32b4a0704c9"
  file: Swap.sol
  line: 123
  has: ECDSA.recover(digest, r, vs) == coinList
  says: every swap request needs a signature over the request that recovers to the stored coinList address
  for: [what, evidence-1]
- id: rekey
  source: "0x3605cdc658c20ae1c07e5e9e27ebc32b4a0704c9"
  file: Swap.sol
  lines: [84, 92]
  has: coinList = addr
  says: the owner alone replaces the coin-list address
  for: [action, justification]
- id: coinlist
  call: "0x3605cdc658c20ae1c07e5e9e27ebc32b4a0704c9"
  fn: coinList()(address)
  is: "0x07dda92f3e581073c17bd310880c2e36bb7f5372"
  says: the stored coin-list signer at the block, a plain key
  for: [what, evidence-2]
- id: coinlist-code
  code: "0x07dda92f3e581073c17bd310880c2e36bb7f5372"
  is: empty
  says: the coin-list signer's account is a plain key today, so it still signs
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L437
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

A verified Maple swap router gates every swap behind a CoinList signature over the request (side, token, sender, nonce, expiry, amount) that must recover to the stored coinList address, a plain key at the block.

## Evidence

- The [verified code](https://etherscan.io/address/0x3605cdc658c20ae1c07e5e9e27ebc32b4a0704c9#code) requires `ECDSA.recover(digest, r, vs) == coinList` with an expiry guard; only the owner's setCoinListAddress re-keys it.
- `coinList()` reads 0x07dda92f…5372, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0x3605cdc658c20ae1c07e5e9e27ebc32b4a0704c9)).

## Reviewer notes

### Mechanism

Maple (IMaple, IPreview) composes the CoinList Swap module (EIP712 domain "CoinList" v1): the swap entry verifies a VerifyRequest digest and requires the recovered signer to equal the stored `coinList` (the sweep's eq_storage), then routes the buy or sell with per-sender and contract-side running totals. Payment tokens are owner-allowlisted; pause levels are owner-set. The owner (0x78c7ab5b…, a 171-byte contract wallet) is the only setter. Under EIP-8151 the coin-list account taking real code stops recovery, so swaps fail until re-keyed.

### Checks

- Sourcify full match; paused() reads 0 (unpaused) and owner() reads the setter wallet at the block
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who operates the coin-list signing key (an allowlist service), and whether swaps ran after the block.
