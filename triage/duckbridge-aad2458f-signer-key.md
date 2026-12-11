---
id: duckbridge-aad2458f-signer-key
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
  address: "0xaad2458f2a279accd9f6d11fb991369f83a47b07"
  name: "DuckBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xaad2458f2a279accd9f6d11fb991369f83a47b07#code
  proxy_of:
  copies: 1
  family:
  upgradeable:
  admin: "0xd408edf30ddeddea353accb987198129e95b9207"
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

- eth_getCode at block 26,600,000: 9,252 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() at block 26,600,000: 0xd408edf30ddeddea353accb987198129e95b9207
- Sourcify/Blockscout for 0xaad2458f2a279accd9f6d11fb991369f83a47b07: verified, name DuckBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
