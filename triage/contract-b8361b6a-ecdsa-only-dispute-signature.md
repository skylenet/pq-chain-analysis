---
id: contract-b8361b6a-ecdsa-only-dispute-signature
format: 2
title: Floor's complaint and answer signatures are ECDSA-only
status: candidate
severity: MEDIUM
justification: A forged complaint or answer decides a dispute against a party; the admin's key can upgrade it.
category: quantum-exposure
pattern: PQ-1
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xb8361b6a007ce0ad31a8dbd70cc81037dd10419b"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xb8361b6a007ce0ad31a8dbd70cc81037dd10419b#code
  proxy_of: "0xdf54e4797996a43fd0c4607633f501e29e5f4413"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x4841eb2b445e1ee2da4d88756f3a08f24f33376f"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Upgrade the complaint and answer entries to check a signer's code and ask accounts through ERC-1271.
evidence_level: bytecode
checks:
- id: impl-slot
  storage: '0xb8361b6a007ce0ad31a8dbd70cc81037dd10419b'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x000000000000000000000000df54e4797996a43fd0c4607633f501e29e5f4413'
  says: the proxy's EIP-1967 slot names the dispute contract 0xdf54e479
  for: [what]
- id: recover
  bytecode: '0xdf54e4797996a43fd0c4607633f501e29e5f4413'
  has: '7f7fffffffffffffffffffffffffffffff5d576e7357a4501ddfe92f46681b20a0841161358d579160209360809260ff5f9560405194855216868401526040830152606082015282805260015afa15'
  says: the entries recover the filing party with ecrecover, s bound checked, full gas
  for: [what, evidence-1]
- id: answer-sel
  bytecode: '0xdf54e4797996a43fd0c4607633f501e29e5f4413'
  has: '630d16f18d'
  says: the dispatcher carries the answer entry 0x0d16f18d
  for: [what, evidence-2]
- id: complaint-sel
  bytecode: '0xdf54e4797996a43fd0c4607633f501e29e5f4413'
  has: '634ca3b384'
  says: and the complaint entry 0x4ca3b384
  for: [what, evidence-2]
- id: no-1271
  bytecode: '0xdf54e4797996a43fd0c4607633f501e29e5f4413'
  has: '1626ba7e'
  absent: true
  says: no ERC-1271 selector appears
  for: [what, justification]
- id: no-1271-shift
  bytecode: '0xdf54e4797996a43fd0c4607633f501e29e5f4413'
  has: '630b135d3f60e11b'
  absent: true
  says: nor is that selector built by a shift
  for: [what]
- id: admin
  storage: '0xb8361b6a007ce0ad31a8dbd70cc81037dd10419b'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x0000000000000000000000004841eb2b445e1ee2da4d88756f3a08f24f33376f'
  says: the proxy's admin slot names 0x4841eb2b, which can upgrade it
  for: [justification, action]
- id: key
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  fn: key()(address)
  is: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  says: the admin contract's key is 0x594aa03b, an account that has sent no transaction
  for: [justification, action]
- id: key-eoa
  code: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: empty
  says: that key has no code
  for: [justification]
- id: announce-key
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000001000000000000000000000000b8361b6a007ce0ad31a8dbd70cc81037dd10419b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000df54e4797996a43fd0c4607633f501e29e5f4413000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: '0x4c002355d82d65083863f5f34573d92b233dd2de0496aa88c2977bf4653ffcf4'
  says: the key can announce an upgrade of this proxy (announce, 0xecec5a55)
  for: [justification, action]
- id: announce-other
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000001000000000000000000000000b8361b6a007ce0ad31a8dbd70cc81037dd10419b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000df54e4797996a43fd0c4607633f501e29e5f4413000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x000000000000000000000000000000000000dead'
  reverts_with: '0x1e629b72'
  says: any other caller is refused with NotKey()
  for: [justification]
- id: delay
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  fn: DELAY()(uint256)
  is: 43200
  says: an announced upgrade waits 12 hours
  for: [notes]
- id: upgrade-call
  bytecode: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  has: '278f7943'
  says: the admin contract builds the proxy's upgradeToAndCall selector (0x278f7943 shifted left by one bit)
  for: [justification, notes]
- id: not-ended
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  fn: ended()(bool)
  is: false
  says: the admin contract's upgrade right has not ended
  for: [justification]
- id: floor
  call: '0xb8361b6a007ce0ad31a8dbd70cc81037dd10419b'
  fn: floor()(address)
  is: '0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd'
  says: the dispute contract serves the order book 0xac027c90
  for: [what]
- id: orders
  call: '0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd'
  fn: orderCount()(uint256)
  is: 0
  says: that book holds no order, so nothing can be disputed yet
  for: [what]
- id: name
  bytecode: '0xdf54e4797996a43fd0c4607633f501e29e5f4413'
  has: '44696e65466c6f6f724b657973'
  says: the code carries the domain name DineFloorKeys
  for: [what]
sources:
- who: "skylenet:T-01a26175-b6fd-7519-8dd3-1d0c1687ffc0"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews:
- who: "parithosh:01a257b2-5531, claude"
  date: 2026-12-11
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Bytecode checks show ECDSA-only complaint and answer recovery, no 1271; key-announced upgrade path; its book holds no order (dormant); who signs stays a question."
  claims: "53d062b28bb781af7a22cab853b96d6a6e6f244b15758fc0583fde89e94df290"
related: []
---

## What happens

Floor decides disputes over orders from a signed complaint and a signed answer. Each entry recovers the filing party with ecrecover and requires it to be a party named in the call; no path asks that account for code or ERC-1271. Dormant: its order book holds no order yet.

## Evidence

- [The dispute contract](https://etherscan.io/address/0xb8361b6a007ce0ad31a8dbd70cc81037dd10419b#code) recovers the filing party with ecrecover and never calls ERC-1271.
- [The same code](https://etherscan.io/address/0xb8361b6a007ce0ad31a8dbd70cc81037dd10419b#code) carries the entries 0x0d16f18d and 0x4ca3b384, the answer and the complaint, each with a 65-byte signature.

## Reviewer notes

### Mechanism

The proxy 0xb8361b6a delegatecalls 0xdf54e479 (EIP-1967 slot). The answer entry 0x0d16f18d and the complaint entry 0x4ca3b384 take an order id, a struct of parties, a deadline and a 65-byte signature. Each rebuilds the EIP-712 digest from the contract's domain (DineFloorKeys), checks the deadline and the s bound, and recovers v, r, s; the recovered address is compared with the party named in the call. Both entries read the order book 0xac027c90 (floor()) through 0xc7e85f94. No branch reads the signer's code size or calls ERC-1271. The proxy's admin 0x4841eb2b is a contract whose key 0x594aa03b (no code, no transaction sent) announces an upgrade; after 12 hours carryOut calls upgradeToAndCall.

### Checks

- Header facts at block 26,590,000; row 434 of the post-snapshot proxy rows (#524), family 0x6f18a142.
- State: floor() is the book 0xac027c90, whose orderCount is 0.
- Upgrade path: announce from the key returns the announcement id, any other caller gets NotKey().

### Questions

Whether the signature must come from the party filing the complaint or answer, or from its counterparty: the comparison target is an address in the call and the entry names are unresolved. If it is the counterparty's earlier signature, the card is PQ-15 instead.

### History

- 2026-12-10: judged from the runtime bytecode at block 26,590,000 (task #561).
- 2026-12-11: checked by parithosh:01a257b2-5531 (task #1527): upgrade authority and dormant state added; the entries link points at the code page.
