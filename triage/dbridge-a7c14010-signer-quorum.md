---
id: dbridge-a7c14010-signer-quorum
format: 2
title: DBridge pays withdrawals on three relayers' ECDSA signatures
status: candidate
severity: MEDIUM
justification: Forging three relayer keys pays or mints users' deposits; the fix is three relayers signing the funds to a new bridge.
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xa7c14010afa616fa23a2bb0a94d76dd57dde644d"
  name: "DBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xa7c14010afa616fa23a2bb0a94d76dd57dde644d#code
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
action: Move users to a new bridge that checks post-quantum relayer signatures.
evidence_level: source
checks:
- id: role-caller
  source: '0xa7c14010afa616fa23a2bb0a94d76dd57dde644d'
  file: contracts/DBridge.sol
  line: 299
  has: require(hasRole(RELAYER_ROLE, _msgSender()), "Not a relayer");
  says: only a relayer account can send a withdrawal request in
  for:
  - what
- id: sigcount
  source: '0xa7c14010afa616fa23a2bb0a94d76dd57dde644d'
  file: contracts/DBridge.sol
  line: 315
  has: withdrawData.signatures.length >= 3,
  says: the withdrawal request must carry at least three signatures
  for:
  - what
  - justification
- id: rec
  source: '0xa7c14010afa616fa23a2bb0a94d76dd57dde644d'
  file: contracts/DBridge.sol
  line: 509
  has: signers[i] = ECDSA.recover(hash, _signature);
  says: _verifyWithdraw recovers each signature with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: role-sig
  source: '0xa7c14010afa616fa23a2bb0a94d76dd57dde644d'
  file: contracts/DBridge.sol
  line: 323
  has: hasRole(RELAYER_ROLE, signers[i]),
  says: every recovered signer must hold the relayer role
  for:
  - what
  - evidence-1
- id: pay
  source: '0xa7c14010afa616fa23a2bb0a94d76dd57dde644d'
  file: contracts/DBridge.sol
  line: 459
  has: IERC20(txn.tokenAddress).safeTransfer(txn.sender, txn.amount);
  says: withdraw transfers the amount to the depositor the verified request names
  for:
  - what
  - evidence-2
- id: mint
  source: '0xa7c14010afa616fa23a2bb0a94d76dd57dde644d'
  file: contracts/DBridge.sol
  line: 457
  has: IDToken(txn.tokenAddress).mint(txn.sender, txn.amount);
  says: for mintable tokens withdraw mints the amount instead
  for:
  - what
- id: dep
  source: '0xa7c14010afa616fa23a2bb0a94d76dd57dde644d'
  file: contracts/DBridge.sol
  line: 270
  has: IERC20(tokenAddress).safeTransferFrom(
  says: deposit pulls the depositor's own tokens into the bridge
  for:
  - whose
- id: unpaused
  call: '0xa7c14010afa616fa23a2bb0a94d76dd57dde644d'
  fn: paused()(bool)
  is: false
  says: the bridge is live, not paused
  for:
  - notes
sources:
- who: "skylenet:T-01a261e8-8d20-7160-bd8c-beb54c5406ad"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The live bridge holds or burns users' deposits. bridge, sent by a relayer account, verifies a withdrawal carrying three ECDSA signatures of relayer accounts; withdraw then pays or mints to the named depositor. Forging three relayer keys verifies any withdrawal.

## Evidence

- [_verifyWithdraw](https://etherscan.io/address/0xa7c14010afa616fa23a2bb0a94d76dd57dde644d#code) recovers each signature with ECDSA, and bridge requires every signer to hold the relayer role.
- [withdraw](https://etherscan.io/address/0xa7c14010afa616fa23a2bb0a94d76dd57dde644d#code) then transfers or mints the amount to the depositor the verified request names.
- [deposit](https://etherscan.io/address/0xa7c14010afa616fa23a2bb0a94d76dd57dde644d#code) pulls the depositor's tokens in or burns them.

## Reviewer notes

### Mechanism

deposit (DBridge.sol 236-294) takes the depositor's tokens in by transferFrom (270) or burns them (268). bridge (298-352) requires the caller to hold RELAYER_ROLE (299) and at least three signatures (315); _verifyWithdraw (478-512) recovers each with ECDSA.recover (509) and bridge requires every recovered signer to hold RELAYER_ROLE (322-325). It marks the transaction verified (342). withdraw (440-470) then pays txn.sender by transfer (459) or mint (457). At block 26,600,000 the bridge is live (paused false) and holds $0. The code is immutable: no proxy, no upgrade selector, and it has no owner or admin getter. Rated MEDIUM (exposure rubric, step 3): the fix is a new deployment users move to, the held funds signed out by three relayers.

### Checks

- eth_getCode at block 26,600,000: 11,256 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() and admin() at block 26,600,000: no answer
- Sourcify/Blockscout for 0xa7c14010afa616fa23a2bb0a94d76dd57dde644d: verified, name DBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- paused() false and value $0 at block 26,600,000; deposits held or burned are the exposure.
- grantRole installs other ECDSA keys; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
