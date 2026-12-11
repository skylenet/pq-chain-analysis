---
id: bridgemanager-919db973-owner-key
format: 2
title: NFT bridge manager releases bridged NFTs on its owner's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the owner key releases or mints the bridged NFTs; the fix is the key signing them to a new manager.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x919db973426c200b07ad9f5bef27b97eb00ca35c"
  name: "BridgeManager"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x919db973426c200b07ad9f5bef27b97eb00ca35c#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x098112ba806d1f6f0e013d46084d567f32df0d50"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Move users to a new manager that checks post-quantum signatures.
evidence_level: source
checks:
- id: recover
  source: '0x919db973426c200b07ad9f5bef27b97eb00ca35c'
  file: contracts/BridgeManager.sol
  line: 194
  has: (address signer, ) = ECDSA.tryRecover(msgHash, signature);
  says: checkSignature recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: setter
  selector: '0x919db973426c200b07ad9f5bef27b97eb00ca35c'
  fn: transferOwnership(address)
  says: the code has transferOwnership
  for:
  - justification
  - notes
- id: dep
  source: '0x919db973426c200b07ad9f5bef27b97eb00ca35c'
  file: contracts/BridgeManager.sol
  line: 131
  has: ethContract.transferFrom(msg.sender, address(this), tokenId);
  says: sendToBridge holds the bridged NFT with the manager
  for:
  - whose
- id: pay
  source: '0x919db973426c200b07ad9f5bef27b97eb00ca35c'
  file: contracts/BridgeManager.sol
  line: 165
  has: else ethContract.transferFrom(address(this), msg.sender, tokenId);
  says: a signed pull pays the bridged NFT out to the caller, or mints it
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

The manager holds the NFTs users sent to the bridge and releases one, or mints it, on the owner key's ECDSA signature. Forging the owner key releases or mints whatever the bridge owes.

## Evidence

- [pullFromBridge](https://etherscan.io/address/0x919db973426c200b07ad9f5bef27b97eb00ca35c#code) requires checkSignature against the owner, then pays the NFT out or mints it.
- [sendToBridge](https://etherscan.io/address/0x919db973426c200b07ad9f5bef27b97eb00ca35c#code) holds the bridged NFT with the manager.
- [checkSignature](https://etherscan.io/address/0x919db973426c200b07ad9f5bef27b97eb00ca35c#code) recovers the signature with ECDSA and requires owner().

## Reviewer notes

### Mechanism

sendToBridge (contracts/BridgeManager.sol 119-139) pulls the user's NFT into the manager (131). pullFromBridge (144-174) requires checkSignature (154) — the signature recovered with ECDSA (194) must equal owner() (195) — then either mints the token (163) or transfers it out of the manager to the caller (165). transferOwnership installs another ECDSA key. At block 26,600,000 the manager has seen no calls in 90 days and holds no priced value; the NFTs users sent are the exposure. The code is immutable: no proxy, no upgrade selector. The held NFTs' only exit is owner-signed pulls, so the fix is a new deployment the owner key signs them to. Rated MEDIUM (exposure rubric, step 3): a new deployment, the owner key's holder acting.

### Checks

- eth_getCode at block 26,600,000: 19,925 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x098112ba806d1f6f0e013d46084d567f32df0d50
- Sourcify/Blockscout for 0x919db973426c200b07ad9f5bef27b97eb00ca35c: verified, name BridgeManager
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- The manager holds no priced value at block 26,600,000; the NFTs sent to the bridge are the exposure.
- transferOwnership installs another ECDSA key; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
