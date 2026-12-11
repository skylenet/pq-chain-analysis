---
id: ethteleportagent-e48537a2-signer-key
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
  address: "0xe48537a24c42b7a9ddc67beea9e95b44f8515417"
  name: "EthTeleportAgent"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe48537a24c42b7a9ddc67beea9e95b44f8515417#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xe97f919722226076442bd53a8c19825d179a5985"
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

- eth_getCode at block 26,600,000: 11,206 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0xe97f919722226076442bd53a8c19825d179a5985
- Sourcify/Blockscout for 0xe48537a24c42b7a9ddc67beea9e95b44f8515417: verified, name EthTeleportAgent
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
