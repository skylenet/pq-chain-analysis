---
id: seelebridge-cad5a42d-validator-signatures
format: 2
title: Seele bridge pays out deposited USDT on its validators' ECDSA signatures
status: candidate
severity: MEDIUM
justification: Validator keys holding over half the power pay out users' USDT; the bridge's owner can upgrade it or replace the set.
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xcad5a42d74f66d96650fdf1a1b1d738dedb7d876"
  name: "SeeleBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xcad5a42d74f66d96650fdf1a1b1d738dedb7d876#code
  proxy_of: "0xa626ca81567c741242d159d22617f5546cafbd4b"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x32462e97ea079312d715db9f045aae0ff357db97"
value:
  usd: 71120
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Upgrade the bridge to check post-quantum validator signatures on batches and logic calls.
evidence_level: source
checks:
- id: ecdsa
  source: '0xa626ca81567c741242d159d22617f5546cafbd4b'
  file: SeeleBridge.sol
  line: 1669
  has: return _signer == ecrecover(messageDigest, _v, _r, _s);
  says: each validator must equal the address ecrecover returns
  for:
  - what
  - evidence-1
  - justification
- id: quorum
  source: '0xa626ca81567c741242d159d22617f5546cafbd4b'
  file: SeeleBridge.sol
  line: 1744
  has: cumulativePower > _powerThreshold,
  says: signing validators must hold more than the threshold of power
  for:
  - what
  - evidence-1
- id: rotate
  source: '0xa626ca81567c741242d159d22617f5546cafbd4b'
  file: SeeleBridge.sol
  line: 1755
  has: function updateValset(
  says: updateValset replaces the validator set
  for:
  - notes
- id: rotate-store
  source: '0xa626ca81567c741242d159d22617f5546cafbd4b'
  file: SeeleBridge.sol
  line: 1825
  has: state_lastValsetCheckpoint = newCheckpoint;
  says: updateValset stores the new set's checkpoint after the current set signs
  for:
  - notes
- id: reinit
  source: '0xa626ca81567c741242d159d22617f5546cafbd4b'
  file: SeeleBridge.sol
  line: 1595
  has: ) external onlyOwner {
  says: the owner can call the second initialize, which sets a new validator checkpoint
  for:
  - evidence-3
  - notes
- id: owner
  call: '0xcad5a42d74f66d96650fdf1a1b1d738dedb7d876'
  fn: owner()(address)
  is: '0x86601ae7c5275a025c2c8c15940eb8d967975130'
  says: the bridge's owner at the block
  for:
  - evidence-3
  - justification
- id: deposit
  source: '0xa626ca81567c741242d159d22617f5546cafbd4b'
  file: SeeleBridge.sol
  line: 2136
  has: IERC20(_tokenContract).safeTransferFrom(
  says: sendToSeele takes users' tokens into the bridge
  for:
  - whose
  - evidence-2
- id: usdt
  call: '0xdac17f958d2ee523a2206206994597c13d831ec7'
  fn: balanceOf(address)(uint256)
  args:
  - '0xcad5a42d74f66d96650fdf1a1b1d738dedb7d876'
  is: '71152016559'
  says: the bridge holds about 71,152 USDT
  for:
  - what
  - evidence-2
- id: batch-now
  call: '0xcad5a42d74f66d96650fdf1a1b1d738dedb7d876'
  fn: state_lastBatchNonces(address)(uint256)
  args:
  - '0xdac17f958d2ee523a2206206994597c13d831ec7'
  is: '387'
  says: the last USDT batch nonce at the block is 387
  for:
  - notes
- id: batch-2023
  call: '0xcad5a42d74f66d96650fdf1a1b1d738dedb7d876'
  fn: state_lastBatchNonces(address)(uint256)
  args:
  - '0xdac17f958d2ee523a2206206994597c13d831ec7'
  is: '387'
  at: 17100000
  says: and it was already 387 at block 17,100,000
  for:
  - notes
- id: withdraw
  source: '0xa626ca81567c741242d159d22617f5546cafbd4b'
  file: SeeleBridge.sol
  line: 2221
  has: function withdraw(address token, uint256 amount) public onlyOwner {
  says: the owner can withdraw any token without signatures
  for:
  - evidence-3
  - notes
- id: submitbatch
  source: '0xa626ca81567c741242d159d22617f5546cafbd4b'
  file: SeeleBridge.sol
  line: 1905
  has: checkValidatorSignatures(
  says: submitBatch pays out a batch only after the validators' signatures pass
  for:
  - what
  - evidence-2
  - justification
- id: batchpay
  source: '0xa626ca81567c741242d159d22617f5546cafbd4b'
  file: SeeleBridge.sol
  line: 1944
  has: IERC20(_tokenContract).safeTransfer(
  says: a signed batch sends each amount to its destination
  for:
  - what
  - evidence-2
- id: paused
  call: '0xcad5a42d74f66d96650fdf1a1b1d738dedb7d876'
  fn: paused()(bool)
  is: false
  says: the bridge is not paused, so submitBatch runs
  for:
  - notes
sources:
- who: "parithosh:01a257ba-645f"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This bridge, a Gravity bridge fork, holds tokens users send to Seele and pays out batches when validators holding more than the power threshold sign them with ECDSA. A quantum attacker who derives enough validator keys can sign a batch that pays out the USDT it holds.

## Evidence

- [verifySig](https://etherscan.io/address/0xa626ca81567c741242d159d22617f5546cafbd4b#code) requires each validator to equal what ecrecover returns, and the signers' power must exceed the threshold.
- [submitBatch](https://etherscan.io/address/0xa626ca81567c741242d159d22617f5546cafbd4b#code) pays out once the signatures pass; the bridge holds about 71,152 USDT that users sent.
- The [bridge](https://etherscan.io/address/0xcad5a42d74f66d96650fdf1a1b1d738dedb7d876#readProxyContract) is an upgradeable proxy, and its owner, a live account, can reset the validator set.

## Reviewer notes

### Mechanism

Proxy 0xcad5a42d runs SeeleBridge 0xa626ca81. checkValidatorSignatures (lines 1702-1748) calls verifySig (1659-1670) for every validator that signed: the validator address must equal ecrecover of the prefixed hash, and the summed power must exceed state_powerThreshold. submitBatch and submitLogicCall pay out tokens only after this check; updateValset uses it to accept a new set, stored as a checkpoint hash. The owner can also set a new checkpoint through the second initialize (1586-1640, onlyOwner) and withdraw any token directly (2221). No USDT batch has paid since block 17,100,000, but the path is open: the bridge is not paused. Rated MEDIUM (exposure rubric, step 3): the fix is an upgrade by the proxy admin.

### Checks

- eth_getCode at block 26,600,000: 1,694 bytes
- EIP-1967 implementation slot at block 26,600,000: 0xa626ca81567c741242d159d22617f5546cafbd4b
- EIP-1967 admin slot at block 26,600,000: 0x32462e97ea079312d715db9f045aae0ff357db97
- Sourcify/Blockscout for 0xcad5a42d74f66d96650fdf1a1b1d738dedb7d876: verified, name TransparentUpgradeableProxy
- Sourcify/Blockscout for 0xa626ca81567c741242d159d22617f5546cafbd4b: verified, name SeeleBridge
- value at block 26,600,000: 0.00 ETH + 2 priced tokens = $71,120
- Checks taken over from the migration notice on the same address, re-read at block 26,600,000.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
