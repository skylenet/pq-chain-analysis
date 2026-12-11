---
id: contract-8fd93633-rotate-signer-before-migrating
format: 2
title: Contract's co-signed calls stop if a stored signer key takes real code
status: candidate
severity: INFORMATIONAL
justification: Breaks only if a signer's account takes real code; the pinned signer cannot be swapped out, so the stop is permanent.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x8fd93633233b7d1a7ee95b1db931960779337054"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x8fd93633233b7d1a7ee95b1db931960779337054#code
  proxy_of:
  copies: 1
  family:
  upgradeable:
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: 'Keep the pinned signer''s account free of contract code: the setter refuses it and the one-shot configuration cannot run again.'
evidence_level: trace
checks:
- id: modules
  bytecode: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  has: 0133e97c97fa96dcae1cf24461bf440e4d1e9a45
  says: the contract's code names the module 0x0133e97c that its signed call delegates to
  for:
  - what
- id: signed-call
  tx: '0x6632b984975e56513d7e48716125139b610b934184feab0b323959f006df180d'
  to: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  ok: true
  says: a signed call 0xbddcbc1e succeeded; its call trace shows two ecrecover results, 0x108070a4 and 0xaec25aa2
  for:
  - what
  - evidence-1
  - notes
- id: signer-set
  logs: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  topic: '0x75a49e957f43d95592091951b766351cc4707650952d75eaeb9ea17c17867bb8'
  topics:
  - '0x000000000000000000000000108070a4c32ac94f31205b23bc5c70239782461c'
  from: 26515143
  to: 26515143
  count: 1
  says: the contract recorded 0x108070a4 as an enabled signer at setup
  for:
  - what
  - evidence-1
- id: signer-a-code
  code: '0x108070a4c32ac94f31205b23bc5c70239782461c'
  is: empty
  says: the first signer's account has no code today
  for:
  - justification
- id: signer-b-code
  code: '0xaec25aa2fc1159317ea7a75f28a731823e3a64fc'
  is: empty
  says: the second signer's account has no code today
  for:
  - justification
- id: no-1271
  bytecode: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  has: 1626ba7e
  absent: true
  says: the contract never names isValidSignature
  for:
  - what
- id: no-1271-module
  bytecode: '0x0133e97c97fa96dcae1cf24461bf440e4d1e9a45'
  has: 1626ba7e
  absent: true
  says: the signing module never names isValidSignature, so the check is ECDSA only
  for:
  - what
  - evidence-1
- id: admin-role
  call: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0x0000000000000000000000000000000000000000000000000000000000000000'
  - '0xf7a915b700114a36b4260ff5395db09d30b8b70b'
  is: true
  says: 0xf7a915b7 holds the default admin role
  for:
  - action
  - evidence-2
- id: set-admin
  call: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  data: '0x5e6d7110000000000000000000000000108070a4c32ac94f31205b23bc5c70239782461c0000000000000000000000000000000000000000000000000000000000000001'
  from: '0xf7a915b700114a36b4260ff5395db09d30b8b70b'
  is: 0x
  says: the admin can call the signer setter 0x5e6d7110
  for:
  - justification
  - action
  - evidence-2
- id: set-other
  call: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  data: '0x5e6d7110000000000000000000000000108070a4c32ac94f31205b23bc5c70239782461c0000000000000000000000000000000000000000000000000000000000000001'
  from: '0x000000000000000000000000000000000000bEEF'
  reverts_with: '0xe2517d3f'
  says: anyone without the role is refused
  for:
  - action
  - evidence-2
- id: co-sign-log
  logs: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  topic: '0x97a030b82e42c147dc6a653e582559de2045218537577a6e4255e094463669ea'
  topics:
  - '0x000000000000000000000000dad0356a6a240acc7b490884598b5bac038af111'
  from: 26531782
  to: 26531782
  min: 1
  says: the co-signed call records a timestamped entry about its subject address; the traced call moved no value
  for:
  - notes
- id: pinned-slot
  storage: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  slot: '0x2dd208e12cf7497f9cd891edc67712ac58ad12a18d4d425a8397af83dd6a7005'
  is: '0x000000000000000000000001aec25aa2fc1159317ea7a75f28a731823e3a64fc'
  says: the fixed slot the signer setter guards on holds the pinned signer 0xaec25aa2 with a flag byte above it
  for:
  - what
  - notes
- id: pinned-disable
  call: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  data: '0x5e6d7110000000000000000000000000aec25aa2fc1159317ea7a75f28a731823e3a64fc0000000000000000000000000000000000000000000000000000000000000000'
  from: '0xf7a915b700114a36b4260ff5395db09d30b8b70b'
  reverts_with: '0x77576900'
  says: the admin's setter refuses to disable the pinned signer with SameSigner
  for:
  - what
  - justification
  - action
  - evidence-3
- id: pinned-enable
  call: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  data: '0x5e6d7110000000000000000000000000aec25aa2fc1159317ea7a75f28a731823e3a64fc0000000000000000000000000000000000000000000000000000000000000001'
  from: '0xf7a915b700114a36b4260ff5395db09d30b8b70b'
  reverts_with: '0x77576900'
  says: the admin's setter refuses to enable the pinned signer with SameSigner
  for:
  - what
  - justification
  - action
- id: swap-other
  call: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  data: '0x5e6d7110000000000000000000000000108070a4c32ac94f31205b23bc5c70239782461c0000000000000000000000000000000000000000000000000000000000000000'
  from: '0xf7a915b700114a36b4260ff5395db09d30b8b70b'
  is: 0x
  says: the admin can disable the other signer, so the swap path is open for it alone
  for:
  - what
  - action
- id: config-call
  tx: '0x3c26d67819247ff8b283871a059598c45240cccf39676535b17efd38f57c6f55'
  to: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  ok: true
  says: the one-shot configuration ran at setup and its calldata names 0xaec25aa2 as its fourth address
  for:
  - evidence-3
  - notes
- id: config-spent
  call: '0x8fd93633233b7d1a7ee95b1db931960779337054'
  data: '0x1a047d3f0000000000000000000000002f0f844c566df08b3042ba99e8b69449b11d2cbe000000000000000000000000000000000022d473030f116ddee9f6b43ac78ba3000000000000000000000000e35141b2881c6a56c0e988a1e8b68abcc69fa5a5000000000000000000000000aec25aa2fc1159317ea7a75f28a731823e3a64fc0000000000000000000000000000000000000000000000000000000000015180000000000000000000000000000000000000000000000000000000000000c4e00000000000000000000000000000000000000000000000000000000000000258'
  from: '0xf7a915b700114a36b4260ff5395db09d30b8b70b'
  reverts_with: '0x11b61b6a'
  says: replaying the original configuration at the block reverts AlreadyConfigured, so nobody can rewrite the pinned signer
  for:
  - what
  - justification
  - action
  - evidence-3
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/cb450684de17c6136eb42531c929481fa893d39e/review/sweeps/post-snapshot-proxy-rows.tsv#L6610
  says: the post-snapshot bytecode sweep found this contract comparing an ecrecover result with a stored address
  for:
  - what
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for:
  - what
sources:
- who: "skylenet:T-01a25c2a-91a3-73fa-85c0-fa914438ea25 (Claude)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This contract runs calls co-signed by two stored signer keys, each recovered with ECDSA and no ERC-1271 path. The path is live: both signer accounts hold no code. If a signer's account takes real code, those calls stop; the admin can swap one signer out, but the pinned one cannot be replaced.

## Evidence

- A [signed call](https://etherscan.io/tx/0x6632b984975e56513d7e48716125139b610b934184feab0b323959f006df180d) recovered signers 0x108070a4 and 0xaec25aa2, both accounts without code.
- The [contract](https://etherscan.io/address/0x8fd93633233b7d1a7ee95b1db931960779337054#code) lets only its admin 0xf7a915b7 call the signer setter; others are refused.
- The [initial configuration](https://etherscan.io/tx/0x3c26d67819247ff8b283871a059598c45240cccf39676535b17efd38f57c6f55) set the pinned signer; replayed it reverts AlreadyConfigured and the setter refuses it both ways.

## Reviewer notes

### Mechanism

The contract's code names unverified modules it delegates to by function (0x0133e97c, 0xd1ee1148, 0x5033b62d, 0xf2999450, 0x5e207ea0, 0xe5ffddd0). In the traced call 0xbddcbc1e (755 calls in the 151,000 blocks before the block) the module 0x0133e97c recovered 0x108070a4 and 0xaec25aa2; call 0xdcf230c9 (70 calls, module 0x5e207ea0) recovered the same two. The traced call moves no value: it emits one event about the subject address (five data words, among them the block timestamp) and writes three storage words, two computed slots and the fixed slot 0x8397...701a, which the signer-set module reads back in a 64-bit time comparison. Setup call 0x5e6d7110 enabled 0x108070a4; the one-shot configuration 0x1a047d3f named 0xaec25aa2 as its fourth address and wrote it, through module 0xe5ffddd0, into the fixed slot 0x2dd2...7005 with a flag byte above the address. The signer setter delegates to module 0xd1ee1148, whose add and remove entry compares the argument with that slot's address and reverts SameSigner (0x77576900) when they are equal, both ways; other addresses pass a count check and toggle. Replaying the configuration at the block reverts AlreadyConfigured (0x11b61b6a) even for the current default admin 0xf7a915b7; the setup sender 0xb6934ff0 renounced the role. Under EIP-8151 a signer whose account has real code is not recovered; an EIP-7702 delegation still recovers.

### Checks

- eth_getCode at block 26,590,000: 22,251 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,590,000: no answer
- Sourcify/Blockscout for 0x8fd93633233b7d1a7ee95b1db931960779337054: not verified
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0
- debug_traceTransaction (callTracer) of 0x6632b984 and 0x4b8b70ef read on an archive node; no check re-runs them.
- prestateTracer diffMode of 0x6632b984: no ETH or token balance change; one event and three storage writes.
- Disassembly of the contract and its eight modules for the pinned slot constant 0x2dd2...7005: six load sites and the configuration module's two write sites; nothing else stores to it.
- Roles at setup: default admin 0xf7a915b7 (a contract, not a Safe); the deployer renounced its roles. The contract holds nothing priced.

### History

- 2026-12-09: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-09: judged from bytecode and two traced calls (task #558, rows 168, 194, 196 and 197).
- 2026-12-10: answered #1146's questions: the pinned signer is refused by the setter both ways (SameSigner), the configuration is one-shot (AlreadyConfigured on replay), and the co-signed call moves no value; it records a timestamped entry the signer-set module reads back.
