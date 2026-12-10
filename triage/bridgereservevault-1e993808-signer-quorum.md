---
id: bridgereservevault-1e993808-signer-quorum
format: 2
title:
status: candidate
severity:
justification:
category:
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x1e993808a6c21647b477bf58f3569a6acd3b084e"
  name: "BridgeReserveVault"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x1e993808a6c21647b477bf58f3569a6acd3b084e#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xf7761357f9ad72ac90e31613af89ddd1a6027cf3"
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

- eth_getCode at block 26,600,000: 11,055 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0xf7761357f9ad72ac90e31613af89ddd1a6027cf3
- Sourcify/Blockscout for 0x1e993808a6c21647b477bf58f3569a6acd3b084e: verified, name BridgeReserveVault
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
