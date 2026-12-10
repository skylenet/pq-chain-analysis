---
id: bridge-8677edaa-signer-key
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
  address: "0x8677edaa374b7a47ff0093947aabe4acbb2d4538"
  name: "Bridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x8677edaa374b7a47ff0093947aabe4acbb2d4538#code
  proxy_of: "0x41fac7566fb2d3ee6a593ebc920357a6aab9be6d"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0xd94631fccc25222075acfc82aa4e64c4fb397760"
value:
  usd: 1211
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

- eth_getCode at block 26,600,000: 163 bytes
- EIP-1967 implementation slot at block 26,600,000: 0x41fac7566fb2d3ee6a593ebc920357a6aab9be6d
- EIP-1967 admin slot empty; the implementation has an upgrade function; owner() at block 26,600,000: 0xd94631fccc25222075acfc82aa4e64c4fb397760
- the verified source of 0x41fac7566fb2d3ee6a593ebc920357a6aab9be6d can upgrade: _authorizeUpgrade in Bridge does not always revert
- Sourcify/Blockscout for 0x8677edaa374b7a47ff0093947aabe4acbb2d4538: verified, name ERC1967Proxy
- Sourcify/Blockscout for 0x41fac7566fb2d3ee6a593ebc920357a6aab9be6d: verified, name Bridge
- value at block 26,600,000: 0.00 ETH + 1 priced token = $1,211

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
