---
id: proxy-aa7d46f4-guardian-recovery
format: 2
title: Argent wallet's exposed guardian majority can replace its owner
status: candidate
severity: MEDIUM
justification: One already-exposed guardian meets the 1-of-2 majority needed to replace the owner and drain the
  wallet.
category: quantum-exposure
pattern: PQ-12
study: null
as_of: 2026-12-09
block: 26588000
contract:
  address: '0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4'
  name: Proxy
  project: argent
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4#code
  proxy_of: '0xb6d64221451edbac7736d4c3da7fc827457dec03'
  copies: 15335
  family: '0x0b44c9be520023d9f6091278e7e5a8853257eb9fb3d78e6951315df59679e3b2'
  upgradeable: 'no'
  admin: none
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Revoke every guardian, since Argent guardians sign only by ECDSA and recovery needs one, or move the funds
  to post-quantum control.
evidence_level: source
checks:
- id: project-argent
  source: '0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4'
  file: Proxy.sol
  line: 1
  has: Copyright (C) 2018  Argent Labs Ltd. <https://argent.xyz>
  says: the proxy's own verified source is copyright Argent Labs
  for:
  - project
- id: no-guardian-no-recovery
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/ArgentModule.sol
  line: 94
  has: 'require(numberOfSignaturesRequired > 0, "AM: no guardians set on wallet");'
  says: recovery cannot run on a wallet with no guardians
  for:
  - action
  - evidence-3
- id: contract-guardian-ecdsa
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/common/Utils.sol
  line: 149
  has: if (isContract(_guardians[i]) && isGuardianOwner(_guardians[i], _guardian)) {
  says: a contract guardian counts only through the ECDSA signature of its owner, so no guardian can be post-quantum
  for:
  - action
  - evidence-3
- id: impl
  call: '0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4'
  fn: implementation()(address)
  is: '0xb6d64221451edbac7736d4c3da7fc827457dec03'
  says: the proxy's implementation, read from the proxy itself
  for:
  - notes
  - proxy_of
- id: noupgrade
  source: '0xb6d64221451edbac7736d4c3da7fc827457dec03'
  file: BaseWallet.sol
  line: 58
  has: address public owner;
  says: BaseWallet declares no upgrade function; the proxy's implementation is fixed at deployment
  for:
  - upgradeable
  - admin
  - notes
- id: authorised
  call: '0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4'
  fn: authorised(address)(bool)
  args:
  - '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  is: 'true'
  says: ArgentModule is an authorised module on this wallet
  for:
  - what
  - notes
- id: owner
  call: '0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4'
  fn: owner()(address)
  is: '0x54ffb2f2581b453b6804ae55cbf7925970ae85a9'
  says: the wallet's current owner
  for:
  - action
  - notes
- id: executerecovery-src
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/SecurityManager.sol
  line: 127
  has: function executeRecovery(address _wallet, address _recovery) external onlySelf() notWhenRecovery(_wallet)
    {
  says: executeRecovery, reachable only through the relayer, sets a pending new owner
  for:
  - evidence-1
  - what
- id: finalizerecovery-src
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/SecurityManager.sol
  lines:
  - 140
  - 148
  has: IWallet(_wallet).setOwner(recoveryOwner);
  says: finalizeRecovery, callable by anyone once the recovery period is over, sets the new owner
  for:
  - evidence-1
  - what
- id: majority-src
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/ArgentModule.sol
  lines:
  - 91
  - 96
  has: uint numberOfSignaturesRequired = _majorityOfGuardians(_wallet);
  says: executeRecovery needs a majority of guardian signatures and disallows the owner's signature
  for:
  - evidence-1
  - justification
  - what
- id: ecrecover-src
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/common/Utils.sol
  line: 56
  has: address recoveredAddress = ecrecover(_signedHash, v, r, s);
  says: each guardian signature is recovered with plain ECDSA
  for:
  - evidence-1
  - justification
  - what
- id: guardianowner-src
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/common/Utils.sol
  lines:
  - 168
  - 180
  has: function isGuardianOwner(address _guardian, address _owner) internal view returns (bool) {
  says: a contract guardian signs through whichever address its own owner() returns
  for:
  - notes
  - what
- id: revoke-src
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/SecurityManager.sol
  line: 290
  has: function revokeGuardian(address _wallet, address _guardian) external onlyWalletOwnerOrSelf(_wallet) {
  says: the owner can start revoking an exposed guardian directly
  for:
  - action
  - evidence-2
  - what
- id: confirmrevoke-src
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/SecurityManager.sol
  line: 307
  has: function confirmGuardianRevokation(address _wallet, address _guardian) external {
  says: after the security period, anyone can confirm the revocation and remove the exposed guardian
  for:
  - action
  - evidence-2
  - what
- id: multicall-src
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/TransactionManager.sol
  line: 68
  has: function multiCall(
  says: the owner's own signature alone, relayed, lets the wallet move its funds out while unlocked
  for:
  - action
  - evidence-2
  - what
- id: guardiancount
  call: '0x44da3a8051ba88eab0440db3779cab9d679ae76f'
  fn: guardianCount(address)(uint256)
  args:
  - '0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4'
  is: '2'
  says: the wallet has two guardians
  for:
  - what
  - justification
- id: guardians
  call: '0x44da3a8051ba88eab0440db3779cab9d679ae76f'
  fn: getGuardians(address)(address[])
  args:
  - '0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4'
  is:
  - '0x9f835b8dd934221a1fb38970eabbf8318346f5c7'
  - '0xbd235d7aaa1171b25c52b097f1daa36cd527c550'
  says: the wallet's two guardians
  for:
  - what
  - justification
- id: guardian1-code
  code: '0x9f835b8dd934221a1fb38970eabbf8318346f5c7'
  is: empty
  says: guardian 1 is an account, which signs with its own key
  for:
  - notes
- id: guardian1-nonce
  nonce: '0x9f835b8dd934221a1fb38970eabbf8318346f5c7'
  is: 0
  says: guardian 1 has never sent a transaction, so its key is not shown exposed
  for:
  - notes
- id: guardian2-code
  code: '0xbd235d7aaa1171b25c52b097f1daa36cd527c550'
  is: delegation
  says: guardian 2 is an account with an EIP-7702 delegation, which signs with its own key
  for:
  - what
  - justification
  - evidence-2
- id: guardian2-nonce
  nonce: '0xbd235d7aaa1171b25c52b097f1daa36cd527c550'
  is: 1329
  min: 1
  says: guardian 2 has sent 1,329 transactions, exposing its ECDSA key
  for:
  - what
  - justification
  - evidence-2
- id: unlocked
  call: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  fn: isLocked(address)(bool)
  args:
  - '0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4'
  is: false
  says: the wallet is not locked, so its owner can act
  for:
  - action
- id: no-recovery
  call: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  fn: getRecovery(address)(address,uint64,uint32)
  args:
  - '0xaa7d46f4f7d1c163c32d363cf4a040209ed97dd4'
  is:
  - '0x0000000000000000000000000000000000000000'
  - '0'
  - '0'
  says: no recovery is pending on the wallet
  for:
  - action
sources:
- who: CPerezz:01a257f1
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
  pattern: PQ-12
reviews: []
related:
- proxy-0eef9ff2-guardian-recovery
---

## What happens

This Argent wallet's recovery lets a majority of its guardians replace the owner with no owner signature. One of its two guardians has already signed 1,329 transactions, exposing the ECDSA key a quantum computer would need to forge; that alone meets the majority.

## Evidence

- [executeRecovery and finalizeRecovery](https://sourcify.dev/server/repo-ui/1/0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1) set a new owner from a guardian majority, recovered by ECDSA, with the owner's own signature disallowed.
- One of the wallet's two [guardians](https://etherscan.io/address/0xbd235d7aaa1171b25c52b097f1daa36cd527c550) has sent 1,329 transactions, exposing its key; the 1-of-2 majority needs only one.
- The owner can [revoke every guardian, which stops recovery, or move the wallet's funds out](https://sourcify.dev/server/repo-ui/1/0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1); a new guardian would still sign by ECDSA.

## Reviewer notes

### Mechanism

The same code family as 0x0eef9ff29a845403dc29ed4501ccffe406a16728 (the same code), whose reviewed card (proxy-0eef9ff2-guardian-recovery) gives the path through the code and the judgment.

### Checks

- Every other check of that card was asked here at block 26,588,000 and gave the card's result: those on the card's address of this address, the values it read from its contract (impl, owner) from this one, the others unchanged.
- Read here by tools/copies.py --guardians, not asked of the card: its 2 guardians, 1 with a key shown exposed, against the 1-of-2 majority; the title, justification, the guardian sentence of What happens, Evidence bullet 2 and checks guardiancount, guardians, guardian1-code, guardian1-nonce, guardian2-code, guardian2-nonce, unlocked, no-recovery are written from these reads, the rest is the card's.
- Header facts read at this address by tools/new_finding.py; not read here: activity.

### History

- 2026-12-11: Written by script from the reviewed card of the same code (proxy-0eef9ff2-guardian-recovery), by tools/copies.py --guardians; no reader has read this address.
