---
id: bridge-cc6001bd-validator-key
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
  address: "0xcc6001bda09619d89caf99d52ed1e70225028703"
  name: "Bridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xcc6001bda09619d89caf99d52ed1e70225028703#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 7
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

- eth_getCode at block 26,600,000: 4,565 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() and admin() at block 26,600,000: no answer
- Sourcify/Blockscout for 0xcc6001bda09619d89caf99d52ed1e70225028703: verified, name Bridge
- value at block 26,600,000: 0.01 ETH + 0 priced tokens = $7

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
