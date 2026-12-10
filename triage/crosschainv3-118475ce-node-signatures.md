---
id: crosschainv3-118475ce-node-signatures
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
  address: "0x118475cebe775092149fed7a3f71e7f268cf0db4"
  name: "CrosschainV3"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x118475cebe775092149fed7a3f71e7f268cf0db4#code
  proxy_of: "0xa13ca56c0853943d68828688a70d5837dc3dbb02"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0xd99a4d39fd865068da0e7018c1bb22eaff41c7d1"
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

- eth_getCode at block 26,600,000: 991 bytes
- EIP-1967 implementation slot at block 26,600,000: 0xa13ca56c0853943d68828688a70d5837dc3dbb02
- EIP-1967 admin slot at block 26,600,000: 0xd99a4d39fd865068da0e7018c1bb22eaff41c7d1
- Sourcify/Blockscout for 0x118475cebe775092149fed7a3f71e7f268cf0db4: verified, name CrosschainPorxy
- Sourcify/Blockscout for 0xa13ca56c0853943d68828688a70d5837dc3dbb02: verified, name CrosschainV3
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
