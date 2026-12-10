---
id: crosschain-0bbc02ef-node-signatures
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
  address: "0x0bbc02ef7ce79a820b7edda8d5d409ae7615e636"
  name: "Crosschain"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x0bbc02ef7ce79a820b7edda8d5d409ae7615e636#code
  proxy_of: "0xde9305c7489d9f05aa96931b3e9c7ac19aae246c"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x2a9da57ee6e79bb17b90d122f49785917d24dfd9"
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

- eth_getCode at block 26,600,000: 960 bytes
- EIP-1967 implementation slot at block 26,600,000: 0xde9305c7489d9f05aa96931b3e9c7ac19aae246c
- EIP-1967 admin slot at block 26,600,000: 0x2a9da57ee6e79bb17b90d122f49785917d24dfd9
- Sourcify/Blockscout for 0x0bbc02ef7ce79a820b7edda8d5d409ae7615e636: verified, name CrossChainProxy
- Sourcify/Blockscout for 0xde9305c7489d9f05aa96931b3e9c7ac19aae246c: verified, name Crosschain
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
