---
id: cosmosbridge-e4e22a52-validator-key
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
  address: "0xe4e22a524f2b104cb71fb154f72736bd02722ff4"
  name: "CosmosBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe4e22a524f2b104cb71fb154f72736bd02722ff4#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x046948af48678ab4ab478a3732ca6ab21b13513a"
value:
  usd: 839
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

- eth_getCode at block 26,600,000: 10,283 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x046948af48678ab4ab478a3732ca6ab21b13513a
- Sourcify/Blockscout for 0xe4e22a524f2b104cb71fb154f72736bd02722ff4: verified, name CosmosBridge
- value at block 26,600,000: 0.00 ETH + 1 priced token = $839

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
