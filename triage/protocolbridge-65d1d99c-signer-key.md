---
id: protocolbridge-65d1d99c-signer-key
format: 2
title: ProtocolBridge pays out its token on one signer's ECDSA signature
status: candidate
severity: MEDIUM
justification: One forged signer key pays out the bridge's token; no upgrade, so the owner must move funds and redeploy.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x65d1d99c75ae49a9d79532930c6412038b6ca88c"
  name: "ProtocolBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x65d1d99c75ae49a9d79532930c6412038b6ca88c#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xf37fc019a09183080ddd73236d5d8a7632b0a338"
value:
  usd: 0
  whose: operator
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Move the token out with the owner's failsafe and deploy a bridge that checks post-quantum signatures.
evidence_level: source
checks:
- id: recover
  source: '0x65d1d99c75ae49a9d79532930c6412038b6ca88c'
  file: ProtocolBridge.sol
  line: 286
  has: address src = verifySignature(messageHash, signature);
  says: claim recovers the signature with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: match
  source: '0x65d1d99c75ae49a9d79532930c6412038b6ca88c'
  file: ProtocolBridge.sol
  line: 287
  has: 'require(signer == src, " claim: unauthorized");'
  says: the recovered address must be the stored signer
  for:
  - what
  - evidence-1
- id: pay
  source: '0x65d1d99c75ae49a9d79532930c6412038b6ca88c'
  file: ProtocolBridge.sol
  line: 288
  has: tokenSafeTransfer(token,_user,amount);
  says: a signed claim pays the bridge's token to the user and amount signed
  for:
  - what
  - evidence-2
  - justification
- id: fund
  source: '0x65d1d99c75ae49a9d79532930c6412038b6ca88c'
  file: ProtocolBridge.sol
  line: 264
  has: token.transferFrom(msg.sender,address(this),_amount);
  says: the owner funds the bridge with the token it pays out
  for:
  - whose
  - evidence-2
- id: setter
  source: '0x65d1d99c75ae49a9d79532930c6412038b6ca88c'
  file: ProtocolBridge.sol
  line: 313
  has: function setSigner(address _signer)public onlyOwner{
  says: the owner replaces the signer, with another ECDSA key
  for:
  - evidence-3
  - notes
- id: failsafe
  source: '0x65d1d99c75ae49a9d79532930c6412038b6ca88c'
  file: ProtocolBridge.sol
  line: 318
  has: function failsafe(address user,uint amount)public onlyOwner{
  says: the owner can move the token out without a signature
  for:
  - evidence-3
  - action
- id: noupgrade
  source: '0x65d1d99c75ae49a9d79532930c6412038b6ca88c'
  file: ProtocolBridge.sol
  line: 217
  has: contract ProtocolBridge is Ownable {
  says: the bridge inherits no upgrade mechanism
  for:
  - evidence-3
  - justification
sources:
- who: "parithosh:01a257ba-645f"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This bridge pays its token out to a user when one stored signer signs the user, amount and time with ECDSA; the owner funds it. A quantum attacker who derives the signer key can sign claims that pay out all the token the bridge holds.

## Evidence

- [claim](https://etherscan.io/address/0x65d1d99c75ae49a9d79532930c6412038b6ca88c#code) recovers the signature with ECDSA, requires the stored signer, and pays the signed amount.
- The [owner](https://etherscan.io/address/0x65d1d99c75ae49a9d79532930c6412038b6ca88c#code) funds the bridge through addToken and can take the token back with failsafe.
- The [bridge](https://etherscan.io/address/0x65d1d99c75ae49a9d79532930c6412038b6ca88c#code) has no upgrade; setSigner installs only another ECDSA key.

## Reviewer notes

### Mechanism

claim (ProtocolBridge.sol 279-291, any caller while not locked) hashes user, amount and time, refuses a hash used before, recovers the signature with ECDSA (286), requires signer (287) and transfers the bridge's token to the user (288). addToken (262-265) is how the owner funds it; failsafe (318) and setSigner (313) are onlyOwner; the contract inherits only Ownable. It holds no priced tokens at the block. Rated MEDIUM (exposure rubric, step 3): no upgrade; the fix is the owner moving the token out and a new contract.

### Checks

- eth_getCode at block 26,600,000: 4,643 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0xf37fc019a09183080ddd73236d5d8a7632b0a338
- Sourcify/Blockscout for 0x65d1d99c75ae49a9d79532930c6412038b6ca88c: verified, name ProtocolBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
