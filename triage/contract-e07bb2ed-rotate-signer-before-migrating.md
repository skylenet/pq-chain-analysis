---
id: contract-e07bb2ed-rotate-signer-before-migrating
format: 2
title: Policy contract's settled quotes stop verifying if its signer takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xe07bb2edff68d0fcca90bb173315f25a5c1de22f"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xe07bb2edff68d0fcca90bb173315f25a5c1de22f#code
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
action: Set a new quoteSigner before replacing the signer account's code; the owner can do it at once.
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0xe07bb2edff68d0fcca90bb173315f25a5c1de22f"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: setter
  selector: "0xe07bb2edff68d0fcca90bb173315f25a5c1de22f"
  fn: setQuoteSigner(address)
  says: the code has a function that replaces the quote signer, beside settled(bytes32), a quote lifetime bound and inventory guards
  for: [action]
- id: signer
  call: "0xe07bb2edff68d0fcca90bb173315f25a5c1de22f"
  fn: quoteSigner()(address)
  is: "0x87029f58aa8639a0908504d91ab1e09a219417de"
  says: the stored quote signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x87029f58aa8639a0908504d91ab1e09a219417de"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: guard
  call: "0xe07bb2edff68d0fcca90bb173315f25a5c1de22f"
  data: "0x56ce180a0000000000000000000000001111111111111111111111111111111111111111"
  from: "0x000000000000000000000000000000000000dEaD"
  reverts_with: "0x82b42900"
  says: a simulated setQuoteSigner by a non-owner reverts with Unauthorized
  for: [action, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L472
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

An unverified policy or prepaid-settlement contract records settled quotes (settled(bytes32), a bounded quote lifetime, inventory and quota guards, a treasury) and prices them against signatures from the stored quoteSigner, a plain key at the block.

## Evidence

- The [code](https://etherscan.io/address/0xe07bb2edff68d0fcca90bb173315f25a5c1de22f#code) carries `settle`-shaped state, `quoteSigner()`, `setQuoteSigner(address)`, `QUOTE_TYPE()`, `MAX_QUOTE_LIFETIME()` and one ecrecover callsite.
- `quoteSigner()` reads 0x87029f58…17de, a plain key, and a simulated setQuoteSigner by a non-owner reverts Unauthorized, at block 26,590,000 ([the account](https://etherscan.io/address/0xe07bb2edff68d0fcca90bb173315f25a5c1de22f)).

## Reviewer notes

### Mechanism

The dispatch decodes to a settlement contract over USDT (USDT constant, withdraw(address,uint256), balanceOf checks): quotes of a bounded lifetime are settled once per id (settled, QuoteUsed-style Inactive/InvalidDate guards), priced and inventoried (policyVersion, InventoryInsufficient, QuotaExceeded), with the signature recovered by the ecrecover precompile and compared with the stored `quoteSigner` (the sweep's eq_storage). setQuoteSigner is owner-gated (Unauthorized to others); the owner address itself has no getter in the dispatch. Under EIP-8151 the signer's account taking real code stops settlements until re-keyed.

### Checks

- eth_getCode at block 26,590,000: 8,748 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- paused() reads false; treasury() is configured
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which entry point consumes the settled quotes, and who owns and operates the quote-signer key.
