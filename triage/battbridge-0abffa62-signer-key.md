---
id: battbridge-0abffa62-signer-key
format: 2
title: BattBridge mints BATT on its admin key's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the admin key mints unbacked BATT; the fix is a new deployment users move to.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x0abffa6201ec261ec8aac0704e0a7f7c288df676"
  name: "BattBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x0abffa6201ec261ec8aac0704e0a7f7c288df676#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x5d77d9841612b499f012b683e1447a10c9b72919"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Move users to a new bridge that checks post-quantum signatures.
evidence_level: source
checks:
- id: recover
  source: '0x0abffa6201ec261ec8aac0704e0a7f7c288df676'
  file: contracts/BattBridge.sol
  line: 36
  has: address signatory = ecrecover(digest, v, r, s);
  says: claim recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: match
  source: '0x0abffa6201ec261ec8aac0704e0a7f7c288df676'
  file: contracts/BattBridge.sol
  line: 37
  has: require(signatory == admin, "Invalid signatory");
  says: the recovered address must be the signer it keeps in storage
  for:
  - what
  - evidence-1
- id: setter
  source: '0x0abffa6201ec261ec8aac0704e0a7f7c288df676'
  file: contracts/BattBridge.sol
  line: 24
  has: function setAdmin
  says: setAdmin changes the signer
  for:
  - justification
  - notes
- id: signer
  call: '0x0abffa6201ec261ec8aac0704e0a7f7c288df676'
  fn: admin()(address)
  is: '0xf287c5566bf2cbcba93c5ce123c54a1c02c64fe4'
  says: The signer it keeps in storage is 0xf287c5566bf2cbcba93c5ce123c54a1c02c64fe4 at the block
  for:
  - what
  - notes
- id: signer-code
  code: '0xf287c5566bf2cbcba93c5ce123c54a1c02c64fe4'
  is: empty
  says: 'the signer''s account has no code: an ECDSA key controls it'
  for:
  - notes
- id: mint
  source: '0x0abffa6201ec261ec8aac0704e0a7f7c288df676'
  file: contracts/BattBridge.sol
  line: 39
  has: batt.mint(to, amount);
  says: a claim mints BATT to the named address
  for:
  - what
  - evidence-1
sources:
- who: "skylenet:T-01a261e8-8d20-7160-bd8c-beb54c5406ad"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge mints Battle Token to any address once its admin key signs the claim with ECDSA. It holds nothing. Forging the admin key mints unbacked BATT that dilutes holders.

## Evidence

- [claim](https://etherscan.io/address/0x0abffa6201ec261ec8aac0704e0a7f7c288df676#code) recovers the signature with ecrecover, requires the stored admin key and mints BATT to the named address.
- [setAdmin](https://etherscan.io/address/0x0abffa6201ec261ec8aac0704e0a7f7c288df676#code) is onlyOwner, so only the current key rotates.
- The [BATT token](https://etherscan.io/token/0x7e32E468fBCa1BbC85736028c284968f391Adbac) the bridge mints is live.

## Reviewer notes

### Mechanism

claim (contracts/BattBridge.sol 32-41) is open to any caller: it builds the EIP-712 digest over (to, amount), recovers the signature with ecrecover (36) and requires the stored admin key (37), then mints BATT to to (39). setAdmin (24-26) is onlyOwner (0x5d77d984) and installs another ECDSA key. At block 26,600,000 the bridge holds nothing and has seen no calls in 90 days. The code is immutable: no proxy, no upgrade selector. Rated MEDIUM (exposure rubric, step 3): the fix is a new deployment users move to.

### Checks

- eth_getCode at block 26,600,000: 1,963 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x5d77d9841612b499f012b683e1447a10c9b72919
- Sourcify/Blockscout for 0x0abffa6201ec261ec8aac0704e0a7f7c288df676: verified, name BattBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- The bridge holds about $0; the exposure is the unbacked minting of BATT.
- setAdmin installs another ECDSA key; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
