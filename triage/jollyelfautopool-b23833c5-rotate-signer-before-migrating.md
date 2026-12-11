---
id: jollyelfautopool-b23833c5-rotate-signer-before-migrating
format: 2
title: Prize campaign's award signatures stop verifying if its signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer, voiding old signatures.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xb23833c54f1d0a5828c9f7e3fb8236fa1f0bc9fe"
  name: JollyElfAutoPool
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xb23833c54f1d0a5828c9f7e3fb8236fa1f0bc9fe#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xe2e0c0d6082beb1c5188dcf193d622d6d6c22992"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new awardSigner before replacing the signer account's code; the owner can do it at once.
evidence_level: source
checks:
- id: name
  source: "0xb23833c54f1d0a5828c9f7e3fb8236fa1f0bc9fe"
  file: JollyElfAutoPool.sol
  line: 20
  has: contract JollyElfAutoPool is Ownable2Step, ReentrancyGuard, EIP712, IERC721Receiver, IERC1155Receiver
  says: the verified contract names itself JollyElfAutoPool
  for: [name]
- id: recover
  source: "0xb23833c54f1d0a5828c9f7e3fb8236fa1f0bc9fe"
  file: JollyElfAutoPool.sol
  lines: [419, 420]
  has: isValidSignatureNow(awardSigner
  says: prize claims need a signature over the award digest that verifies against the stored awardSigner, token prizes beside native ones
  for: [what, evidence-1]
- id: rekey
  source: "0xb23833c54f1d0a5828c9f7e3fb8236fa1f0bc9fe"
  file: JollyElfAutoPool.sol
  lines: [123, 127]
  has: awardSigner = next
  says: the owner replaces the signer and bumps the signer epoch, invalidating every outstanding signature
  for: [action, justification]
- id: signer
  call: "0xb23833c54f1d0a5828c9f7e3fb8236fa1f0bc9fe"
  fn: awardSigner()(address)
  is: "0x08211a4534554bb9b4a97289f6386ef2be50f131"
  says: the stored award signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x08211a4534554bb9b4a97289f6386ef2be50f131"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L450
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

A verified prize campaign pays native and token prizes only against signatures from the stored awardSigner, a plain key at the block.

## Evidence

- The [verified code](https://etherscan.io/address/0xb23833c54f1d0a5828c9f7e3fb8236fa1f0bc9fe#code) verifies claims with `SignatureChecker.isValidSignatureNow(awardSigner, …)` and only the owner's setAwardSigner re-keys, bumping signerEpoch.
- `awardSigner()` reads 0x08211a45…f131, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0xb23833c54f1d0a5828c9f7e3fb8236fa1f0bc9fe)).

## Reviewer notes

### Mechanism

JollyElfAutoPool runs an admission campaign with pacing and inventory: winners are attested off-chain by the awardSigner (ROTATED_AWARD_TYPEHASH and ROTATED_TOKEN_AWARD_TYPEHASH include the signerEpoch), and a claim redirects the prize with the winner's own signature (line 398) or claims directly with the signer's. Zero suspends redemption. The owner (a plain key at the block) is the only setter. Under EIP-8151 the award signer's account taking real code stops claims until re-keyed.

### Checks

- Sourcify full match; signerEpoch() reads 0 (no rotation yet) and campaign window constants are set
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who operates the award-signer key, and whether claims ran after the block.
