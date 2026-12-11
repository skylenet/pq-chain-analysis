---
id: crosschainbridge-r2-c437df90-consensus-key
format: 2
title: CrossChainBridge R2 pays withdrawals on its consensus key's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the consensus key drains deposits once unpaused; the fix is an upgrade by the proxy admin.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xc437df90b37c1db6657339e31bfe54627f0e7181"
  name: "CrossChainBridge_R2"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc437df90b37c1db6657339e31bfe54627f0e7181#code
  proxy_of: "0x85ea08796eb66820379039cab034722e69e4e16c"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x6a4ae724394147117832879f5f5c88608f448ad9"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Upgrade the bridge through the proxy to check post-quantum signatures.
evidence_level: source
checks:
- id: recover
  source: '0x85ea08796eb66820379039cab034722e69e4e16c'
  file: project:/contracts/upgrades/CrossChainBridge_R2.sol
  line: 357
  has: require(ECDSAUpgradeable.recover(hash, proofSignature) == _consensusAddress, "bad signature");
  says: withdraw recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: setter
  source: '0x85ea08796eb66820379039cab034722e69e4e16c'
  file: project:/contracts/upgrades/CrossChainBridge_R2.sol
  line: 528
  has: function changeConsensus
  says: changeConsensus changes the signer
  for:
  - justification
  - notes
- id: shut-condition
  source: '0x85ea08796eb66820379039cab034722e69e4e16c'
  file: CrossChainBridge_R2.sol
  line: 337
  has: external nonReentrant whenNotPaused override {
  says: withdraw reverts unless this condition holds
  for:
  - what
- id: shut-flag
  call: '0xc437df90b37c1db6657339e31bfe54627f0e7181'
  fn: paused()(bool)
  is: true
  says: 'paused at the block: withdraw is shut'
  for:
  - what
  - notes
- id: shut-setter
  source: '0x85ea08796eb66820379039cab034722e69e4e16c'
  file: CrossChainBridge_R2.sol
  lines:
  - 524
  - 525
  has: function unpause() public onlyOwner { _unpause();
  says: the owner can unpause it with unpause
  for:
  - what
  - notes
- id: pay
  source: '0x85ea08796eb66820379039cab034722e69e4e16c'
  file: project:/contracts/upgrades/CrossChainBridge_R2.sol
  line: 379
  has: state.toAddress.transfer(state.totalAmount);
  says: a signed withdrawal pays ETH out to the named recipient
  for:
  - what
  - evidence-2
- id: impl-slot
  storage: '0xc437df90b37c1db6657339e31bfe54627f0e7181'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x00000000000000000000000085ea08796eb66820379039cab034722e69e4e16c'
  says: the proxy's implementation slot holds the code, so the proxy admin can upgrade it
  for:
  - action
  - justification
  - evidence-3
sources:
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge is paused and holds about nothing. Once unpaused, deposit takes users' funds in and withdraw pays them out on the stored consensus key's ECDSA signature. Forging the consensus key drains whatever is deposited.

## Evidence

- [withdraw](https://etherscan.io/address/0x85ea08796eb66820379039cab034722e69e4e16c#code) recovers the signature with ECDSA and requires the stored consensus key.
- A valid withdrawal [pays](https://etherscan.io/address/0x85ea08796eb66820379039cab034722e69e4e16c#code) ETH, mints, or transfers tokens to the named recipient.
- The bridge sits behind a [proxy](https://etherscan.io/address/0xc437df90b37c1db6657339e31bfe54627f0e7181#code) whose implementation slot holds the code.

## Reviewer notes

### Mechanism

deposit pulls users' ETH or tokens into the bridge. withdraw (project:/contracts/upgrades/CrossChainBridge_R2.sol 333-420) recovers the withdrawal signature with ECDSA (357) and requires the stored consensus key, then pays ETH, mints, or transfers tokens to the signed recipient. The bridge is paused at block 26,600,000 (shut-condition); unPause is the owner's. changeConsensus (528) installs another ECDSA key. The code sits behind a proxy whose implementation slot holds 0x85ea0879 (EIP-1967), so the proxy admin can upgrade it. Rated MEDIUM (exposure rubric, step 3): the fix is an upgrade by the proxy admin.

### Checks

- eth_getCode at block 26,600,000: 2,141 bytes
- EIP-1967 implementation slot at block 26,600,000: 0x85ea08796eb66820379039cab034722e69e4e16c
- EIP-1967 admin slot at block 26,600,000: 0x6a4ae724394147117832879f5f5c88608f448ad9
- Sourcify/Blockscout for 0xc437df90b37c1db6657339e31bfe54627f0e7181: verified, name TransparentUpgradeableProxy
- Sourcify/Blockscout for 0x85ea08796eb66820379039cab034722e69e4e16c: verified, name CrossChainBridge_R2
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- paused() and value $0 at block 26,600,000; funds deposited after an unpause are exposed the same way.
- changeConsensus installs another ECDSA key; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
