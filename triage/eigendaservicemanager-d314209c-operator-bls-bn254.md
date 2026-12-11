---
id: eigendaservicemanager-d314209c-operator-bls-bn254
format: 2
title: "EigenDA service manager trusts BN254 operator signatures quantum can forge"
status: candidate
severity: MEDIUM
justification: "Forged operator keys certify batches no operator stored; a proxy upgrade can replace the check."
category: classical-exposure
pattern: PQ-6
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xd314209ce0ae9adfd7643bb9d8becd62290d826a"
  name: "EigenDAServiceManager"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xd314209ce0ae9adfd7643bb9d8becd62290d826a#code
  proxy_of: "0x736de9fa48733f0bd07ac82e8be8ad7504250042"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x21c86acc996489513f9cba81fdea22f6c283d19b"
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
  source: '0x736de9fa48733f0bd07ac82e8be8ad7504250042'
  file: src/core/EigenDAServiceManager.sol
  line: 115
  has: checkSignatures(
  says: confirmBatch checks the operators' aggregate BLS signature with checkSignatures
  for:
  - what
  - evidence-1
  - notes
- id: gate
  source: '0x736de9fa48733f0bd07ac82e8be8ad7504250042'
  file: src/core/EigenDAServiceManager.sol
  line: 87
  has: 'onlyBatchConfirmer'
  says: only the address the owner names may submit; the modifier runs before the signature check
  for:
  - notes
- id: record
  source: '0x736de9fa48733f0bd07ac82e8be8ad7504250042'
  file: src/core/EigenDAServiceManager.sol
  line: 136
  has: batchIdToBatchMetadataHash[batchIdMemory] =
  says: after the check, it records the result
  for:
  - what
  - evidence-1
  - notes
- id: pairing
  source: '0x736de9fa48733f0bd07ac82e8be8ad7504250042'
  file: lib/eigenlayer-middleware/src/libraries/BN254.sol
  line: 218
  has: staticcall(sub(gas(), 2000), 8
  says: the check ends in the BN254 pairing precompile (address 8)
  for:
  - what
  - evidence-2
  - justification
- id: owner
  call: '0xd314209ce0ae9adfd7643bb9d8becd62290d826a'
  fn: owner()(address)
  is: '0x002721b4790d97dc140a049936aa710152ba92d5'
  says: the contract owner
  for:
  - notes
- id: rc
  call: '0xd314209ce0ae9adfd7643bb9d8becd62290d826a'
  fn: registryCoordinator()(address)
  is: '0x964d17902e950281eaed56e162fad05510a5e4b6'
  says: the operators' BLS keys and stakes come from this RegistryCoordinator
  for:
  - notes
- id: unpaused
  call: '0xd314209ce0ae9adfd7643bb9d8becd62290d826a'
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

This EigenDA service manager records a data-availability batch as signed by its operators after checking their aggregate BLS signature on BN254 with a pairing. Operator BLS public keys are on chain, so a quantum attacker derives the secret keys and certifies data that rollups read as stored.

## Evidence

- [confirmBatch](https://etherscan.io/address/0x736de9fa48733f0bd07ac82e8be8ad7504250042#code) calls checkSignatures and then stores the result.
- [BN254.pairing](https://etherscan.io/address/0x736de9fa48733f0bd07ac82e8be8ad7504250042#code) ends the check in the pairing precompile (address 8).

## Reviewer notes

### Mechanism

confirmBatch (src/core/EigenDAServiceManager.sol line 84) checks the aggregate signature with checkSignatures (line 115), requires each quorum's signed stake to meet its threshold, then stores the result (line 136). The operator keys and stakes come from the RegistryCoordinator and BLSApkRegistry of this AVS. Only an address the owner names may call confirmBatch (onlyBatchConfirmer); that caller's ECDSA key is also recoverable by a quantum attacker.

### Checks

- Path state: Not paused, so open to its confirmer; its last use was not read.
- Owner: a Safe 0x002721b4; the implementation sits behind a proxy whose admin (header) can upgrade it.
- What reads these records on Ethereum was not traced; the rating rests on this contract alone.
- eth_getCode at block 26,590,000: 2,151 bytes
- EIP-1967 implementation slot at block 26,590,000: 0x736de9fa48733f0bd07ac82e8be8ad7504250042
- EIP-1967 admin slot at block 26,590,000: 0x21c86acc996489513f9cba81fdea22f6c283d19b
- Sourcify/Blockscout for 0xd314209ce0ae9adfd7643bb9d8becd62290d826a: not verified
- Sourcify/Blockscout for 0x736de9fa48733f0bd07ac82e8be8ad7504250042: verified, name EigenDAServiceManager
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### Questions

- Does any contract on Ethereum act on these records (pay, release, finalize), which would raise the rating?

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26590000.
