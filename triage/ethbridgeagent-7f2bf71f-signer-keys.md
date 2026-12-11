---
id: ethbridgeagent-7f2bf71f-signer-keys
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
  address: "0x7f2bf71fd749bf82f1897f2c421f636eb943de9e"
  name: "ETHBridgeAgent"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x7f2bf71fd749bf82f1897f2c421f636eb943de9e#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xd020f2160cef2e4d70431c2f3bba506ea6a618d4"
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

- eth_getCode at block 26,600,000: 10,036 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0xd020f2160cef2e4d70431c2f3bba506ea6a618d4
- Sourcify/Blockscout for 0x7f2bf71fd749bf82f1897f2c421f636eb943de9e: verified, name ETHBridgeAgent
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
