---
id: paradedrop-7942b7e4-rotate-signer-before-migrating
format: 2
title: NFT drop's signed allowlist stops verifying if a stage's signer takes code
status: candidate
severity: INFORMATIONAL
justification: No stage has a signer at the block, and the owner re-keys stages by updateMintSchedule before any migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x7942b7e4425fd1089491c04ebfef283eebcb1af2"
  name: ParadeDrop
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x7942b7e4425fd1089491c04ebfef283eebcb1af2#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x44c8621d766c91b5534863764f023cf51a6f057a"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Configure stage signers whose accounts stay plain keys, or re-key the stage before the signer's account takes code.
evidence_level: source
checks:
- id: name
  source: "0x7942b7e4425fd1089491c04ebfef283eebcb1af2"
  file: ParadeDrop.sol
  line: 21
  has: contract ParadeDrop is ERC721A, ERC2981, Ownable2Step, ReentrancyGuard, EIP712
  says: the verified contract names itself ParadeDrop
  for: [name]
- id: recover
  source: "0x7942b7e4425fd1089491c04ebfef283eebcb1af2"
  file: ParadeDrop.sol
  line: 356
  has: ECDSA.recover(digest, signature) != stage.signer
  says: a signed allowlist mint must recover to the signer stored for its stage
  for: [what, evidence-1]
- id: unset-guard
  source: "0x7942b7e4425fd1089491c04ebfef283eebcb1af2"
  file: ParadeDrop.sol
  line: 345
  has: stage.signer == address(0)
  says: a stage with no signer reverts before any signature is checked
  for: [what, justification]
- id: rekey
  source: "0x7942b7e4425fd1089491c04ebfef283eebcb1af2"
  file: ParadeDrop.sol
  line: 374
  has: function updateMintSchedule(MintScheduleConfig calldata config) external onlyOwner
  says: the owner alone sets and replaces every stage's signer
  for: [action, justification]
- id: stages
  call: "0x7942b7e4425fd1089491c04ebfef283eebcb1af2"
  fn: allowlistStageCount()(uint256)
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: no allowlist stage exists at the block
  for: [what, evidence-2, justification]
- id: team-drop
  call: "0x7942b7e4425fd1089491c04ebfef283eebcb1af2"
  data: "0x0c8d83dd"
  is: "0x0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  says: the team-reserved drop is open but its stored signer is the zero address at the block
  for: [what, evidence-2, justification]
- id: owner-code
  code: "0x44c8621d766c91b5534863764f023cf51a6f057a"
  is: empty
  says: the owner's account is a plain key today, so it can still re-key
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L425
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

A verified NFT drop recovers signed allowlist mints and compares against the signer stored for the stage. At the block no stage exists and the team drop's signer is unset, so no signature is checked and nothing breaks by migration.

## Evidence

- The [verified code](https://etherscan.io/address/0x7942b7e4425fd1089491c04ebfef283eebcb1af2#code) reverts when a stage's signer is unset and otherwise requires `ECDSA.recover` to match it; only the owner's updateMintSchedule sets signers.
- `allowlistStageCount()` reads 0 and the team drop reads with a zero signer at block 26,590,000 ([the account](https://etherscan.io/address/0x7942b7e4425fd1089491c04ebfef283eebcb1af2)).

## Reviewer notes

### Mechanism

ParadeDrop sells an ERC-721A collection through a public drop, merkle allowlists, signed allowlist stages (mintSignedAllowlist) and a signed team-reserved drop. The signed paths verify an EIP-712 digest over the minter, stage epoch, quantity, allowance, deadline and nonce, and require the recovered address to equal the stage's stored signer (the sweep's eq_storage). Stage epochs let the owner invalidate old signatures by re-keying. The owner (0x44c8621d…, a plain key at the block) is the only setter. Under EIP-8151 a stage signer whose account takes real code stops verifying; mints through that stage fail until the owner re-keys the schedule.

### Checks

- Sourcify full match; the parallel signed path at line 318 (allowlist mints) has the same shape
- teamReservedDrop() raw return at the block: fields read 0,0,0,0,true,0,0 — open window, zero merkle root, zero signer
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Does any later transaction set a stage signer, and who holds the owner key (a plain key at the block)?
