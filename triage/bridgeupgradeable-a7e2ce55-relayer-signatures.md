---
id: bridgeupgradeable-a7e2ce55-relayer-signatures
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
  address: "0xa7e2ce557980618253d9dafdedb27ecce2f82167"
  name: "BridgeUpgradeable"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xa7e2ce557980618253d9dafdedb27ecce2f82167#code
  proxy_of: "0xbd6bcac46246a7cc2308e0ae87f7794f96e33aaf"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0xf70b2473e7808edaea4a5cea95996a9b1843d96c"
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

- eth_getCode at block 26,600,000: 2,124 bytes
- EIP-1967 implementation slot at block 26,600,000: 0xbd6bcac46246a7cc2308e0ae87f7794f96e33aaf
- EIP-1967 admin slot at block 26,600,000: 0xf70b2473e7808edaea4a5cea95996a9b1843d96c
- Sourcify/Blockscout for 0xa7e2ce557980618253d9dafdedb27ecce2f82167: verified, name TransparentUpgradeableProxy
- Sourcify/Blockscout for 0xbd6bcac46246a7cc2308e0ae87f7794f96e33aaf: verified, name BridgeUpgradeable
- value at block 26,600,000: 0.00 ETH + 1 priced token = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
