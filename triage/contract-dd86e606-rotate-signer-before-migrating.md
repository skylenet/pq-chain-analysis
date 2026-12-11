---
id: contract-dd86e606-rotate-signer-before-migrating
format: 2
title: Launch minter's signed mints are closed while the deployment is uninitialized
status: candidate
severity: INFORMATIONAL
justification: The owner and signer are unset at the block, so no signature is checked and nothing breaks by migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xdd86e6060aa8e5f05fa7c1ae81bd7cd23fa8a0fb"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xdd86e6060aa8e5f05fa7c1ae81bd7cd23fa8a0fb#code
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
- id: erc1271
  selector: "0xdd86e6060aa8e5f05fa7c1ae81bd7cd23fa8a0fb"
  fn: mint(address,uint256)
  says: the code mints against a stored signer (launcher(), setMultiSig, positionManagerOf, recoverETH), set at initialize(address,address)
  for: [what]
- id: unset
  call: "0xdd86e6060aa8e5f05fa7c1ae81bd7cd23fa8a0fb"
  fn: signer()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the signer is unset at the block, as is the owner, so initialize has not run
  for: [what, evidence-2, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L477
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

An unverified launch minter (mint, a launcher role, a multiSig and a position manager per launch, recoverETH) stores a signer that authorizes its mints, set once at initialize(address,address).

## Evidence

- The [code](https://etherscan.io/address/0xdd86e6060aa8e5f05fa7c1ae81bd7cd23fa8a0fb#code) carries `mint(address,uint256)`, `launcher()`, `setMultiSig(address)`, `positionManagerOf(address)`, `recoverETH(address,uint256)` and `initialize(address,address)`.
- `signer()` and `owner()` read the zero address at block 26,590,000 ([the account](https://etherscan.io/address/0xdd86e6060aa8e5f05fa7c1ae81bd7cd23fa8a0fb)).

## Reviewer notes

### Mechanism

The dispatch decodes to a launch minter wired to a position manager per launch: the stored `signer` backs the signed mint path the sweep's eq_storage flagged (the recovered-compared-with-stored shape; the ecrecover callsite sits in a helper), with a multiSig and launcher roles beside it and a paused flag. At the block the deployment is uninitialized. Under EIP-8151 the signer's account taking real code stops mints until the multiSig or launcher re-keys.

### Checks

- eth_getCode at block 26,590,000: 5,858 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- paused() reads false; value 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which function consumes the signature, and who will initialize the minter.
