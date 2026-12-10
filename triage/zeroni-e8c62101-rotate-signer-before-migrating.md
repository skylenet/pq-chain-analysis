---
id: zeroni-e8c62101-rotate-signer-before-migrating
format: 2
title: "Zeroni's whitelist mints stop when the voucher signer's account takes code"
status: candidate
severity: "INFORMATIONAL"
justification: "Breaks only if the voucher signer's account takes real code; the public mint takes no voucher."
category: "migration-notice"
pattern: PQ-19
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xe8c621015e7014e3323bab829abc8e8a7f421f83"
  name: "Zeroni"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe8c621015e7014e3323bab829abc8e8a7f421f83#code
  proxy_of:
  copies: 1
  family: "0x57a0a1effaf76ea1da188170cd14161dc714241cfa7e627b27ad06f048632a48"
  upgradeable: "no"
  admin: "0xaeacc629afd2f18a83dcb68fa97463e2ffa7839f"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: "liveness"
action: "A whitelisted buyer whose account takes code mints in the public phase instead."
evidence_level: "source"
checks:
- id: voucher-recover
  source: "0xe8c621015e7014e3323bab829abc8e8a7f421f83"
  file: contracts/Zeroni.sol
  lines: [273, 274]
  has: "return signer == voucherSigner;"
  says: a whitelist mint needs the stored voucherSigner's signature over the buyer, quantity and deadline
  for: [what, evidence-1]
- id: public-open
  call: "0xe8c621015e7014e3323bab829abc8e8a7f421f83"
  data: "0x7defb410"
  is: "0x000000000000000000000000000000000000000000000000000000006b0d9d80000000000000000000000000000000000000000000000000000000006b16d80000000000000000000000000000000000000000000000000006f05b59d3b2000000000000000000000000000000000000000000000000000000013e52b9abe000000000000000000000000000000000000000000000000000000000000000000a"
  says: the public phase runs from 1,796,054,400 to 1,796,659,200, so it is open at the block
  for: [what, justification]
- id: public-mint
  source: "0xe8c621015e7014e3323bab829abc8e8a7f421f83"
  file: contracts/Zeroni.sol
  lines: [123, 124]
  has: "function mintPublic(uint32 qty) external nonReentrant {"
  says: the public mint takes no signature
  for: [what, evidence-1, action]
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for: [what]
sources:
- who: "skylenet:T-01a25f62-47ed-75c4-8250-1a50dd6b1c07"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
- who: "CPerezz:01a257fe (post-snapshot scan, #465)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This drop mints whitelisted buyers against a voucher signed by its stored voucher signer, and the public phase without any signature. A voucher signer whose account takes real code is no longer recovered, so whitelist mints stop for those buyers until the signer rotates; the public mint, open at the block, keeps working.

## Evidence

- [_validVoucher](https://etherscan.io/address/0xe8c621015e7014e3323bab829abc8e8a7f421f83#code) requires the stored voucherSigner's signature; [mintPublic](https://etherscan.io/address/0xe8c621015e7014e3323bab829abc8e8a7f421f83#code) takes none, and the public phase is open at the block.

## Reviewer notes

### Mechanism

mintWhitelist and mintWhitelistFor check _validVoucher(buyer, maxQty, deadline, sig): the EIP-712 VOUCHER_TYPEHASH digest over buyer, max quantity and deadline must recover to the stored voucherSigner (ECDSA.tryRecover, so a malformed signature is just invalid). mintPublic and mintPublicFor mint against the public phase's wallet cap with no signature. At the block the public phase runs 1,796,054,400 to 1,796,659,200 (both around the block's 1,796,787,563 — the end passed before the block, the start well before; the whitelist phase was also set). A voucher signer whose account takes real code stops the whitelist path; the public path stays open. An EIP-7702 delegation still recovers.

### Checks

- Header facts at block 26,590,000; row 400 of the post-snapshot rows (#465 scan, #527 file, task #535), family `57a0a1ef`, 1 address of the sweep runs this code.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the verified source (task #535).
