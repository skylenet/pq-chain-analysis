---
id: cryptrippoolv6-7df3a77b-rotate-signer-before-migrating
format: 2
title: NFT pool's deposit quotes stop verifying if the quote signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x7df3a77b13f8e913c10b45d753d46734dce67247"
  name: CryptRipPoolV6
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x7df3a77b13f8e913c10b45d753d46734dce67247#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x3303c4350259c2b8f3c560b2ec70ad3ed87a5e72"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new quoteSigner before replacing the signer account's code; the owner can do it at once.
evidence_level: source
checks:
- id: name
  source: "0x7df3a77b13f8e913c10b45d753d46734dce67247"
  file: CryptRipPoolV6.sol
  line: 17
  has: contract CryptRipPoolV6 is IERC721Receiver, ReentrancyGuard, EIP712, VRFV2PlusWrapperConsumerBase
  says: the verified contract names itself CryptRipPoolV6
  for: [name]
- id: recover
  source: "0x7df3a77b13f8e913c10b45d753d46734dce67247"
  file: CryptRipPoolV6.sol
  line: 141
  has: ECDSA.recover(digest, signature) != quoteSigner
  says: depositing NFTs needs a quote signature over the items, deadline and nonce recovering to the stored quoteSigner
  for: [what, evidence-1]
- id: rekey
  source: "0x7df3a77b13f8e913c10b45d753d46734dce67247"
  file: CryptRipPoolV6.sol
  lines: [131, 135]
  has: quoteSigner = next
  says: the owner alone replaces the quote signer
  for: [action, justification]
- id: signer
  call: "0x7df3a77b13f8e913c10b45d753d46734dce67247"
  fn: quoteSigner()(address)
  is: "0x0aaecb86850103fd655765f80bf5e815e19fcd5d"
  says: the stored quote signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x0aaecb86850103fd655765f80bf5e815e19fcd5d"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: owner-code
  code: "0x3303c4350259c2b8f3c560b2ec70ad3ed87a5e72"
  is: delegation
  says: the owner is an EIP-7702-delegated account at the block, which still recovers and still calls
  for: [justification, notes]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L435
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

A verified NFT pool takes collateral only through signed quotes: each deposit batch needs a signature over the items, deadline and per-user nonce that must recover to the stored quoteSigner, a plain key at the block.

## Evidence

- The [verified code](https://etherscan.io/address/0x7df3a77b13f8e913c10b45d753d46734dce67247#code) reverts InvalidQuote unless `ECDSA.recover` equals `quoteSigner`; only the owner's setQuoteSigner re-keys it.
- `quoteSigner()` reads 0x0aaecb86…cd5d, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0x7df3a77b13f8e913c10b45d753d46734dce67247)).

## Reviewer notes

### Mechanism

CryptRipPoolV6 pools NFT collateral with a Chainlink VRF wrapper, a treasury and valuation caps: batchDepositNFTs verifies an EIP-712 quote (DEPOSIT_TYPEHASH over caller, items hash, deadline, nonce; MAX_QUOTE_LIFETIME bounds the deadline) and requires the recovered signer to equal the stored `quoteSigner` (the sweep's eq_storage). ownerBatchSeed bypasses the quote for the owner's seeded items. The owner is an EIP-7702-delegated account at the block; setQuoteSigner checks msg.sender, which a delegated account still satisfies. Under EIP-8151 the quote signer's account taking real code blocks deposits until re-keyed.

### Checks

- Sourcify full match; minimumValuationWei() reads 100,000,000,000,000 wei at the block
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who operates the quote-signer key, and whether deposits ran after the block.
