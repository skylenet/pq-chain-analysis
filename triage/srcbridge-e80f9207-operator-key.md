---
id: srcbridge-e80f9207-operator-key
format: 2
title: SrcBridge pays withdrawals on one bridge operator's ECDSA key
status: candidate
severity: MEDIUM
justification: One forged operator key withdraws any amount of the pooled tokens; the proxy admin can upgrade to another scheme.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xe80f92077131b9890599e418ae323de71ce1c35a"
  name: "SrcBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe80f92077131b9890599e418ae323de71ce1c35a#code
  proxy_of: "0xecd91c77b98d507e3c20bac86d2541ecbdc881e3"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x76962391e8435f70e20753c09d0ceef31e58229e"
value:
  usd: 210366
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Upgrade the bridge so withdrawals need a post-quantum operator signature.
evidence_level: source
checks:
- id: skip
  source: '0xecd91c77b98d507e3c20bac86d2541ecbdc881e3'
  file: contracts/SrcBridge.sol
  line: 285
  has: if (!hasRole(BRIDGE_OPERATOR_ROLE, msg.sender)) {
  says: a caller with the operator role needs no validator signature
  for:
  - what
  - evidence-1
  - justification
- id: recover
  source: '0xecd91c77b98d507e3c20bac86d2541ecbdc881e3'
  file: contracts/SrcBridge.sol
  line: 287
  has: address validator = ECDSAUpgradeable.recover(
  says: from any other caller, the validator signature is recovered with ECDSA
  for:
  - what
  - evidence-1
- id: role
  source: '0xecd91c77b98d507e3c20bac86d2541ecbdc881e3'
  file: contracts/SrcBridge.sol
  line: 291
  has: if (!hasRole(BRIDGE_OPERATOR_ROLE, validator)) revert InvalidValidatorSignature();
  says: and must belong to an operator
  for:
  - what
  - evidence-1
- id: operator
  call: '0xe80f92077131b9890599e418ae323de71ce1c35a'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0x7045adfe67d5f94dbfddcdb901e44bef55baacabb398c7cddda1bfd7620b1568'
  - '0x0eee2e82d76cb655f57bb1a4b62610020d69ff85'
  is: 'true'
  says: 0x0eee...ff85, which sends withdrawals, holds the operator role
  for:
  - what
  - notes
- id: own
  source: '0xecd91c77b98d507e3c20bac86d2541ecbdc881e3'
  file: contracts/SrcBridge.sol
  line: 321
  has: if (account != msg.sender) {
  says: when the account is the caller, no account signature is checked
  for:
  - what
  - evidence-2
  - justification
- id: pay
  source: '0xecd91c77b98d507e3c20bac86d2541ecbdc881e3'
  file: contracts/SrcBridge.sol
  line: 333
  has: IERC20(token).safeTransfer(address(recipient), amount);
  says: the withdrawal pays the token and amount in the request to the recipient
  for:
  - what
  - evidence-2
  - justification
- id: deposit
  source: '0xecd91c77b98d507e3c20bac86d2541ecbdc881e3'
  file: contracts/SrcBridge.sol
  line: 113
  has: IERC20(token).safeTransferFrom(msg.sender, address(this), amount);
  says: users deposit the tokens the bridge pools
  for:
  - whose
  - evidence-2
- id: paused
  call: '0xe80f92077131b9890599e418ae323de71ce1c35a'
  fn: paused()(bool)
  is: 'false'
  says: the bridge is not paused
  for:
  - notes
- id: admin
  storage: '0xe80f92077131b9890599e418ae323de71ce1c35a'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000076962391e8435f70e20753c09d0ceef31e58229e'
  says: the proxy admin that can upgrade the bridge
  for:
  - evidence-3
  - justification
  - action
sources:
- who: "parithosh:01a257ba-645f"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This bridge pools the tokens users deposit and pays a withdrawal request when a bridge operator either sends it or signs it with ECDSA; a request whose account is the caller needs no other signature. A quantum attacker who derives the operator key can withdraw any amount of the pool to itself.

## Evidence

- [_withdraw](https://etherscan.io/address/0xecd91c77b98d507e3c20bac86d2541ecbdc881e3#code) accepts a request from an operator, or one carrying an operator's ECDSA signature.
- A request whose account is the caller [pays the requested amount](https://etherscan.io/address/0xecd91c77b98d507e3c20bac86d2541ecbdc881e3#code) with no account signature and no balance check.
- The bridge is an [upgradeable proxy](https://etherscan.io/address/0xe80f92077131b9890599e418ae323de71ce1c35a#readProxyContract); its proxy admin can change the code.

## Reviewer notes

### Mechanism

Proxy 0xe80f9207 runs SrcBridge 0xecd91c77. withdraw (151-161) runs _withdraw (276-336): a caller without BRIDGE_OPERATOR_ROLE must supply a validator signature that OpenZeppelin ECDSA recovers to an operator (287-291). It decodes account, recipient, token and amount, refuses a used request, and only when account != msg.sender checks the account's or a session signer's signature (321-327); then it pays the token to the recipient (333). No balance is kept per account, so a request naming the caller as account and an operator signature is enough. The operator 0x0eee...ff85 is an account with no code and nonce 646. deposit (111-) pools users' tokens. Rated MEDIUM (exposure rubric, step 3): the fix is an upgrade by the proxy admin.

### Checks

- eth_getCode at block 26,600,000: 2,739 bytes
- EIP-1967 implementation slot at block 26,600,000: 0xecd91c77b98d507e3c20bac86d2541ecbdc881e3
- EIP-1967 admin slot at block 26,600,000: 0x76962391e8435f70e20753c09d0ceef31e58229e
- Sourcify/Blockscout for 0xe80f92077131b9890599e418ae323de71ce1c35a: verified, name TransparentUpgradeableProxy
- Sourcify/Blockscout for 0xecd91c77b98d507e3c20bac86d2541ecbdc881e3: verified, name SrcBridge
- value at block 26,600,000: 0.00 ETH + 2 priced tokens = $210,366
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
