---
id: ectrollbridge-7138a876-signer-key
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
  address: "0x7138a87697d75e7014bcf9b6985f2ca053afeab4"
  name: "ECTrollBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x7138a87697d75e7014bcf9b6985f2ca053afeab4#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xd4afb7e4b3fc6c47077cf3f10aa502a58ded667f"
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

- eth_getCode at block 26,600,000: 5,221 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0xd4afb7e4b3fc6c47077cf3f10aa502a58ded667f
- Sourcify/Blockscout for 0x7138a87697d75e7014bcf9b6985f2ca053afeab4: verified, name ECTrollBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
