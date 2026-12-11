---
id: proxy-6f861959-guardian-recovery
format: 2
title: Argent wallet's exposed guardian majority can replace its owner
status: candidate
severity: MEDIUM
justification: Two of the wallet's three guardians have already signed transactions; forging those two meets the
  2-of-3 majority.
category: quantum-exposure
pattern: PQ-12
study: null
as_of: 2026-12-09
block: 26588000
contract:
  address: '0x6f861959563084f4bbe2c7570b95dec90ca81916'
  name: Proxy
  project: argent
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x6f861959563084f4bbe2c7570b95dec90ca81916#code
  proxy_of: '0xb1dd690cc9af7bb1a906a9b5a94f94191cc553ce'
  copies: 16087
  family: '0x83baa4b265772664a88dcfc8be0e24e1fe969a3c66f03851c6aa2f5da73cd7fd'
  upgradeable: 'no'
  admin: none
value:
  usd: 3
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
  source: '0x6f861959563084f4bbe2c7570b95dec90ca81916'
  file: Proxy.sol
  line: 7
  has: '@author Julien Niset - <julien@argent.xyz>'
  says: the proxy's own verified source names its Argent author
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
  call: '0x6f861959563084f4bbe2c7570b95dec90ca81916'
  fn: implementation()(address)
  is: '0xb1dd690cc9af7bb1a906a9b5a94f94191cc553ce'
  says: the proxy's implementation, read from the proxy itself
  for:
  - notes
  - proxy_of
- id: noupgrade
  source: '0xb1dd690cc9af7bb1a906a9b5a94f94191cc553ce'
  file: BaseWallet.sol
  line: 44
  has: address public owner;
  says: BaseWallet declares no upgrade function; the proxy's implementation is fixed at deployment
  for:
  - upgradeable
  - admin
  - notes
- id: authorised
  call: '0x6f861959563084f4bbe2c7570b95dec90ca81916'
  fn: authorised(address)(bool)
  args:
  - '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  is: 'true'
  says: ArgentModule is an authorised module on this wallet
  for:
  - what
  - notes
- id: owner
  call: '0x6f861959563084f4bbe2c7570b95dec90ca81916'
  fn: owner()(address)
  is: '0x616c970b8efa75068fd491c05e0ff7a30d2e8ea8'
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
- id: revoke-src
  source: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  file: contracts/modules/SecurityManager.sol
  line: 290
  has: function revokeGuardian(address _wallet, address _guardian) external onlyWalletOwnerOrSelf(_wallet) {
  says: the owner can start revoking the exposed guardian directly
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
  - '0x6f861959563084f4bbe2c7570b95dec90ca81916'
  is: '3'
  says: the wallet has three guardians
  for:
  - what
  - justification
- id: guardians
  call: '0x44da3a8051ba88eab0440db3779cab9d679ae76f'
  fn: getGuardians(address)(address[])
  args:
  - '0x6f861959563084f4bbe2c7570b95dec90ca81916'
  is:
  - '0xa70054eafd12a9aa034a6a6c35285e0aeba1ae98'
  - '0x8f11796c0d93a54039f626ab4f17b4398d659ec4'
  - '0xd589607cb9b7ad12b50b528b0dff157f749df285'
  says: the wallet's three guardians
  for:
  - what
  - justification
- id: guardian1-code
  code: '0xa70054eafd12a9aa034a6a6c35285e0aeba1ae98'
  is: empty
  says: guardian 1 is an account, which signs with its own key
  for:
  - notes
- id: guardian1-nonce
  nonce: '0xa70054eafd12a9aa034a6a6c35285e0aeba1ae98'
  is: 0
  says: guardian 1 has never sent a transaction, so its key is not shown exposed
  for:
  - notes
- id: guardian2-code
  code: '0x8f11796c0d93a54039f626ab4f17b4398d659ec4'
  is: empty
  says: guardian 2 is an account, which signs with its own key
  for:
  - what
  - justification
  - evidence-2
- id: guardian2-nonce
  nonce: '0x8f11796c0d93a54039f626ab4f17b4398d659ec4'
  is: 2296
  min: 1
  says: guardian 2 has sent 2,296 transactions, exposing its ECDSA key
  for:
  - what
  - justification
  - evidence-2
- id: guardian3-code
  code: '0xd589607cb9b7ad12b50b528b0dff157f749df285'
  is: empty
  says: guardian 3 is an account, which signs with its own key
  for:
  - what
  - justification
  - evidence-2
- id: guardian3-nonce
  nonce: '0xd589607cb9b7ad12b50b528b0dff157f749df285'
  is: 322
  min: 1
  says: guardian 3 has sent 322 transactions, exposing its ECDSA key
  for:
  - what
  - justification
  - evidence-2
- id: unlocked
  call: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  fn: isLocked(address)(bool)
  args:
  - '0x6f861959563084f4bbe2c7570b95dec90ca81916'
  is: false
  says: the wallet is not locked, so its owner can act
  for:
  - action
- id: no-recovery
  call: '0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1'
  fn: getRecovery(address)(address,uint64,uint32)
  args:
  - '0x6f861959563084f4bbe2c7570b95dec90ca81916'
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
- proxy-a600c477-guardian-recovery
---

## What happens

This Argent wallet's recovery lets a majority of its guardians replace the owner with no owner signature. Two of its three guardians have already signed transactions, exposing the ECDSA keys a quantum computer would need to forge; that meets the majority.

## Evidence

- [executeRecovery and finalizeRecovery](https://sourcify.dev/server/repo-ui/1/0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1) set a new owner from a guardian majority, recovered by ECDSA, with the owner's own signature disallowed.
- Two of the wallet's three [guardians](https://etherscan.io/address/0x44da3a8051ba88eab0440db3779cab9d679ae76f#readContract) have signed transactions (2,296 and 322), exposing their keys; the 2-of-3 majority needs exactly that many.
- The owner can [revoke every guardian, which stops recovery, or move the wallet's funds out](https://sourcify.dev/server/repo-ui/1/0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1); a new guardian would still sign by ECDSA.

## Reviewer notes

### Mechanism

The same code family as 0xa600c4778e32cadaadb82c8382443bbc769aef77 (the same code), whose reviewed card (proxy-a600c477-guardian-recovery) gives the path through the code and the judgment.

### Checks

- Every other check of that card was asked here at block 26,588,000 and gave the card's result: those on the card's address of this address, the values it read from its contract (impl, owner) from this one, the others unchanged.
- Read here by tools/copies.py --guardians, not asked of the card: its 3 guardians, 2 with a key shown exposed, against the 2-of-3 majority; the title, justification, the guardian sentence of What happens, Evidence bullet 2 and checks guardiancount, guardians, guardian1-code, guardian1-nonce, guardian2-code, guardian2-nonce, guardian3-code, guardian3-nonce, unlocked, no-recovery are written from these reads, the rest is the card's.
- Header facts read at this address by tools/new_finding.py; not read here: activity.

### History

- 2026-12-11: Written by script from the reviewed card of the same code (proxy-a600c477-guardian-recovery), by tools/copies.py --guardians; no reader has read this address.
