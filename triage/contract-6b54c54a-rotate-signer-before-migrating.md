---
id: contract-6b54c54a-rotate-signer-before-migrating
format: 2
title: Tiny execute wallets answer 1271 against an owner fixed at initialize
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the owner key's account takes code, and the wallet fixes its owner once with no setter.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x6b54c54a27bd7238c27cfb56beafbd7a90dafdf4"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x6b54c54a27bd7238c27cfb56beafbd7a90dafdf4#code
  proxy_of: "0xb1f708706013c7358d0ff0f288954df7af288ec5"
  copies: 3
  family: "0x775f3f46"
  upgradeable: "no"
  admin: "0x7e5de7d2166fb072a6afd89eaf99c70c2993a88c"
value:
  usd: 4
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Redeploy the wallet with a new owner, or keep the owner key's account a plain key, before any migration.
evidence_level: bytecode
checks:
- id: clone
  bytecode: "0x6b54c54a27bd7238c27cfb56beafbd7a90dafdf4"
  has: 363d3d373d3d3d363d73b1f708706013c7358d0ff0f288954df7af288ec55af43d82803e903d91602b57fd5bf3
  says: the address is an EIP-1167 clone delegating to the family implementation 0xb1f70870…ec5
  for: [what, evidence-1]
- id: ecrecover
  bytecode: "0xb1f708706013c7358d0ff0f288954df7af288ec5"
  has: 60a0016020604051602081039080840390855afa15
  says: the implementation's code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: erc1271
  selector: "0xb1f708706013c7358d0ff0f288954df7af288ec5"
  fn: isValidSignature(bytes32,bytes)
  says: the implementation answers ERC-1271 checks and carries CALL_TYPEHASH, EXECUTE_TYPEHASH, hashCalls and a nonce for signed executions
  for: [what]
- id: owner
  call: "0x6b54c54a27bd7238c27cfb56beafbd7a90dafdf4"
  fn: owner()(address)
  is: "0x7e5de7d2166fb072a6afd89eaf99c70c2993a88c"
  says: this clone's stored owner at the block
  for: [what, evidence-2]
- id: owner-code
  code: "0x7e5de7d2166fb072a6afd89eaf99c70c2993a88c"
  is: empty
  says: the owner's account is a plain key today, so it still signs
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L470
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

A family of three tiny execute wallets (two EIP-1167 clones and the implementation itself, run by one deployer) answers ERC-1271 checks and executes signed call batches against the owner fixed at initialize, with no function to change it.

## Evidence

- The [clone](https://etherscan.io/address/0x6b54c54a27bd7238c27cfb56beafbd7a90dafdf4#code) delegates to 0xb1f70870…ec5, whose code answers `isValidSignature(bytes32,bytes)` and executes signed call batches, with one ecrecover callsite.
- `owner()` reads 0x7e5de7d2…a88c, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0x6b54c54a27bd7238c27cfb56beafbd7a90dafdf4)).

## Reviewer notes

### Mechanism

The family is three wallets of one 6,510-byte implementation (family 0x775f3f46): the two clones 0x4b9aae50 (about $1) and 0x6b54c54a (about $4), and the implementation address itself (0xb1f70870, in use directly, $0, its own owner reading the dead address). Each stores its own owner at initialize (initialize(address), no setter) and answers ERC-1271 with the recovered signer compared against it (the sweep's eq_storage); signed executions verify the owner's EIP-712 batch digest with a per-wallet nonce. Under EIP-8151 an owner's account taking real code stops that wallet's 1271 answers and signed executions with no in-place re-key; the owner can still move the funds out by a signed execution before migrating.

### Checks

- eth_getCode at block 26,590,000: 45 bytes on each clone (EIP-1167 to 0xb1f70870…ec5), 6,510 bytes on the implementation; Sourcify and Blockscout hold no verified source for any of the three
- The first clone's owner reads 0x4bab1e5a…2e30, also a plain key; the implementation's own owner reads 0x000000000000000000000000000000000000dEaD
- value at block 26,590,000: about $4 on this clone, $1 and $0 on the others

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Who holds the three owner keys, and whether the wallets' funds move after the block.
