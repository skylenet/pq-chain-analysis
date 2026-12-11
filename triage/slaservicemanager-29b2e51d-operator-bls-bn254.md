---
id: slaservicemanager-29b2e51d-operator-bls-bn254
format: 2
title: "Sla service manager trusts BN254 operator signatures quantum can forge"
status: candidate
severity: LOW
justification: "Forged operator keys change only this contract's records; a proxy upgrade can replace the check."
category: classical-exposure
pattern: PQ-6
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x29b2e51d2bf840116797f8a27e40c05ae3e244d9"
  name: "SlaServiceManager"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x29b2e51d2bf840116797f8a27e40c05ae3e244d9#code
  proxy_of: "0x9ad0dd358b8ec3edd8a13efd7c1c40f4e04627d6"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x58e229d4d6767c0d61a4e7f2779c026b95ff9497"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Upgrade the check to a post-quantum aggregate signature and have operators register post-quantum keys."
evidence_level: source
checks:
- id: call
  source: '0x9ad0dd358b8ec3edd8a13efd7c1c40f4e04627d6'
  file: src/TaskManager.sol
  line: 180
  has: checkSignatures(
  says: _respondToTask checks the operators' aggregate BLS signature with checkSignatures
  for:
  - what
  - evidence-1
  - notes
- id: gate
  source: '0x9ad0dd358b8ec3edd8a13efd7c1c40f4e04627d6'
  file: src/TaskManager.sol
  line: 160
  has: 'onlyAggregator'
  says: only the address the owner names may submit; the modifier runs before the signature check
  for:
  - notes
- id: record
  source: '0x9ad0dd358b8ec3edd8a13efd7c1c40f4e04627d6'
  file: src/TaskManager.sol
  line: 191
  has: allTaskResponses[taskResponse.referenceTaskIndex] = keccak25
  says: after the check, it records the result
  for:
  - what
  - evidence-1
  - notes
- id: pairing
  source: '0x9ad0dd358b8ec3edd8a13efd7c1c40f4e04627d6'
  file: lib/eigenlayer-middleware/src/libraries/BN254.sol
  line: 218
  has: staticcall(sub(gas(), 2000), 8
  says: the check ends in the BN254 pairing precompile (address 8)
  for:
  - what
  - evidence-2
  - justification
- id: owner
  call: '0x29b2e51d2bf840116797f8a27e40c05ae3e244d9'
  fn: owner()(address)
  is: '0x342874aab3c9d52fef3d57b68393b829d9004214'
  says: the contract owner
  for:
  - notes
- id: rc
  call: '0x29b2e51d2bf840116797f8a27e40c05ae3e244d9'
  fn: registryCoordinator()(address)
  is: '0xb484ad13624c3f0db0d4cbf1aac8b6203ba6cc89'
  says: the operators' BLS keys and stakes come from this RegistryCoordinator
  for:
  - notes
- id: unpaused
  call: '0x29b2e51d2bf840116797f8a27e40c05ae3e244d9'
  data: '0x5c975abb'
  is: '0x0000000000000000000000000000000000000000000000000000000000000000'
  says: 'paused() reads 0: the signed path is not paused'
  for:
  - notes
sources:
- who: "parithosh:01a257b2-5f1e"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This Sla service manager records a task response as signed by its operators after checking their aggregate BLS signature on BN254 with a pairing. Operator BLS public keys are on chain, so a quantum attacker derives the secret keys and records any task response as signed.

## Evidence

- [_respondToTask](https://etherscan.io/address/0x9ad0dd358b8ec3edd8a13efd7c1c40f4e04627d6#code) calls checkSignatures and then stores the result.
- [BN254.pairing](https://etherscan.io/address/0x9ad0dd358b8ec3edd8a13efd7c1c40f4e04627d6#code) ends the check in the pairing precompile (address 8).

## Reviewer notes

### Mechanism

_respondToTask (src/TaskManager.sol line 156) checks the aggregate signature with checkSignatures (line 180), requires each quorum's signed stake to meet its threshold, then stores the result (line 191). The operator keys and stakes come from the RegistryCoordinator and BLSApkRegistry of this AVS. Only an address the owner names may call _respondToTask (onlyAggregator); that caller's ECDSA key is also recoverable by a quantum attacker.

### Checks

- Path state: Not paused, so open to its confirmer; its last use was not read.
- Owner: an account 0x342874aa; the implementation sits behind a proxy whose admin (header) can upgrade it.
- What reads these records on Ethereum was not traced; the rating rests on this contract alone.
- eth_getCode at block 26,590,000: 1,855 bytes
- EIP-1967 implementation slot at block 26,590,000: 0x9ad0dd358b8ec3edd8a13efd7c1c40f4e04627d6
- EIP-1967 admin slot at block 26,590,000: 0x58e229d4d6767c0d61a4e7f2779c026b95ff9497
- Sourcify/Blockscout for 0x29b2e51d2bf840116797f8a27e40c05ae3e244d9: verified, name TransparentUpgradeableProxy
- Sourcify/Blockscout for 0x9ad0dd358b8ec3edd8a13efd7c1c40f4e04627d6: verified, name SlaServiceManager
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### Questions

- Does any contract on Ethereum act on these records (pay, release, finalize), which would raise the rating?

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26590000.
