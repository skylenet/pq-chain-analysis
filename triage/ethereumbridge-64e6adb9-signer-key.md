---
id: ethereumbridge-64e6adb9-signer-key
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
  address: "0x64e6adb9dcb0455df01c16552a1e7cbdb2730962"
  name: "EthereumBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x64e6adb9dcb0455df01c16552a1e7cbdb2730962#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xa77f3dfa23b6c0e64539307203d94b40b5bca995"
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
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-11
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

- eth_getCode at block 26,600,000: 4,595 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0xa77f3dfa23b6c0e64539307203d94b40b5bca995
- Sourcify/Blockscout for 0x64e6adb9dcb0455df01c16552a1e7cbdb2730962: verified, name EthereumBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
