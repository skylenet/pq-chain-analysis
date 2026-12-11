---
id: bridgemanager-189d2ea2-owner-key
format: 2
title: Stacks NFT bridge mints on its owner key's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the owner key mints unbacked collection NFTs; the fix is a new deployment users move to.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x189d2ea2cf7e0073b29dd5e5108d337cef6841ce"
  name: "BridgeManager"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x189d2ea2cf7e0073b29dd5e5108d337cef6841ce#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x1036b547817bbe71de0c68de6116f63cf3218d77"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Move users to a new bridge that checks post-quantum signatures.
evidence_level: source
checks:
- id: recover
  source: '0x189d2ea2cf7e0073b29dd5e5108d337cef6841ce'
  file: contracts/BridgeManager.sol
  line: 44
  has: (address signer, ) = ECDSA.tryRecover(msgHash, signature);
  says: bridge2Eth recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: setter
  selector: '0x189d2ea2cf7e0073b29dd5e5108d337cef6841ce'
  fn: transferOwnership(address)
  says: the code has transferOwnership
  for:
  - justification
  - notes
- id: pay
  source: '0x189d2ea2cf7e0073b29dd5e5108d337cef6841ce'
  file: contracts/BridgeManager.sol
  line: 58
  has: collection.mint(msg.sender, tokenId);
  says: a signed bridge2Eth mints the collection NFT to the caller
  for:
  - what
  - evidence-2
sources:
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge mints a collection's NFT to any caller once its owner key signs the bridge-in voucher with ECDSA. Forging the owner key mints unbacked NFTs that dilute the collections.

## Evidence

- [bridge2Eth](https://etherscan.io/address/0x189d2ea2cf7e0073b29dd5e5108d337cef6841ce#code) recovers the signature with ECDSA and requires the owner, then mints the NFT to the caller.
- The [mint](https://etherscan.io/address/0x189d2ea2cf7e0073b29dd5e5108d337cef6841ce#code) is the only step after the signature check and the fee.
- [transferOwnership](https://etherscan.io/address/0x189d2ea2cf7e0073b29dd5e5108d337cef6841ce#code) installs another ECDSA key.

## Reviewer notes

### Mechanism

bridge2Eth (contracts/BridgeManager.sol 40-59) is open to any caller: it recovers the voucher signature with ECDSA (44) and requires owner() (46), refunds the unused fee (52), pays the fee (54) and mints the collection NFT to the caller (58). transferOwnership installs another ECDSA key. At block 26,600,000 the bridge has seen no calls in 90 days and holds no priced value; the collections' holders bear the dilution. The code is immutable: no proxy, no upgrade selector. Rated MEDIUM (exposure rubric, step 3): the fix is a new deployment users move to.

### Checks

- eth_getCode at block 26,600,000: 12,914 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x1036b547817bbe71de0c68de6116f63cf3218d77
- Sourcify/Blockscout for 0x189d2ea2cf7e0073b29dd5e5108d337cef6841ce: verified, name BridgeManager
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- The bridge holds no priced value at block 26,600,000; the exposure is the unbacked minting of collection NFTs.
- transferOwnership installs another ECDSA key; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
