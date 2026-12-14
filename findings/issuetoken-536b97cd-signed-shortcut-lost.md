---
id: issuetoken-536b97cd-signed-shortcut-lost
format: 2
title: IssueToken holders lose permit once their accounts take real code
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
  address: '0x536b97cdfeaded592dd187587a4f353059a3e79e'
  name: IssueToken
  code: verified
  code_url: https://etherscan.io/address/0x9918072e2541c3811316bb6223bdd12438098bc2#code
  proxy_of: '0x9918072e2541c3811316bb6223bdd12438098bc2'
  copies: 2
  family: a2c01f64f29f3aa18ec9917a02062db6
value:
  usd: 0
  basis: held
activity:
  txs_90d: 4
impact: liveness
action: Tell holders to call approve directly before moving their accounts to real code; permit stops working for
  them.
evidence_level: source
checks:
- id: permit-recover
  source: '0x9918072e2541c3811316bb6223bdd12438098bc2'
  file: '@openzeppelin/contracts/token/ERC20/extensions/ERC20Permit.sol'
  line: 61
  has: address signer = ECDSA.recover(hash, v, r, s);
  says: the permit signature is recovered with ECDSA
  for:
  - evidence-1
  - what
- id: permit-owner
  source: '0x9918072e2541c3811316bb6223bdd12438098bc2'
  file: '@openzeppelin/contracts/token/ERC20/extensions/ERC20Permit.sol'
  line: 62
  has: if (signer != owner) {
  says: the recovery must equal the owner named in the call
  for:
  - action
  - evidence-1
  - justification
  - what
- id: approve-direct
  source: '0x9918072e2541c3811316bb6223bdd12438098bc2'
  file: '@openzeppelin/contracts/token/ERC20/ERC20.sol'
  line: 132
  has: function approve(address spender, uint256 value) public virtual returns (bool) {
  says: approve grants the same allowance from the caller
  for:
  - action
  - evidence-2
  - justification
  - what
- id: supply
  call: '0x536b97cdfeaded592dd187587a4f353059a3e79e'
  fn: totalSupply()(uint256)
  is: '210000000000000000000000000'
  says: the token has a supply at the block
  for:
  - notes
sources:
- study: eip-8151-impact
  who: Claude (families read, judged from bytecode or placed by measured rules)
  date: 2026-11-19
  by: ai-assisted
  verdict: reported
reviews:
- who: r-536b97cd, the row's refuter
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  note: agree, no objection
- who: reader-90, the reader who settled the row (also its author)
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  rating: INFORMATIONAL
  note: 're-rated: A proxy over an IssueToken implementation whose ERC20Permit recovers the signer with ECDSA and
    requires it to equal the owner; approve grants the same allowance from the caller. PQ-19 migration notice, severity
    moved from the study''s LOW to INFORMATIONAL. The refuter agreed: the permit is reachable through the proxy,
    there is no ERC-1271 path, and the token holds a supply at the block.'
- who: "reader-90"
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: ERC20Permit recovers with ECDSA and requires signer == owner (lines 61-62), and approve (ERC20.sol line 132) grants the same allowance from the caller."
  claims: "6faf59711f74de4fffdba1abf25cc78eea1be7e28b44f23fffd5a0974636564a"
related: []
---

## What happens

This token's permit grants an allowance from an off-chain ECDSA signature, accepted only when it recovers to the owner named in the call. A holder whose account takes real code recovers nothing, so permit stops working; approve, a direct call, still works.

## Evidence

- [ERC20Permit.sol](https://etherscan.io/address/0x9918072e2541c3811316bb6223bdd12438098bc2#code) recovers the permit signature with ECDSA and reverts unless it equals the owner named in the call.
- [ERC20.sol](https://etherscan.io/address/0x9918072e2541c3811316bb6223bdd12438098bc2#code) approves from the caller with no signature, so a holder keeps the direct path.

## Reviewer notes

### Mechanism

The proxy runs the IssueToken implementation 0x9918072e2541c3811316bb6223bdd12438098bc2, which inherits OpenZeppelin's ERC20Permit. permit (ERC20Permit.sol lines 44-67) builds the EIP-712 digest, recovers the signer at line 61 and reverts unless signer == owner at line 62. approve (ERC20.sol line 132) calls _approve(_msgSender(), spender, value) with no signature. The token's total supply is 2.1e26 at the block.

### Checks

- Header facts: this address alone, at block 26,438,999; 2 addresses run this code.
- Ruled out: an ERC-1271 path: the comparison is the ECDSA recovery against the owner, with no signature check on that account.
- Ruled out: a direct path for the same act: approve (ERC20.sol line 132) grants the same allowance from the caller.
- Ruled out: a closed path: the token has a supply at the block.
- Ruled out: a fault usable today: the permit only moves the owner's own allowance.

### History

- 2026-11-19: reported by study eip-8151-impact.
- 2026-12-14: reviewed again and rewritten from checks that were re-run.
