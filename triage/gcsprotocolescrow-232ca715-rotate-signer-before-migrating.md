---
id: gcsprotocolescrow-232ca715-rotate-signer-before-migrating
format: 2
title: Escrow's backend signature stops verifying if its signer's account takes code
status: candidate
severity: INFORMATIONAL
justification: Nothing breaks unless the signer's account takes real code, and the owner re-keys the signer at once.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x232ca715bf910548a04ced5422895d15260c9638"
  name: GCSProtocolEscrow
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x232ca715bf910548a04ced5422895d15260c9638#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xcd3b326d3c37f33fbb869ea1a1ddc4af316fa972"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a new backendSigner with updateRoles before the signer's account moves to code.
evidence_level: source
checks:
- id: name
  source: "0x232ca715bf910548a04ced5422895d15260c9638"
  file: GCSProtocolEscrowEVM.sol
  line: 29
  has: contract GCSProtocolEscrow is Ownable2Step, ReentrancyGuard, Pausable, EIP712
  says: the verified contract names itself GCSProtocolEscrow
  for: [name]
- id: recover
  source: "0x232ca715bf910548a04ced5422895d15260c9638"
  file: GCSProtocolEscrowEVM.sol
  lines: [230, 231]
  has: recovered == backendSigner
  says: opening an escrow order requires a backend signature recovering to the stored backendSigner
  for: [what, evidence-1]
- id: rekey
  source: "0x232ca715bf910548a04ced5422895d15260c9638"
  file: GCSProtocolEscrowEVM.sol
  lines: [578, 583]
  has: if (_backendSigner != address(0)) backendSigner = _backendSigner
  says: the owner alone replaces the backend signer with updateRoles
  for: [action, justification]
- id: signer
  call: "0x232ca715bf910548a04ced5422895d15260c9638"
  fn: backendSigner()(address)
  is: "0x42b7385f8c6444616a4f1e4c3e15be05a4aeebea"
  says: the stored backend signer at the block
  for: [what, evidence-2]
- id: signer-code
  code: "0x42b7385f8c6444616a4f1e4c3e15be05a4aeebea"
  is: empty
  says: the signer's account is a plain key today, so it still signs
  for: [justification]
- id: owner-code
  code: "0xcd3b326d3c37f33fbb869ea1a1ddc4af316fa972"
  is: empty
  says: the owner's account is a plain key today, so it can still re-key
  for: [justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L430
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

A verified escrow for a commerce protocol gates every new order on an EIP-712 backend authorization that must recover to the stored backendSigner, a plain key at the block.

## Evidence

- The [verified code](https://etherscan.io/address/0x232ca715bf910548a04ced5422895d15260c9638#code) recovers the backend signature over the order parameters and reverts unless it equals `backendSigner`; only updateRoles re-keys it.
- `backendSigner()` reads 0x42b7385f…ebea, a plain key, and the owner 0xcd3b326d…a972 is also a plain key at block 26,590,000 ([the account](https://etherscan.io/address/0x232ca715bf910548a04ced5422895d15260c9638)).

## Reviewer notes

### Mechanism

GCSProtocolEscrow v2 holds sellers' deposits per order. fundEscrow binds order id, seller, buyer, token, amounts, fee and deadline in an EIP-712 struct hash, recovers the backend signature with OZ ECDSA, and requires the recovered address to equal the stored `backendSigner` (the sweep's eq_storage). Release and refund paths run through the owner, the dispute agent and the emergency safe wallet, not through the signer. The backend signer and the owner are both plain keys at the block; updateRoles (onlyOwner) replaces the signer. Under EIP-8151 the signer's account taking real code stops recovery, so new orders fail until re-keyed.

### Checks

- Sourcify full match; the constructor sets all five roles non-zero at deployment
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0 (no open order at the block)
- paused() reads false at the block

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from verified source (task #536, rows 421 to 500).

### Questions

- Who operates the backend signer key, and whether orders were opened after the block.
