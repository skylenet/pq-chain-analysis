---
id: contract-ebaa93de-rotate-signer-before-migrating
format: 2
title: Desk framework's firm quotes stop verifying if a maker's key takes code
status: candidate
severity: INFORMATIONAL
justification: The makers' word keys are stored per desk and replaceable, so a holder re-keys before its account takes code.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xebaa93deb22598882534ca2540aa9b136f48f100"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xebaa93deb22598882534ca2540aa9b136f48f100#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action:
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0xebaa93deb22598882534ca2540aa9b136f48f100"
  has: 0391909116929190602081600481875afa90
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: quote-shape
  selector: "0xebaa93deb22598882534ca2540aa9b136f48f100"
  fn: quoteFirm(address,address,(uint256,uint256,address),bytes,uint256,bytes,address,address)
  says: the code takes firm quotes with two signatures beside BadSignature and QuoteUsed guards, and setWordKey stores a key per desk
  for: [what]
- id: upgrade-shape
  selector: "0xebaa93deb22598882534ca2540aa9b136f48f100"
  fn: proxiableUUID()
  says: the contract is a UUPS-style proxy implementation with its own upgradeToAndCall(address,bytes32,bytes)
  for: [upgradeable, notes]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L468
  says: the post-snapshot bytecode sweep found this account comparing an ecrecover result with a stored address
  for: [what]
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for: [what]
sources:
- who: "skylenet:T-01a25f62-501b-7426-8751-299c03618695 (Claude)"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

An unverified market-maker desk framework opens desks (openDesk, bindListing, postDepth), quotes them firm against signed maker quotes, and fills against those quotes, with a per-desk word key stored by setWordKey. The recovered quote signer is compared with a stored value (the sweep's flag).

## Evidence

- The [code](https://etherscan.io/address/0xebaa93deb22598882534ca2540aa9b136f48f100#code) carries `quoteFirm`, `fillQuote`, `routeFirm`, `openDesk`, `setWordKey(uint32,address)`, `deskView` and `BadSignature`/`QuoteUsed`/`CodehashMismatch` errors, with one ecrecover callsite.
- `clock()` returns a configured tuple and `owner()` reverts at block 26,590,000 ([the account](https://etherscan.io/address/0xebaa93deb22598882534ca2540aa9b136f48f100)).

## Reviewer notes

### Mechanism

The dispatch decodes to a desk/lane market framework: desks (deskOf, deskCellOf, deskView, bindAtBirth, bindListing, unbindDesk, deskRevive, pauseMaker), depth posting (postDepth, DepthTooLarge), quotes made firm by maker signatures over a typed quote with a use-once guard (QuoteUsed), fills against them (fillQuote), routing (routeFirm), taker controls (setAnyTaker), tip caps, and a custody/quiet area (custodyBlind, quietOf, sessionOf). setWordKey(uint32,address) stores the signing key per desk; the recovered quote signer is compared with a stored value (the sweep's eq_storage), most plausibly the desk's word key, but the comparison site is not decoded from bytecode. The contract is a UUPS-style implementation (proxiableUUID, upgradeToAndCall with a version hash). Under EIP-8151 a maker key's account taking real code stops that desk's quotes until re-keyed.

### Checks

- eth_getCode at block 26,590,000: 22,977 bytes; no EIP-7702 designator; Sourcify and Blockscout hold no verified source
- owner(), custodyBlind() and totalSupply() revert (no such state in the deployment's layout); clock() returns its configured tuple
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which stored value the firm-quote signature must match (the desk's word key or a global key), and whether any desk has a word key set at the block.
