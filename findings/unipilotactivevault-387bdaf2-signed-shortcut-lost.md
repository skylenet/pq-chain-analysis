---
id: unipilotactivevault-387bdaf2-signed-shortcut-lost
format: 2
title: UnipilotActiveVault holders lose permit once their accounts take real code
status: confirmed
severity: INFORMATIONAL
justification: The permit accepts only an ECDSA signature, and governance can call init, so the path opens.
category: migration-notice
pattern: PQ-19
study: eip-8151-impact
as_of: 2026-11-18
block: 26438999
contract:
  address: '0x387bdaf2512d57fa3a999cc81fe257d2424105c9'
  name: UnipilotActiveVault
  code: verified
  code_url: https://etherscan.io/address/0x387bdaf2512d57fa3a999cc81fe257d2424105c9#code
  copies: 6
  family: 882cd9eb16e7ca003a96f44c667200a6
  upgradeable: 'no'
value:
  usd: 0
  basis: held
activity:
  txs_90d: 0
impact: liveness
action: Tell holders to call approve directly before moving their accounts to real code; permit stops working for
  them.
evidence_level: source
checks:
- id: permit-recover
  source: '0x387bdaf2512d57fa3a999cc81fe257d2424105c9'
  file: '@openzeppelin/contracts/drafts/ERC20Permit.sol'
  line: 57
  has: recover(hash, v, r, s);
  says: the permit signature is recovered with ECDSA
  for:
  - evidence-1
  - what
- id: permit-owner
  source: '0x387bdaf2512d57fa3a999cc81fe257d2424105c9'
  file: '@openzeppelin/contracts/drafts/ERC20Permit.sol'
  line: 58
  has: 'require(signer == owner, "ERC20Permit: invalid signature");'
  says: the recovery must equal the owner named in the call
  for:
  - action
  - evidence-1
  - justification
  - what
- id: approve-direct
  source: '0x387bdaf2512d57fa3a999cc81fe257d2424105c9'
  file: '@openzeppelin/contracts/token/ERC20/ERC20.sol'
  line: 134
  has: function approve(address spender, uint256 amount) public virtual override returns (bool) {
  says: approve grants the same allowance from the caller
  for:
  - action
  - what
- id: init-path
  source: '0x387bdaf2512d57fa3a999cc81fe257d2424105c9'
  file: contracts/UnipilotActiveVault.sol
  line: 90
  has: function init() external onlyGovernance {
  says: governance can still open the vault
  for:
  - evidence-2
  - justification
  - what
- id: no-supply
  call: '0x387bdaf2512d57fa3a999cc81fe257d2424105c9'
  fn: totalSupply()(uint256)
  is: 0
  says: no supply exists here at the block
  for:
  - evidence-2
  - what
sources:
- study: eip-8151-impact
  who: Claude (families read, judged from bytecode or placed by measured rules)
  date: 2026-11-19
  by: ai-assisted
  verdict: reported
reviews:
- who: r-387bdaf2-2, the row's refuter
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  note: agree, no objection
- who: reader-90, the reader who settled the row (also its author)
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  rating: INFORMATIONAL
  note: 're-rated: The vault''s ERC20Permit recovers the signer with ECDSA and requires it to equal the owner, and
    approve grants the same allowance from the caller. PQ-19 migration notice, severity moved from the study''s
    LOW to INFORMATIONAL. Correction from the refuter: deposit reverts until init runs, so the card now says the
    vault is dormant and that the factory governance key 0x1E38...3f94 can still call init to open it.'
- who: "reader-90"
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: ERC20Permit recovers with ECDSA and requires signer == owner (lines 57-58), approve (ERC20.sol line 134) grants the caller's allowance, and init (line 90) is the only way a holder can appear."
  claims: "c94b935650bc3ba3e6db7341ed0eda3fcb5306ab47b0821445deee1988731d9c"
related: []
---

## What happens

This vault's permit grants an allowance from an off-chain ECDSA signature, accepted only when it recovers to the owner in the call. No shares exist here and deposit reverts until init opens the vault; its governance key can call init, after which a migrated holder loses permit while approve works.

## Evidence

- [ERC20Permit.sol](https://etherscan.io/address/0x387bdaf2512d57fa3a999cc81fe257d2424105c9#code) recovers the permit signature and requires it to equal the owner named in the call.
- [UnipilotActiveVault.sol](https://etherscan.io/address/0x387bdaf2512d57fa3a999cc81fe257d2424105c9#code) opens the vault only through init, which its governance calls.

## Reviewer notes

### Mechanism

OpenZeppelin's ERC20Permit (drafts/ERC20Permit.sol lines 40-62) builds the EIP-712 digest, recovers the signer at line 57 and requires signer == owner at line 58. approve (ERC20.sol line 134) grants the same allowance from the caller. At this address totalSupply is 0 and deposit reverts until init() runs; init (UnipilotActiveVault.sol line 90) is onlyGovernance, and the governance key can still call it.

### Checks

- Header facts: this address alone, at block 26,438,999; 6 addresses run this code.
- Ruled out: an ERC-1271 path: the comparison is ECDSA recovery against the owner, with no signature check on that account.
- Ruled out: a direct path for the same act: approve (ERC20.sol line 134) grants the same allowance from the caller.
- Ruled out: a closed address: init (line 90) is open to governance, which can open the vault.
- Ruled out: a live path at the block: no shares exist here, so the card states the dormancy.

### History

- 2026-11-19: reported by study eip-8151-impact.
- 2026-12-14: reviewed again and rewritten from checks that were re-run.
