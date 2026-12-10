---
id: bridgeeth-4b301fb9-signer-quorum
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
  address: "0x4b301fb979a50a8350b9f7fd4f6bed8774a5c3f8"
  name: "BridgeEth"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x4b301fb979a50a8350b9f7fd4f6bed8774a5c3f8#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x003d2b17a8b616d0a0fa6fd9e304dd8b083cf159"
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

- eth_getCode at block 26,600,000: 12,481 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x003d2b17a8b616d0a0fa6fd9e304dd8b083cf159
- Sourcify/Blockscout for 0x4b301fb979a50a8350b9f7fd4f6bed8774a5c3f8: verified, name BridgeEth
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
