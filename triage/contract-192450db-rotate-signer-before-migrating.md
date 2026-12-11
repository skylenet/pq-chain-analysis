---
id: contract-192450db-rotate-signer-before-migrating
format: 2
title: CoW order vault's operator stops verifying if its account takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the operator's account takes real code, and the owner re-keys the operator without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x192450dbc2e9a1bc190caea18ccca899d83cb4fb"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x192450dbc2e9a1bc190caea18ccca899d83cb4fb#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x7fb2c7a6e2773155d0e2e8dea472283fc5b86330"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new operator before replacing the operator account's code; the owner can do it at once.
evidence_level: bytecode
checks:
- id: erc1271
  selector: "0x192450dbc2e9a1bc190caea18ccca899d83cb4fb"
  fn: isValidSignature(bytes32,bytes)
  says: the vault implements ERC-1271, answering signature checks over digests, beside the CoW domain separator and relayer constants
  for: [what]
- id: operator-setter
  selector: "0x192450dbc2e9a1bc190caea18ccca899d83cb4fb"
  fn: setOperator(address)
  says: the code has a function that replaces the operator
  for: [action]
- id: operator
  call: "0x192450dbc2e9a1bc190caea18ccca899d83cb4fb"
  fn: operator()(address)
  is: "0x9078a7dedc9c5d0f89ccfa561d13f7de5210226c"
  says: the stored operator at the block
  for: [what, evidence-2]
- id: operator-code
  code: "0x9078a7dedc9c5d0f89ccfa561d13f7de5210226c"
  is: empty
  says: the operator's account is a plain key today, so it still signs
  for: [justification]
- id: guard
  call: "0x192450dbc2e9a1bc190caea18ccca899d83cb4fb"
  data: "0xb3ab15fb0000000000000000000000001111111111111111111111111111111111111111"
  from: "0x7fb2c7a6e2773155d0e2e8dea472283fc5b86330"
  is: "0x"
  says: a read-only simulation of setOperator by the owner succeeds, while a random caller reverts with NotOwner
  for: [action, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L444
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

An unverified USDC trading vault in the CoW Protocol shape answers ERC-1271 signature checks and runs orders through a stored operator, a plain key at the block, re-keyable only by the owner.

## Evidence

- The [code](https://etherscan.io/address/0x192450dbc2e9a1bc190caea18ccca899d83cb4fb#code) carries `isValidSignature(bytes32,bytes)`, `setOperator(address)`, `invalidateOrder`, `approveRelayer`, `VAULT_RELAYER()`, `COW_DOMAIN_SEPARATOR()` and a price oracle with staleness bounds.
- `operator()` reads 0x9078a7de…226c, a plain key, and a simulated setOperator succeeds only from the owner, at block 26,590,000 ([the account](https://etherscan.io/address/0x192450dbc2e9a1bc190caea18ccca899d83cb4fb)).

## Reviewer notes

### Mechanism

The dispatch decodes to an Ownable2Step + Pausable USDC vault (USDC constant, withdrawToken, withdrawETH, rescueERC20, per-token caps in getVaultState) wired to CoW Protocol: VAULT_RELAYER and COW_DOMAIN_SEPARATOR constants, invalidateOrder and filledAmount over order digests, approveRelayer, and an ERC-1271 isValidSignature (ERC1271_MAGIC/INVALID constants). The stored `operator` backs the signature checks the sweep's eq_storage flagged (the recovered-compared-with-stored shape; the exact comparison site is not decoded from the 6 staticcalls). getGuardConfig and staleness bounds suggest an automated quoting guard. Under EIP-8151 the operator's account taking real code stops verification until the owner re-keys.

### Checks

- eth_getCode at block 26,590,000: 15,133 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- getVaultState() reads owner 0x7fb2c7a6…, operator 0x9078a7de…, and cap bounds; USDC() reads the canonical USDC
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which path consumes the recovered signature (the ERC-1271 answers, order invalidation, or withdrawals), and who operates the key.
