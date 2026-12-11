---
id: editiondropfactory-94c2724d-rotate-signer-before-migrating
format: 2
title: Drop factory's attestations stop verifying if its attester takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the attester's account takes real code, and the owner re-keys the attester without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x94c2724d7ca77ec3c71701d3f1e826564622a174"
  name: EditionDropFactory
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x94c2724d7ca77ec3c71701d3f1e826564622a174#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x0f94325dcc0e118fb3454bceff6bcd814ad2b58f"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new creatorCoreAttester before replacing the attester account's code; the owner can do it at once.
evidence_level: source
checks:
- id: name
  source: "0x94c2724d7ca77ec3c71701d3f1e826564622a174"
  file: EditionDropFactory.sol
  line: 11
  has: contract EditionDropFactory is CreatorCoreFactoryBase
  says: the verified contract names itself EditionDropFactory
  for: [name]
- id: recover
  source: "0x94c2724d7ca77ec3c71701d3f1e826564622a174"
  file: CreatorCoreFactoryBase.sol
  lines: [182, 194]
  has: ) == creatorCoreAttester
  says: deploying a drop needs an attestation over the creator, implementation and codehashes that recovers to the stored attester
  for: [what, evidence-1]
- id: rekey
  source: "0x94c2724d7ca77ec3c71701d3f1e826564622a174"
  file: CreatorCoreFactoryBase.sol
  lines: [66, 71]
  has: creatorCoreAttester = attester_
  says: the owner sets and replaces the attester with setCreatorCoreAttester
  for: [action, justification]
- id: attester
  call: "0x94c2724d7ca77ec3c71701d3f1e826564622a174"
  fn: creatorCoreAttester()(address)
  is: "0xc8c0e35b7aece482fffc486ffd9a6067593c6d2e"
  says: the stored attester at the block
  for: [what, evidence-2]
- id: attester-code
  code: "0xc8c0e35b7aece482fffc486ffd9a6067593c6d2e"
  is: empty
  says: the attester's account is a plain key today, so it still signs (an earlier read of a 7702 delegation came from a bad node window)
  for: [justification, notes]
- id: no-upgrade
  selector: "0x94c2724d7ca77ec3c71701d3f1e826564622a174"
  fn: upgradeToAndCall(address,bytes)
  absent: true
  says: the code has no upgrade selector, so the deployment is not upgradeable
  for: [upgradeable]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L479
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

A verified drop factory deploys creator editions only against attestations signed by the stored creatorCoreAttester over the creator, implementation and approved codehashes. The attester is an EIP-7702-delegated account at the block, which still recovers under EIP-8151.

## Evidence

- The [verified code](https://etherscan.io/address/0x94c2724d7ca77ec3c71701d3f1e826564622a174#code) requires `_recover(digest, signature) == creatorCoreAttester` with a deadline and approved-codehash checks; only the owner's setter re-keys it.
- `creatorCoreAttester()` reads 0xc8c0e35b…6d2e, a plain key, at block 26,590,000 ([the account](https://etherscan.io/address/0x94c2724d7ca77ec3c71701d3f1e826564622a174)).

## Reviewer notes

### Mechanism

EditionDropFactory (CreatorCoreFactoryBase) provisions creator drop contracts: an off-chain attester signs the deployment parameters (drop owner, creator, token standard, implementation and beacon addresses, implementation and creator codehashes, deadline); the factory checks the codehashes against approved lists, recovers with the ecrecover precompile, and requires the signer to equal the stored `creatorCoreAttester` (the sweep's eq_storage). The owner re-keys the attester with setCreatorCoreAttester. Under EIP-8151 the attester's account taking real code stops attestations until re-keyed.

### Checks

- Sourcify full match; the owner reads a plain-key account and feeRecipient is configured at the block
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who operates the attester key (the platform's deployment service), and whether drops were deployed after the block.
