---
id: oxideportal-6d5cddb8-enclave-key
format: 2
title: Oxide DAI portal would pay withdrawals on one enclave's ECDSA key
status: candidate
severity: MEDIUM
justification: One forged enclave key would pay out deposited DAI; nothing can change the check, so a new portal is the fix.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x6d5cddb84644079f168e258d658eb5ddaf96bc7b"
  name: "OxidePortal"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x6d5cddb84644079f168e258d658eb5ddaf96bc7b#code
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
action: Tell users not to deposit here, and deploy a portal that checks post-quantum enclave signatures.
evidence_level: source
checks:
- id: ecdsa-w
  source: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  file: src/core/OxidePortal.sol
  lines:
  - 794
  - 795
  has: address signer = ECDSA.recover(finalDigest, _teeSignature); _assertTeeActive(signer);
  says: the withdrawal finalization signature is recovered with ECDSA and must be a registered enclave key
  for:
  - what
  - evidence-1
  - justification
- id: active
  source: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  file: src/core/OxidePortal.sol
  line: 757
  has: require($teeBindings[_tee].pcr0Hash != bytes32(0), Errors.OxidePortal__UnregisteredTEE());
  says: a recovered address counts only if it has a stored enclave binding
  for:
  - what
  - evidence-1
- id: pay-w
  source: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  file: src/core/OxidePortal.sol
  lines:
  - 324
  - 334
  has: UNDERLYING.safeTransfer(_args.content.recipient, recipientAmount);
  says: withdraw checks the enclave signature, then pays the recipient
  for:
  - what
  - evidence-2
  - justification
- id: refund-dep
  source: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  file: src/core/OxidePortal.sol
  line: 498
  has: address signer = ECDSA.recover(finalDigest, _args.teeSignature);
  says: the frozen-deposit refund recovers an enclave signature with ECDSA
  for:
  - notes
- id: dai
  call: '0x6b175474e89094c44da98b954eedeac495271d0f'
  fn: balanceOf(address)(uint256)
  args:
  - '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  is: 0
  says: the portal holds no DAI
  for:
  - what
  - evidence-2
- id: cached
  storage: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  slot: 1
  is: '50000000000000000000000'
  says: the cached allowance still equals the global limit set at deployment
  for:
  - notes
- id: deposit-from
  source: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  file: src/core/OxidePortal.sol
  line: 283
  has: UNDERLYING.safeTransferFrom(msg.sender, address(this), _amount);
  says: the escrow is the depositors' own DAI
  for:
  - whose
  - evidence-2
- id: owner
  call: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  fn: owner()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: ownership is renounced
  for:
  - evidence-3
  - justification
- id: approve
  source: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  file: src/core/OxidePortal.sol
  line: 149
  has: function approveTeePcr0(bytes32 _pcr0Hash) external override(IOxidePortal) onlyOwner {
  says: only the owner approves an enclave image
  for:
  - evidence-3
- id: register
  source: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  file: src/core/lib/TEERegistrationLib.sol
  line: 288
  has: require(_approvedPcr0[pcr0Hash], Errors.TEERegistration__UnapprovedTEEPcr0(pcr0Hash));
  says: a new key registers when its attestation shows an approved image
  for:
  - evidence-3
  - notes
- id: tee1
  call: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  fn: isTeeActive(address)(bool)
  args:
  - '0x4c7bf4ce5e1aa5b120ce212ff1727bb367af9979'
  is: true
  says: the first enclave key is active
  for:
  - what
  - evidence-1
- id: tee2
  call: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  fn: isTeeActive(address)(bool)
  args:
  - '0xa0068a6cd96e50c5ade1ee018eddc79a35a6757d'
  is: true
  says: the second enclave key is active
  for:
  - what
  - notes
- id: frozen
  call: '0x6d5cddb84644079f168e258d658eb5ddaf96bc7b'
  fn: $frozen()(bool)
  is: false
  says: the portal is not frozen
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

This portal escrows users' DAI and pays a withdrawal when a registered enclave key signs it with ECDSA; any of its two keys suffices. It holds no DAI and has never taken a deposit. Once it holds some, a quantum attacker who derives one enclave key could sign payouts of all of it.

## Evidence

- [_validateWithdrawalTeeSignature](https://etherscan.io/address/0x6d5cddb84644079f168e258d658eb5ddaf96bc7b#code) recovers the signature with ECDSA and accepts any registered enclave key.
- [withdraw](https://etherscan.io/address/0x6d5cddb84644079f168e258d658eb5ddaf96bc7b#code) then pays DAI to the recipient; deposits are users' DAI, and it holds none today.
- [Ownership](https://etherscan.io/address/0x6d5cddb84644079f168e258d658eb5ddaf96bc7b#readContract) is renounced and the portal has no upgrade, so the check cannot change.

## Reviewer notes

### Mechanism

withdraw checks a proven checkpoint, then _validateWithdrawalTeeSignature recovers the finalization digest with OpenZeppelin ECDSA and requires a stored enclave binding (757); it pays DAI to the recipient. The refund paths, open once frozen, recover the same way (498, 586). Two keys are registered; registerTee adds keys for an approved image, and approveTeePcr0 is onlyOwner with ownership renounced. The portal is initialized and not frozen, holds no DAI, and its cached allowance equals the global limit, so it has never taken a deposit. Rated MEDIUM (exposure rubric, step 3): nothing can change the check; the fix is a new portal, and today nothing is held.

### Checks

- eth_getCode at block 26,600,000: 20,286 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() and admin() at block 26,600,000: no answer
- Sourcify/Blockscout for 0x6d5cddb84644079f168e258d658eb5ddaf96bc7b: verified, name OxidePortal
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Checks taken over from the migration notice on the same address, re-read at block 26,600,000.
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
