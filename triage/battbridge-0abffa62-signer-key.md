---
id: battbridge-0abffa62-signer-key
format: 2
title:
status: candidate
severity:
justification:
category:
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
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact:
action:
evidence_level:
sources:
- who: "skylenet:T-01a261e8-8d20-7160-bd8c-beb54c5406ad"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

TODO: what this contract does, where it trusts the signature, what goes wrong.

## Evidence

TODO: one fact that shows the problem, with a link.

## Reviewer notes

### Mechanism

TODO: the path through the code, for this contract.

### Checks

- eth_getCode at block 26,600,000: 1,963 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x5d77d9841612b499f012b683e1447a10c9b72919
- Sourcify/Blockscout for 0x0abffa6201ec261ec8aac0704e0a7f7c288df676: verified, name BattBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
