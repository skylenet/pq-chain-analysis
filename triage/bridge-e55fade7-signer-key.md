---
id: bridge-e55fade7-signer-key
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
  address: "0xe55fade7825ad88581507c51c9f1b33827aae5e8"
  name: "Bridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe55fade7825ad88581507c51c9f1b33827aae5e8#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x5510f178a57c4f4b456d747cdbfcd0a5b1b5473b"
value:
  usd: 886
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

- eth_getCode at block 26,600,000: 6,733 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x5510f178a57c4f4b456d747cdbfcd0a5b1b5473b
- Sourcify/Blockscout for 0xe55fade7825ad88581507c51c9f1b33827aae5e8: verified, name Bridge
- value at block 26,600,000: 0.57 ETH + 1 priced token = $886

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
