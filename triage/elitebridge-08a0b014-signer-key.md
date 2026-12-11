---
id: elitebridge-08a0b014-signer-key
format: 2
title: EliteBridge pays approved tokens on its signer key's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the signer key drains the approved tokens deposited; the fix is the key signing them to a new bridge.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5"
  name: "EliteBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x6bcff4e32cac3b8a1a96ab427a5b7a4366b8ccda"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Move users to a new bridge that checks post-quantum signatures; the owner can move the tokens out.
evidence_level: source
checks:
- id: recover
  source: '0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5'
  file: EliteBridge.sol
  line: 290
  has: address src = verifySignature(messageHash, signature);
  says: claim recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: match
  source: '0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5'
  file: EliteBridge.sol
  line: 291
  has: 'require(signer == src, " claim: unauthorized");'
  says: the recovered address must be the signer it keeps in storage
  for:
  - what
  - evidence-1
- id: setter
  source: '0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5'
  file: EliteBridge.sol
  line: 317
  has: function setSigner
  says: setSigner changes the signer
  for:
  - justification
  - notes
- id: signer
  call: '0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5'
  fn: signer()(address)
  is: '0xacca983a7c948fc832fcf887a1fe5498d64f0798'
  says: The signer it keeps in storage is 0xacca983a7c948fc832fcf887a1fe5498d64f0798 at the block
  for:
  - what
  - notes
- id: signer-code
  code: '0xacca983a7c948fc832fcf887a1fe5498d64f0798'
  is: empty
  says: 'the signer''s account has no code: an ECDSA key controls it'
  for:
  - notes
- id: dep
  source: '0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5'
  file: EliteBridge.sol
  line: 275
  has: IERC20(_tokenAddress).transferFrom(msg.sender,address(this),_amount);
  says: deposit pulls the user's own tokens into the bridge
  for:
  - whose
  - what
- id: pay
  source: '0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5'
  file: EliteBridge.sol
  line: 292
  has: IERC20(_tokenAddress).transfer(_user,amount);
  says: a signed claim pays the named user from the pool
  for:
  - what
  - evidence-2
- id: lock
  call: '0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5'
  fn: lockStatus()(bool)
  is: false
  says: lockStatus is false at the block, so deposit and claim run
  for:
  - what
  - notes
- id: rescue
  source: '0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5'
  file: EliteBridge.sol
  lines:
  - 322
  - 330
  has: IERC20(tokenAddress).transfer(user,amount);
  says: failsafe lets the owner move any token's balance, or ETH, out
  for:
  - action
  - notes
- id: no-eth
  call: '0xca11bde05977b3631167028862be2a173976ca11'
  fn: getEthBalance(address)(uint256)
  args:
  - '0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5'
  is: 0
  says: The bridge holds 0 ETH at the block
  for:
  - what
  - notes
sources:
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge pays owner-approved tokens out on its stored signer's ECDSA signature, to any caller holding a signed claim. It holds no ETH now. Forging the signer key drains whatever approved tokens are deposited.

## Evidence

- [claim](https://etherscan.io/address/0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5#code) recovers the signature with ECDSA and requires the stored signer.
- A valid claim [transfers](https://etherscan.io/address/0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5#code) the pool's tokens to the named user.
- [deposit](https://etherscan.io/address/0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5#code) pulls the user's own tokens in once the owner approves the token.

## Reviewer notes

### Mechanism

deposit (EliteBridge.sol 272-280) pulls an owner-approved token from the user (275). claim (282-295) is open to any caller while lockStatus is false (242) and the token is approved (247): it refuses an expired (285) or reused (287) signature, recovers the signature over (user, token, amount, time) with ECDSA (304) and requires the stored signer (0xacca983a, a plain account) (291), then pays the named user (292). setSigner (317) is onlyOwner and installs another ECDSA key. failsafe (322-330) lets the owner move any token's balance, or ETH, out — the way to fund a new deployment. At block 26,600,000 the bridge holds no ETH and the lock is open. The code is immutable: no proxy, no upgrade selector. The pool's only exits are signer-approved claims and the owner's failsafe, so the fix is a new deployment the owner funds. Rated MEDIUM (exposure rubric, step 3): a new deployment, the owner acting.

### Checks

- eth_getCode at block 26,600,000: 5,275 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x6bcff4e32cac3b8a1a96ab427a5b7a4366b8ccda
- Sourcify/Blockscout for 0x08a0b014d4ee03cc1ebbbd59e37e6abee2ecc6c5: verified, name EliteBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Holds about $0 at block 26,600,000 (no ETH, no priced tokens); tokens deposited later are exposed the same way.
- setSigner installs another ECDSA key; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
