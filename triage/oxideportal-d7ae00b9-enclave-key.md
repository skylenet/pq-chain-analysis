---
id: oxideportal-d7ae00b9-enclave-key
format: 2
title: Frozen Oxide portal pays withdrawals and refunds on one enclave's ECDSA key
status: candidate
severity: MEDIUM
justification: One forged enclave key pays out the users' sUSDS; nothing can change the check, but the enclave can refund every user.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f"
  name: "OxidePortal"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 1009
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Have the enclave sign refunds of every frozen deposit and note to its owner, so the portal holds nothing.
evidence_level: source
checks:
- id: rec
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 633
  has: address signer = ECDSA.recover(finalDigest, _teeSignature);
  says: a withdrawal's TEE signature is recovered with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: act
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 634
  has: _assertTeeActive(signer);
  says: the recovered signer must be an active TEE
  for:
  - what
  - evidence-1
- id: assert
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 596
  has: require($teeBindings[_tee].pcr0Hash != bytes32(0), Errors.OxidePortal__UnregisteredTEE());
  says: an active TEE is one with a stored binding
  for:
  - what
  - evidence-1
- id: wd
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 254
  has: _validateWithdrawalTeeSignature(archiveRoot, _args.withdrawalId, messageHash, _args.teeSignature);
  says: withdraw needs a TEE signature
  for:
  - what
  - evidence-2
- id: rf1
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 362
  has: address signer = ECDSA.recover(finalDigest, _args.teeSignature);
  says: refundFrozenNotes recovers a TEE signature
  for:
  - what
  - evidence-2
- id: rf2
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 408
  has: address signer = ECDSA.recover(finalDigest, _args.teeSignature);
  says: refundFrozenDeposit recovers a TEE signature
  for:
  - what
  - evidence-2
- id: rf3
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 460
  has: _validateUnprocessedDepositRefundTeeSignature(publicInputs, _args.teeSignature);
  says: refundUnprocessedDeposit needs a TEE signature
  for:
  - what
  - evidence-2
- id: tips
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 536
  has: _validateWithdrawalTeeSignature(archiveRoot, _args.withdrawalId, messageHash, _args.teeSignature);
  says: prover tip claims need the withdrawal's TEE signature
  for:
  - notes
- id: reg
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  lines:
  - 165
  - 179
  has: (, key, index) = TEERegistrationLib.registerTee(
  says: registerTee, open to any caller, registers a TEE key
  for:
  - evidence-3
  - notes
- id: regpcr
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/lib/TEERegistrationLib.sol
  line: 139
  has: require(_approvedPcr0[pcr0Hash], Errors.TEERegistration__UnapprovedTEEPcr0(pcr0Hash));
  says: the attested enclave image must be approved
  for:
  - evidence-3
  - notes
- id: record
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/lib/TEERegistrationLib.sol
  line: 171
  has: '_bindings[_tee] = TEEBinding({pcr0Hash: _pcr0Hash, keys: _keys});'
  says: registration stores the new key's binding
  for:
  - notes
- id: approve
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 130
  has: function approveTeePcr0(bytes32 _pcr0Hash) external override(IOxidePortal) onlyOwner {
  says: only the owner approves enclave images
  for:
  - evidence-3
  - justification
- id: owner
  call: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  fn: owner()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: the owner is the zero address
  for:
  - evidence-3
  - justification
- id: binding
  call: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  data: '0x2073951000000000000000000000000005406f53174ec1bfe5c94af253cdd62a4adf2f29'
  is: '0xbfdd552587f517a9f18ef6ed588e3bd57a21ac2070fda39ac4612558df3e72c83d9be7477cb8405c68389b96ed1a882fd48e531f00c2b82c3a12c4bbd2b1cb860c74a175a8a7077eccb887978de7d289d0a9576c0138e9b8ce3e6b79529215d39d16a10286a2bc28ce474529d6277578c6a61059dffea4554f5326de35fc0c930227163cdd81974d87fecfa76272f40f3e5ec3d63166766d963c98808d9c12f5'
  says: the key seen, 0x05406f53...2f29, has a binding with that image
  for:
  - what
  - notes
- id: frozen
  call: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  fn: $frozen()(bool)
  is: true
  says: the portal is frozen at the block
  for:
  - what
  - notes
- id: dep
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 220
  has: UNDERLYING.safeTransferFrom(msg.sender, address(this), _amount);
  says: the portal's tokens come from users' deposits
  for:
  - whose
  - evidence-2
- id: bal
  call: '0xa3931d71877c0e7a3148cb7eb4463524fec27fbd'
  fn: balanceOf(address)(uint256)
  args:
  - '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  is: '901950825026466602840'
  says: the portal holds 901.95 sUSDS
  for:
  - what
  - evidence-2
- id: digest
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  lines:
  - 630
  - 632
  has: abi.encodePacked(OxideConstants.TEE_SIG_DOMAIN_WITHDRAWAL_FINALIZED, _archiveRoot, _withdrawalId, _messageHash)
  says: the signed digest names no signer, so any registered key can sign the same payout
  for:
  - what
  - notes
- id: k1
  call: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  fn: isTeeActive(address)(bool)
  args:
  - '0x367ed02480809f5020234181b61d9069a08974dd'
  is: true
  says: a second TEE key is registered
  for:
  - what
  - notes
- id: k2
  call: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  fn: isTeeActive(address)(bool)
  args:
  - '0x5f03984126adfdb72b2823b553988ccebe1f781e'
  is: true
  says: a third TEE key is registered
  for:
  - what
  - notes
- id: noupgrade-src
  source: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  file: src/core/OxidePortal.sol
  line: 28
  has: contract OxidePortal is Caps, Ownable, ReentrancyGuardTransient, IOxidePortal {
  says: the portal inherits no upgrade mechanism
  for:
  - upgradeable
  - evidence-3
  - justification
- id: noupgrade
  selector: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  fn: upgradeToAndCall(address,bytes)
  absent: true
  says: the code has no upgradeToAndCall function
  for:
  - upgradeable
  - evidence-3
- id: noupgrade2
  selector: '0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f'
  fn: upgradeTo(address)
  absent: true
  says: nor upgradeTo
  for:
  - upgradeable
  - evidence-3
sources:
- who: "parithosh:01a257ba-645f"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This portal holds users' sUSDS and pays withdrawals and refunds when a registered enclave key signs them with ECDSA; one signature from any of its three keys suffices. A quantum attacker who derives one enclave key can sign payouts of everything the portal holds.

## Evidence

- [_validateWithdrawalTeeSignature](https://etherscan.io/address/0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f#code) recovers the signature with ECDSA and accepts any registered enclave key.
- [withdraw and the three refunds](https://etherscan.io/address/0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f#code) pay out on that signature; the portal holds 901.95 sUSDS users deposited.
- The [owner](https://etherscan.io/address/0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f#readContract) is the zero address and the portal has no upgrade, so the check cannot change.

## Reviewer notes

### Mechanism

withdraw (OxidePortal.sol 232-269) and claimProverTips call _validateWithdrawalTeeSignature (624-635): sha256 of the request, OpenZeppelin ECDSA.recover, and _assertTeeActive (595-597) requires a stored binding. refundFrozenNotes (362), refundFrozenDeposit (408) and refundUnprocessedDeposit (460) recover the same way with their own domains. The digest names no signer, so any of the three registered keys can sign any payout. The portal is frozen: deposits are refused, withdrawals run up to the freeze checkpoint and the refund paths are open, so the signed paths are live. Keys enter through registerTee (any caller, with an AWS Nitro attestation of an approved image), which stores the key; approveTeePcr0 is onlyOwner and the owner is the zero address. Rated MEDIUM (exposure rubric, step 3): the check cannot change, but the enclave operator can sign every user's refund, after which nothing is held.

### Checks

- eth_getCode at block 26,600,000: 23,147 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- the verified source inherits no upgrade mechanism and the code has neither upgrade selector, so upgradeable is no
- owner() and admin() at block 26,600,000: no answer
- Sourcify/Blockscout for 0xd7ae00b91ba0b8e0240b22cd75fe447d177c260f: verified, name OxidePortal
- value at block 26,600,000: 0.00 ETH + 1 priced token = $1,009
- Checks taken over from the migration notice on the same address, re-read at block 26,600,000.
- The enclave attestation is itself a pre-quantum certificate chain; it only admits keys and is not rated here.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
