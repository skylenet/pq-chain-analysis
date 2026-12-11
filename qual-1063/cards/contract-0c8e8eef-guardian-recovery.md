---
id: contract-0c8e8eef-guardian-recovery
format: 2
title: Loopring wallet's sole guardian is a shared ECDSA-keyed contract
status: candidate
severity: MEDIUM
justification: The owner can remove the shared guardian and move funds directly; fixable without a protocol change.
category: quantum-exposure
pattern: PQ-12
study: null
as_of: 2026-12-08
block: 26588000
contract:
  address: '0x0c8e8eef67537ec803422975b423b3658031896d'
  name: null
  project: null
  label: null
  code: bytecode
  code_url: https://etherscan.io/address/0x0c8e8eef67537ec803422975b423b3658031896d#code
  proxy_of: '0xa8280e16647767782fa313ddac9837ba217fe15b'
  copies: 37540
  family: '0xb717380f5c9a74d593369fc6cef2762a8f31b2801cf341b973dad0f8af7b8da3'
  upgradeable: 'yes'
  admin: null
value:
  usd: 11
  whose: users
  basis: held
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Remove OfficialGuardian with removeGuardian and add a post-quantum guardian; migrating the owner alone does
  not protect this wallet.
evidence_level: source
checks:
- id: mastercopy
  storage: '0x0c8e8eef67537ec803422975b423b3658031896d'
  slot: 0
  is: '0x000000000000000000000000a8280e16647767782fa313ddac9837ba217fe15b'
  says: the wallet proxy's masterCopy slot names the current logic contract it delegates every call to
  for:
  - proxy_of
  - upgradeable
  - what
- id: owner-code
  code: '0xa038f01de22f3187201a921419cd5bf166721290'
  is: empty
  says: the owner is a plain ECDSA-keyed address
  for:
  - what
  - justification
- id: guardians-call
  call: '0x0c8e8eef67537ec803422975b423b3658031896d'
  fn: getGuardians(bool)((address,uint64)[])
  args:
  - 'false'
  is:
  - - '0xa4803058963e1314a938dbb4d9027d156e034f6f'
    - '1'
  says: the wallet's only active guardian is the OfficialGuardian contract (status 1, added)
  for:
  - what
  - evidence-1
  - justification
- id: og-code
  code: '0xa4803058963e1314a938dbb4d9027d156e034f6f'
  is: contract
  says: the guardian is a contract, so its approval is checked through ERC-1271, not ecrecover on an EOA
  for:
  - what
  - evidence-1
- id: og-managers
  call: '0xa4803058963e1314a938dbb4d9027d156e034f6f'
  fn: managers()(address[])
  is:
  - '0xdae82cab062453468965f1e3955a6387739c09da'
  - '0xfa2ff833b556d23b96df5d8ad65730b97294333b'
  says: the OfficialGuardian's ERC-1271 approval is any one of these ECDSA manager keys
  for:
  - what
  - evidence-1
- id: manager-nonce
  nonce: '0xfa2ff833b556d23b96df5d8ad65730b97294333b'
  min: 1
  is: '20895'
  says: one manager key has sent 20,895 transactions, so it has signed on-chain and is exposed to a quantum computer
  for:
  - evidence-2
  - justification
- id: og-owner-nonce
  nonce: '0x4374d3d032b3c96785094ec9f384f07077792768'
  min: 1
  is: '2489'
  says: the OfficialGuardian's own owner, who can add or remove managers, has also signed on-chain
  for:
  - notes
- id: recover-src
  source: '0x5fc8a17dded0a4da0f9a1e44e6c26f80aa514145'
  file: contracts/base/libwallet/RecoverLib.sol
  line: 47
  has: SigRequirement.MAJORITY_OWNER_NOT_ALLOWED,
  says: recovery, which installs a new owner, explicitly disallows the current owner's own signature
  for:
  - what
  - evidence-1
  - justification
- id: majority-owner-src
  source: '0x5fc8a17dded0a4da0f9a1e44e6c26f80aa514145'
  file: contracts/base/libwallet/GuardianLib.sol
  line: 211
  has: '} else if (requirement == SigRequirement.MAJORITY_OWNER_NOT_ALLOWED) {'
  says: the owner's signature is rejected outright for this requirement
  for:
  - what
  - evidence-1
  - justification
- id: majority-formula-src
  source: '0x5fc8a17dded0a4da0f9a1e44e6c26f80aa514145'
  file: contracts/base/libwallet/GuardianLib.sol
  line: 221
  has: return signers.length >= (numExtendedSigners >> 1) + 1;
  says: with one guardian the majority threshold is one, so the sole guardian alone can approve a recovery
  for:
  - what
  - evidence-1
- id: iscontract-src
  source: '0x5fc8a17dded0a4da0f9a1e44e6c26f80aa514145'
  file: contracts/lib/SignatureUtil.sol
  line: 66
  has: return signer.isContract()?
  says: a guardian with code is checked through ERC-1271 instead of ecrecover
  for:
  - what
  - evidence-1
- id: erc1271-call-src
  source: '0x5fc8a17dded0a4da0f9a1e44e6c26f80aa514145'
  file: contracts/lib/SignatureUtil.sol
  lines:
  - 154
  - 163
  has: bytes memory callData = abi.encodeWithSelector(
  says: the guardian contract's own isValidSignature is called with the approval's digest and signature
  for:
  - what
  - evidence-1
- id: og-isvalidsig-src
  source: '0x9cf38f4db6ce5c4b0f6abd419d38429625f7a5a2'
  file: contracts/base/OfficialGuardian.sol
  line: 33
  has: return isManager(_signHash.recoverECDSASigner(_signature))?
  says: the OfficialGuardian answers ERC-1271 for any signature that recovers to one of its ECDSA manager keys
  for:
  - what
  - evidence-1
  - justification
- id: addmanager-src
  source: '0x9cf38f4db6ce5c4b0f6abd419d38429625f7a5a2'
  file: contracts/lib/OwnerManagable.sol
  line: 63
  has: function addManager(address manager)
  says: the OfficialGuardian's own owner can add further manager keys at any time
  for:
  - notes
- id: addguardian-src
  source: '0x5fc8a17dded0a4da0f9a1e44e6c26f80aa514145'
  file: contracts/base/SmartWallet.sol
  line: 233
  has: function addGuardian(
  says: addGuardian is callable by the wallet owner directly, while unlocked
  for:
  - action
  - evidence-2
- id: removeguardian-src
  source: '0x5fc8a17dded0a4da0f9a1e44e6c26f80aa514145'
  file: contracts/base/SmartWallet.sol
  line: 252
  has: function removeGuardian(
  says: removeGuardian is callable by the wallet owner directly, while unlocked
  for:
  - action
  - evidence-2
- id: transfertoken-src
  source: '0x5fc8a17dded0a4da0f9a1e44e6c26f80aa514145'
  file: contracts/base/SmartWallet.sol
  line: 497
  has: function transferToken(
  says: transferToken, which moves the wallet's held tokens, is also callable by the owner directly
  for:
  - action
  - evidence-2
- id: addguardian-sim
  call: '0x0c8e8eef67537ec803422975b423b3658031896d'
  data: '0xa526d83b000000000000000000000000000000000000000000000000000000000000beef'
  from: '0xa038f01de22f3187201a921419cd5bf166721290'
  is: 0x
  says: the owner's direct call to addGuardian would succeed, replayed read-only at the block
  for:
  - action
  - evidence-2
- id: removeguardian-sim
  call: '0x0c8e8eef67537ec803422975b423b3658031896d'
  data: '0x71404156000000000000000000000000a4803058963e1314a938dbb4d9027d156e034f6f'
  from: '0xa038f01de22f3187201a921419cd5bf166721290'
  is: 0x
  says: the owner's direct call to remove the OfficialGuardian would succeed, replayed read-only at the block
  for:
  - action
  - evidence-2
- id: transfertoken-sim
  call: '0x0c8e8eef67537ec803422975b423b3658031896d'
  data: '0xb9806d990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000beef000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
  from: '0xa038f01de22f3187201a921419cd5bf166721290'
  is: 0x
  says: the owner's direct call to transferToken would succeed, replayed read-only at the block
  for:
  - action
  - evidence-2
- id: owner-call
  call: '0x0c8e8eef67537ec803422975b423b3658031896d'
  fn: wallet()(address,uint64,uint256,bool,address,uint32,uint64)
  is:
  - '0xa038f01de22f3187201a921419cd5bf166721290'
  - '1641231255'
  - '1668484361827'
  - false
  - '0x0000000000000000000000000000000000000000'
  - '0'
  - '1668485015'
  says: the wallet's owner is 0xa038f01de22f3187201a921419cd5bf166721290, and the wallet is unlocked
  for:
  - what
  - action
sources:
- who: CPerezz:01a257f1
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related:
- contract-12ed2bc1-guardian-recovery
---

## What happens

This wallet's only guardian is Loopring's shared OfficialGuardian, which approves a recovery for any signature
recovering to one of its ECDSA manager keys; one has sent over 20,000 transactions. It alone meets the recovery
majority and can install a new owner.

## Evidence

- [getGuardians](https://sourcify.dev/#/lookup/0x5fc8a17dded0a4da0f9a1e44e6c26f80aa514145) shows the wallet's only guardian is the shared OfficialGuardian contract.
- [OfficialGuardian](https://sourcify.dev/#/lookup/0x9cf38f4db6ce5c4b0f6abd419d38429625f7a5a2) answers any manager's ECDSA signature as valid; one manager key has sent over 20,000 transactions.

## Reviewer notes

### Mechanism

The same code family as 0x12ed2bc1192ddbcc57dfc17e6ab250a2221e226d (the same code), whose reviewed card (contract-12ed2bc1-guardian-recovery) gives the path through the code and the judgment.

### Checks

- Every other check of that card was asked here at block 26,588,000 and gave the card's result: those on the card's address of this address, the values it read from its contract (mastercopy) from this one, the others unchanged.
- Read here and not asked of the card, since they differ by wallet: owner-call (its owner, and that it is unlocked).
- Header facts read at this address by tools/new_finding.py; not read here: activity.

### History

- 2026-12-11: Written by script from the reviewed card of the same code (contract-12ed2bc1-guardian-recovery), by tools/copies.py --guardians; no reader has read this address.
