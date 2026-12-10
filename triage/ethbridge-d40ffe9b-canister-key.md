---
id: ethbridge-d40ffe9b-canister-key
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
  address: "0xd40ffe9bfcc977051029c01f0fd4c93f10ed6413"
  name: "EthBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xd40ffe9bfcc977051029c01f0fd4c93f10ed6413#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 6166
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

- eth_getCode at block 26,600,000: 15,392 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() and admin() at block 26,600,000: no answer
- Sourcify/Blockscout for 0xd40ffe9bfcc977051029c01f0fd4c93f10ed6413: verified, name EthBridge
- value at block 26,600,000: 0.00 ETH + 2 priced tokens = $6,166

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
