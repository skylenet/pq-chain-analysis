---
id: pendleconcretelbtcsy-e11a6f05-signed-shortcut-lost
format: 2
title: Pendle LBTC SY holders lose permit once their accounts take real code
status: confirmed
severity: INFORMATIONAL
justification: Permit stops once a holder's account takes real code, but approve grants the same allowance, so nothing
  is locked.
category: migration-notice
pattern: PQ-19
study: eip-8151-impact
as_of: 2026-11-18
block: 26438999
contract:
  address: '0xe11a6f0502d70ca611668f7cafd87a0bc28970b7'
  name: PendleConcreteLBTCSY
  code: verified
  code_url: https://etherscan.io/address/0x04b3f3e1c07fccea1f37d9fc4c9548a22cada698#code
  proxy_of: '0x04b3f3e1c07fccea1f37d9fc4c9548a22cada698'
  copies: 1
  upgradeable: 'yes'
  admin: '0xa28c08f165116587d4f3e708743b4dee155c5e64'
value:
  usd: 0
  basis: held
activity: {}
impact: liveness
action: Tell holders to call approve directly before moving their accounts to real code; permit stops working for
  them.
evidence_level: source
checks:
- id: permit-recover
  source: '0x04b3f3e1c07fccea1f37d9fc4c9548a22cada698'
  file: contracts/sy/contracts/core/erc20/PendleERC20PermitUpg.sol
  line: 51
  has: address signer = ECDSA.recover(hash, v, r, s);
  says: the permit signature is recovered with ECDSA
  for:
  - evidence-1
  - what
- id: permit-owner
  source: '0x04b3f3e1c07fccea1f37d9fc4c9548a22cada698'
  file: contracts/sy/contracts/core/erc20/PendleERC20PermitUpg.sol
  line: 52
  has: 'require(signer == owner, "ERC20Permit: invalid signature");'
  says: the recovery must equal the owner named in the call
  for:
  - action
  - evidence-1
  - justification
  - what
- id: approve-direct
  source: '0x04b3f3e1c07fccea1f37d9fc4c9548a22cada698'
  file: contracts/sy/contracts/core/erc20/PendleERC20Upg.sol
  line: 144
  has: function approve(address spender, uint256 amount) external virtual override returns (bool) {
  says: approve grants the same allowance from the caller
  for:
  - action
  - evidence-2
  - justification
  - what
- id: supply
  call: '0xe11a6f0502d70ca611668f7cafd87a0bc28970b7'
  fn: totalSupply()(uint256)
  is: '4383164445421'
  says: the token has a supply at the block
  for:
  - notes
sources:
- study: eip-8151-impact
  who: Claude (families read, judged from bytecode or placed by measured rules; active ones replayed on real transactions)
  date: 2026-11-19
  by: ai-assisted
  verdict: reported
  rating: LOW
reviews:
- who: r-e11a6f05, the row's refuter
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  note: agree, no objection
- who: reader-90, the reader who settled the row (also its author)
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  rating: INFORMATIONAL
  note: 're-rated: A proxy over the PendleConcreteLBTCSY implementation, whose PendleERC20PermitUpg recovers the
    signer with ECDSA and requires it to equal the owner; approve grants the same allowance from the caller. PQ-19
    migration notice, severity moved from the study''s LOW to INFORMATIONAL. The refuter agreed: a valid signature
    over the proxy''s own domain executes, another owner is refused, no ERC-1271 exists, and approve sets the same
    allowance from a caller with real code.'
- who: "reader-90"
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: PendleERC20PermitUpg recovers with ECDSA and requires signer == owner (lines 51-52); approve (PendleERC20Upg.sol line 144) grants the same allowance from the caller."
  claims: "6cb6260c2329758be08d5db72802a125981d5eb7c1553b59bb8536a40d1d0f4c"
related: []
---

## What happens

This token's permit grants an allowance from an off-chain ECDSA signature, accepted only when it recovers to the owner named in the call. A holder whose account takes real code recovers nothing, so permit stops working; approve, a direct call, still works.

## Evidence

- [PendleERC20PermitUpg.sol](https://etherscan.io/address/0x04b3f3e1c07fccea1f37d9fc4c9548a22cada698#code) recovers the permit signature with ECDSA and requires it to equal the owner named in the call.
- [PendleERC20Upg.sol](https://etherscan.io/address/0x04b3f3e1c07fccea1f37d9fc4c9548a22cada698#code) approves from the caller with no signature, so a holder keeps the direct path.

## Reviewer notes

### Mechanism

The proxy runs the PendleConcreteLBTCSY implementation 0x04b3f3e1c07fccea1f37d9fc4c9548a22cada698, which inherits PendleERC20PermitUpg. permit (lines 45-55) builds the EIP-712 digest, recovers the signer at line 51 and requires signer == owner at line 52. approve (PendleERC20Upg.sol line 144) calls _approve(_msgSender(), spender, amount) with no signature. The token's supply is 4.383e12 at the block.

### Checks

- Header facts: this address alone, at block 26,438,999.
- Ruled out: an ERC-1271 path: the comparison is ECDSA recovery against the owner, with no signature check on that account.
- Ruled out: a direct path for the same act: approve (PendleERC20Upg.sol line 144) grants the same allowance from the caller.
- Ruled out: a closed path: the token has a supply at the block.
- Ruled out: a fault usable today: the permit only moves the owner's own allowance.

### History

- 2026-11-19: reported by study eip-8151-impact.
- 2026-12-14: reviewed again and rewritten from checks that were re-run.
