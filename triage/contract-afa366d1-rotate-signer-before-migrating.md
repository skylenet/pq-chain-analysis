---
id: contract-afa366d1-rotate-signer-before-migrating
format: 2
title: Uninitialized presale stores no signer, so its signed path is closed
status: candidate
severity: INFORMATIONAL
justification: The presale is uninitialized at the block, so no signature is checked and nothing breaks by migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xafa366d1264f2bb93fd490e311e1b148d7286ed3"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xafa366d1264f2bb93fd490e311e1b148d7286ed3#code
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
action:
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0xafa366d1264f2bb93fd490e311e1b148d7286ed3"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: signed-shape
  selector: "0xafa366d1264f2bb93fd490e311e1b148d7286ed3"
  fn: nonces(address)
  says: the code has per-user nonces beside eip712Domain() and signerVersion(), the shape of a signed contribution path
  for: [what]
- id: owner
  call: "0xafa366d1264f2bb93fd490e311e1b148d7286ed3"
  fn: owner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the owner is unset at the block, so the public initialize(address,address,address,address) has not run
  for: [what, evidence-2, justification]
- id: config
  call: "0xafa366d1264f2bb93fd490e311e1b148d7286ed3"
  fn: usdt()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the token address is unset at the block, so contributions cannot run either
  for: [justification, evidence-2]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L426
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

An unverified presale collects token contributions in tiers and carries a signed path: the code recovers a signature with the ecrecover precompile and compares the result with a value it stores.

## Evidence

- The [code](https://etherscan.io/address/0xafa366d1264f2bb93fd490e311e1b148d7286ed3#code) calls the ecrecover precompile and carries `nonces(address)`, `signerVersion()`, `eip712Domain()`, `contributions(address)` and `tiers(uint256)`.
- `owner()`, `usdt()` and `recipient()` read the zero address at block 26,590,000: not initialized ([the account](https://etherscan.io/address/0xafa366d1264f2bb93fd490e311e1b148d7286ed3)).

## Reviewer notes

### Mechanism

The dispatch decodes to an OZ Ownable2Step + Pausable + ReentrancyGuard + Initializable presale: initialize(address,address,address,address), setTiers(uint256[4]), setRecipient(address), pause/unpause, contributions(address), totalRaised(), tiers(uint256), nonces(address), signerVersion() and eip712Domain(). One ecrecover callsite (OZ try-recover) sits on the signed path; the recovered word is masked to an address and compared after the call. At the block the Initializable state is fresh (owner zero, InvalidInitialization present), tiers empty, USDT and recipient unset, so the signed path cannot run. Which storage value the recovered address is compared against, and which initializer argument names the signer, is not decoded from bytecode.

### Checks

- eth_getCode at block 26,590,000: 8,000 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- Four staticcalls in total: three token calls and the ecrecover precompile at code offset 0x177a
- totalRaised() reads 0; tiers(0) reverts; signerVersion() reads an empty string
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode (task #536, rows 421 to 500).

### Questions

- Which storage value the recovered address is compared against, and which initialize argument names the signer (four addresses)?
