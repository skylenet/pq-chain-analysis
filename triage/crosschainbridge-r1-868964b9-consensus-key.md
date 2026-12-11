---
id: crosschainbridge-r1-868964b9-consensus-key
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
  address: "0x868964b90589d1695c08cd54dcd44092929662f9"
  name: "CrossChainBridge_R1"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x868964b90589d1695c08cd54dcd44092929662f9#code
  proxy_of:
  copies: 1
  family:
  upgradeable:
  admin: "0x4069d8a3de3a72eca86ca5e0a4b94619085e7362"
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

- eth_getCode at block 26,600,000: 18,058 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() at block 26,600,000: 0x4069d8a3de3a72eca86ca5e0a4b94619085e7362
- Sourcify/Blockscout for 0x868964b90589d1695c08cd54dcd44092929662f9: verified, name CrossChainBridge_R1
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
