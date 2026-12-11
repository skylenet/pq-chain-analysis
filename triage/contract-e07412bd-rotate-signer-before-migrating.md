---
id: contract-e07412bd-rotate-signer-before-migrating
format: 2
title: "Whitelist mints stop if the voucher signer's key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the voucher signer's account takes real code; the owner can set another signer.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xe07412bd08d03553345ed0831b4d3aff62f43c1a"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xe07412bd08d03553345ed0831b4d3aff62f43c1a#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xaeacc629afd2f18a83dcb68fa97463e2ffa7839f"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh voucher signer with setVoucherSigner before the current signer key's account takes real code."
evidence_level: bytecode
sources:
- who: "CPerezz:01a257fe (post-snapshot scan, #465)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
  rating: INFORMATIONAL
- who: "skylenet:T-01a261d8-cdfb-7694-8f39-e9ea814d49bd"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This NFT sale mints whitelist tokens only with a voucher signed by its voucher signer key, recovered with ECDSA. If that key's account takes real code, whitelist mints stop until the owner sets another signer; the public mint still works.

## Evidence

- [The code](https://etherscan.io/address/0xe07412bd08d03553345ed0831b4d3aff62f43c1a#code) STATICCALLs precompile 1 at offset 0x57c1 and requires the recovered voucher signer to equal the stored signer in slot 0x1a (compared at 0x48db).
- [The contract](https://etherscan.io/address/0xe07412bd08d03553345ed0831b4d3aff62f43c1a#readContract) names its voucher signer, a plain key, and an owner who alone can replace it.

## Reviewer notes

### Mechanism

The code is unverified. mintWhitelist (0xf9848cf2) and mintWhitelistNative (0x33ac13ac) build an EIP-712 voucher digest and call the ECDSA helper at 0x57c1, which STATICCALLs precompile 1 (0x57b6-0x57c1). The recovered address is compared with slot 0x1a (PUSH1 1a; SLOAD at 0x48c3; the masked comparison at 0x48d9-0x48db); voucherSigner() answers the same address. setVoucherSigner (0xaf6e40d0) writes it and reverts OwnableUnauthorizedAccount for anyone but owner() (0xaeacc629afd2f18a83dcb68fa97463e2ffa7839f). Under EIP-8151 a signer whose account has real code is not recovered, so whitelist mints stop.

### Checks

- Header facts at block 26,590,000; row 601 of the post-snapshot rows (#465, task #1437), family 0xb2e34a7e.
- totalMinted() is 1 and MAX_SUPPLY() is 3333: the whitelist mint is live.
- The voucher signer 0xe1d0...00de has no code and nonce 0; the owner is a plain key.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the bytecode at the block (task #1437).

