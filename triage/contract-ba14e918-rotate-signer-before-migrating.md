---
id: contract-ba14e918-rotate-signer-before-migrating
format: 2
title: Sale contract's signed purchases stop if its sale signer key takes real code
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the key's holder moves its account to real code; the owner can upgrade the contract first.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xba14e91804ae0407f8010ac9a58e3138340e2d7b"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xba14e91804ae0407f8010ac9a58e3138340e2d7b#code
  proxy_of: "0xe5849b17242850cec05b57665bfeb1c5a9f8d35c"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x346a259d7232249861d2372c55a13aec438017bf"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Rotate saleSigner with the owner-gated setSaleSigner setter before the current key's account takes real code.
evidence_level: bytecode
checks:
- id: impl-slot
  storage: '0xba14e91804ae0407f8010ac9a58e3138340e2d7b'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x000000000000000000000000e5849b17242850cec05b57665bfeb1c5a9f8d35c'
  says: the EIP-1967 slot names the logic 0xe5849b17
  for:
  - what
- id: signer
  call: '0xba14e91804ae0407f8010ac9a58e3138340e2d7b'
  fn: saleSigner()(address)
  is: '0x90d451015ee4f4e5759618a5c97d1ecabcff7b0f'
  says: the contract stores one saleSigner, 0x90d4...7b0f
  for:
  - what
  - evidence-1
- id: signer-code
  code: '0x90d451015ee4f4e5759618a5c97d1ecabcff7b0f'
  is: empty
  says: that key's account has no code today
  for:
  - justification
- id: no-1271
  bytecode: '0xe5849b17242850cec05b57665bfeb1c5a9f8d35c'
  has: 631626ba7e
  absent: true
  says: the logic never calls isValidSignature, so the check is ECDSA only
  for:
  - what
  - evidence-1
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/cb450684de17c6136eb42531c929481fa893d39e/review/sweeps/post-snapshot-proxy-rows.tsv#L1134
  says: the post-snapshot bytecode sweep found this contract comparing an ecrecover result with a stored address
  for:
  - what
  - evidence-1
- id: signer-slot
  storage: '0xba14e91804ae0407f8010ac9a58e3138340e2d7b'
  slot: '0x8f5347fbd5236ebfa53d59e03d9725b9b6dc4236b6416fe74c62beecac8f6814'
  is: '0x00000000000000000000000090d451015ee4f4e5759618a5c97d1ecabcff7b0f'
  says: the namespaced slot the recovery path reads holds the saleSigner 0x90d4...7b0f
  for:
  - what
  - notes
- id: slot-constant
  bytecode: '0xe5849b17242850cec05b57665bfeb1c5a9f8d35c'
  has: 8f5347fbd5236ebfa53d59e03d9725b9b6dc4236b6416fe74c62beecac8f6814
  says: the logic embeds that namespaced slot's constant next to its ecrecover comparison
  for:
  - what
  - evidence-1
- id: setter-tx
  tx: '0xc5a98c98deade6f403853ee32c087990d8c9ab390d2e90d9dbf5aaf7a9dfbef3'
  to: '0xba14e91804ae0407f8010ac9a58e3138340e2d7b'
  ok: true
  says: the owner set the current saleSigner through setSaleSigner on 2026-12-06
  for:
  - action
- id: setter-gated
  call: '0xba14e91804ae0407f8010ac9a58e3138340e2d7b'
  fn: setSaleSigner(address)()
  args:
  - '0x90d451015ee4f4e5759618a5c97d1ecabcff7b0f'
  from: '0x000000000000000000000000000000000000dead'
  reverts: true
  says: a non-owner's setSaleSigner reverts, so only the owner can rotate the signer
  for:
  - action
- id: upgrade-owner
  call: '0xba14e91804ae0407f8010ac9a58e3138340e2d7b'
  fn: upgradeToAndCall(address,bytes)()
  args:
  - '0xe5849b17242850cec05b57665bfeb1c5a9f8d35c'
  - 0x
  from: '0x346a259d7232249861d2372c55a13aec438017bf'
  is: []
  says: the owner can upgrade the logic
  for:
  - justification
  - action
  - evidence-2
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for:
  - what
sources:
- who: "skylenet:T-01a25b83-63cd-71c8-936a-45baeb9161e6 (Claude)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This LayerZero sale contract has an ECDSA check against a stored saleSigner key, with no ERC-1271 path. The check is dormant at the block: no tested call reaches it; the owner's setter runs. If that key's account takes real code, the calls it signs stop until the owner replaces it.

## Evidence

- The [logic](https://etherscan.io/address/0xe5849b17242850cec05b57665bfeb1c5a9f8d35c#code) compares an ecrecover result with the stored saleSigner 0x90d4...7b0f, with no ERC-1271 path.
- The owner 0x346a...17bf can upgrade the [contract](https://etherscan.io/address/0xba14e91804ae0407f8010ac9a58e3138340e2d7b#code).

## Reviewer notes

### Mechanism

The address is an EIP-1967 proxy for unverified logic 0xe5849b17. The #524 sweep found an ecrecover result compared with a stored address; the stored key is saleSigner (0x90d4...7b0f). saleSigner() returns that key, and the same key sits in the namespaced slot 0x8f5347fb...8f6814, which the logic embeds as a constant next to its ecrecover comparison (helper cluster at 0x4349-0x44c0, with a real ecrecover at 0x444f: PUSH32 slot, SLOAD, AND, EQ against the recovered address). Just before its 65-byte signature-length check the helper loads an address from a computed slot and tests its EXTCODESIZE. The setter setSaleSigner(address) (0x5931babf) is Ownable-gated; the owner 0x346a...17bf ran it on 2026-12-06 to set the current key, and a non-owner's call reverts. The logic has no isValidSignature call and its two dependencies are unverified. Under EIP-8151 a key whose account has real code is not recovered.

### Checks

- EIP-1967 implementation slot at block 26,590,000: 0xe5849b17242850cec05b57665bfeb1c5a9f8d35c; admin slot empty
- owner() at block 26,590,000: 0x346a259d7232249861d2372c55a13aec438017bf
- eth_getStorageAt(namespaced slot) at block 26,590,000: 0x90d451015ee4f4e5759618a5c97d1ecabcff7b0f.
- Disassembly: the constant 0x8f5347fb...8f6814 appears once, inside the recovery helper; the compare loads that slot, masks 20 bytes and EQs against the recovered address.
- Dynamic sweep at the block of all 54 selectors the dispatcher compares, seven calldata shapes each, plus unlock(bytes) 0x48c89491 (whose arm reads the signer slot and is operator-gated through the sibling slot ...6813) with eight payload shapes: only the setter and unlock's arm touch the slot; no ecrecover.
- Replay of all 14 historical transactions at their own blocks: none reaches the recovery helper.
- setSaleSigner with the current key from the owner at the block succeeds; from 0x0000...dead it reverts 0x82b42900.

### History

- 2026-12-09: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-09: judged from bytecode (task #558, row 106).
- 2026-12-10: read the recovery cluster from bytecode (real ecrecover at 0x444f comparing the namespaced signer slot), traced the 90-day logs; the carrying entry stays unidentified, so the card stays a candidate with the question narrowed.
- 2026-12-10: swept all 54 dispatcher selectors and unlock(bytes), replayed all 14 historical transactions at their own blocks and probed the setter: none reaches the ecrecover; setSaleSigner is live and owner-only.
- 2026-12-10: path state for the revised verify rules: the recovery path is dormant at the block - no tested call executes the ecrecover - while the owner's setter and the upgrade path stay live.

### Questions

- Which entry calls the recovery helper? None of the 54 compared selectors, none of the eight unlock payload shapes and none of the 14 historical transactions executes it; the carrying entry, if any, stays unidentified.
