---
id: snpbridgereleasevault-02e60f97-validator-seals
format: 2
title: SNP release vault pays deposits on headers sealed by 3 of 4 fixed ECDSA keys
status: candidate
severity: HIGH
justification: Three forged validator keys seal a header proving fake deposits; the keys are fixed in code, with no upgrade or admin.
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27"
  name: "SNPBridgeReleaseVault"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27#code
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
impact: funds-loss
action: Tell depositors to claim their SNPAD now, and deploy a vault that checks post-quantum seals for new deposits.
evidence_level: source
checks:
- id: seal
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/BridgeProofVerifier.sol
  line: 221
  has: address signer = ecrecover(digest, v, r, s);
  says: each header seal is recovered with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: bit
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/BridgeProofVerifier.sol
  lines:
  - 231
  - 236
  has: if (signer == V0) return 1;
  says: a recovered signer must be one of V0 to V3, else the call reverts
  for:
  - what
  - evidence-1
- id: imm
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/BridgeProofVerifier.sol
  lines:
  - 56
  - 59
  has: address public immutable V0;
  says: the four validators are immutables fixed at deployment
  for:
  - what
  - evidence-1
  - justification
- id: quorumsrc
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/BridgeProofVerifier.sol
  line: 210
  has: if (seals.length < QUORUM) revert InsufficientSeals(seals.length);
  says: a header needs at least QUORUM distinct validator seals
  for:
  - what
  - evidence-1
- id: quorum
  call: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  fn: QUORUM()(uint256)
  is: '3'
  says: three of the four validators must seal
  for:
  - what
  - evidence-1
- id: verify
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/BridgeProofVerifier.sol
  line: 136
  has: _checkSeals(keccak256(signingHeader), seals);
  says: every header proof goes through the seal check
  for:
  - what
  - evidence-2
- id: noupgrade
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/SNPBridgeReleaseVault.sol
  line: 27
  has: no upgrade
  says: the vault has no pause, no drain and no upgrade
  for:
  - evidence-3
  - justification
- id: fresh
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/SNPBridgeReleaseVault.sol
  line: 449
  has: _provenRoot(p);
  says: claim needs a sealed header
  for:
  - what
  - evidence-2
- id: cached
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/SNPBridgeReleaseVault.sol
  line: 458
  has: _requireValidRoot(root);
  says: claimCached needs a root cached earlier from a sealed header
  for:
  - notes
- id: classic
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/SNPBridgeReleaseVault.sol
  line: 467
  has: _verifyHeader(p.signingHeader, p.seals);
  says: claimClassic needs a sealed header
  for:
  - what
  - evidence-2
- id: reserve
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/SNPBridgeReleaseVault.sol
  line: 555
  has: _provenTotalDeposited(p);
  says: withdrawReserve needs a sealed header too
  for:
  - notes
- id: surplus
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/SNPBridgeReleaseVault.sol
  line: 559
  has: 'uint256 reserve = balance > owed ? balance - owed : 0;'
  says: the company may only take SNPAD above what is owed to depositors
  for:
  - notes
- id: rescue
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/SNPBridgeReleaseVault.sol
  line: 626
  has: if (token == address(SNPAD)) revert CannotRescueSnpad();
  says: rescue cannot move SNPAD
  for:
  - evidence-3
  - notes
- id: todep
  source: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  file: contracts/eth/SNPBridgeReleaseVault.sol
  line: 445
  has: 100% to `d.depositor`
  says: claims pay the depositor
  for:
  - what
  - evidence-2
  - justification
- id: bal
  call: '0x772358ef6ed3e18bde1263f7d229601c5fa81875'
  fn: balanceOf(address)(uint256)
  args:
  - '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  is: '35650350914038840156242'
  says: the vault holds about 35,650 SNPAD (18 decimals)
  for:
  - what
  - evidence-2
  - whose
- id: v0
  call: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  fn: V0()(address)
  is: '0xae50f12be86692743c6bcca33dc9805e9d50d452'
  says: validator V0
  for:
  - notes
- id: v1
  call: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  fn: V1()(address)
  is: '0xd36be45f9b8dad634e5c665539e492e4339c8788'
  says: validator V1
  for:
  - notes
- id: v2
  call: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  fn: V2()(address)
  is: '0xe9029b670601435ea0d35367f800aadc8623c800'
  says: validator V2
  for:
  - notes
- id: v3
  call: '0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27'
  fn: V3()(address)
  is: '0xef3a7614f2a57aed7ab71148e53022bd64f96bff'
  says: validator V3
  for:
  - notes
sources:
- who: "parithosh:01a257ba-645f"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This vault holds SNPAD and pays a deposit made on the SNP chain once the deposit is proven against an SNP block header sealed by 3 of its 4 validators with ECDSA. A quantum attacker with three validator keys can seal a header proving deposits of its own and claim all the vault holds.

## Evidence

- [_checkSeals](https://etherscan.io/address/0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27#code) recovers each seal with ecrecover and accepts only the four validators fixed in the code; three must seal.
- [claim and claimClassic](https://etherscan.io/address/0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27#code) prove a deposit under a sealed header and pay its depositor; the vault holds about 35,650 SNPAD.
- The [vault](https://etherscan.io/address/0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27#code) states no pause, no drain and no upgrade, and its rescue cannot move SNPAD.

## Reviewer notes

### Mechanism

_verifyHeader (BridgeProofVerifier.sol 130-136) calls _checkSeals: at least QUORUM (3) seals, each recovered with ecrecover (221) and mapped by _validatorBit to one of the immutables V0-V3, else revert. claim (SNPBridgeReleaseVault.sol 447-453) proves the SNP vault's depositRoot from the sealed header's state root (_provenRoot, 969-975), checks the deposit leaf and pays d.depositor; claimClassic proves the deposit's status slot the same way; claimBatch does either. A forged header carries any state root, so it proves deposits that never happened. withdrawReserve also rests on a sealed header (proven totalDeposited) but pays only the company. The validators are immutables, there is no owner over them and no upgrade, and rescue refuses SNPAD. The validators' public keys are recoverable from seals published in claims. Rated HIGH (exposure rubric, step 3): nothing can change the check; the only defence is every depositor claiming first, which needs many independent parties.

### Checks

- eth_getCode at block 26,600,000: 24,475 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() and admin() at block 26,600,000: no answer
- Sourcify/Blockscout for 0x02e60f97feb25f9141e4e0a574b5b60d94b5eb27: verified, name SNPBridgeReleaseVault
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Checks taken over from the migration notice on the same address, re-read at block 26,600,000.
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
