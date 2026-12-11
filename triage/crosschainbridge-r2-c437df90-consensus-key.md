---
id: crosschainbridge-r2-c437df90-consensus-key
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
  address: "0xc437df90b37c1db6657339e31bfe54627f0e7181"
  name: "CrossChainBridge_R2"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc437df90b37c1db6657339e31bfe54627f0e7181#code
  proxy_of: "0x85ea08796eb66820379039cab034722e69e4e16c"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x6a4ae724394147117832879f5f5c88608f448ad9"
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

- eth_getCode at block 26,600,000: 2,141 bytes
- EIP-1967 implementation slot at block 26,600,000: 0x85ea08796eb66820379039cab034722e69e4e16c
- EIP-1967 admin slot at block 26,600,000: 0x6a4ae724394147117832879f5f5c88608f448ad9
- Sourcify/Blockscout for 0xc437df90b37c1db6657339e31bfe54627f0e7181: verified, name TransparentUpgradeableProxy
- Sourcify/Blockscout for 0x85ea08796eb66820379039cab034722e69e4e16c: verified, name CrossChainBridge_R2
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
