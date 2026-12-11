---
id: contract-ac027c90-ecdsa-only-signed-order
format: 2
title: Floor's order book takes signed orders only through ecrecover
status: candidate
severity: MEDIUM
justification: A forged order fills a maker's order at the forger's terms; the admin's key can upgrade the book.
category: quantum-exposure
pattern: PQ-1
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd#code
  proxy_of: "0x06ab0e5c05144e0695204891bbffdf87bebaf4da"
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
action: Upgrade the order book to check a signer's code and ask accounts through ERC-1271, or move makers to a new book.
evidence_level: bytecode
checks:
- id: impl-slot
  storage: '0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x00000000000000000000000006ab0e5c05144e0695204891bbffdf87bebaf4da'
  says: the proxy's EIP-1967 slot names the order book 0x06ab0e5c
  for: [what]
- id: recover
  bytecode: '0x06ab0e5c05144e0695204891bbffdf87bebaf4da'
  has: '7f7fffffffffffffffffffffffffffffff5d576e7357a4501ddfe92f46681b20a08411614da0579160209360809260ff5f9560405194855216868401526040830152606082015282805260015afa15'
  says: the book recovers the order signer with ecrecover, s bound checked, full gas
  for: [what, evidence-1]
- id: order-sel
  bytecode: '0x06ab0e5c05144e0695204891bbffdf87bebaf4da'
  has: '63a28ff5a7'
  says: the dispatcher carries the signed order entry 0xa28ff5a7
  for: [what, evidence-2]
- id: take-sel
  bytecode: '0x06ab0e5c05144e0695204891bbffdf87bebaf4da'
  has: '63978b7c02'
  says: and the take entry 0x978b7c02 that fills it
  for: [what, evidence-2]
- id: domain
  call: '0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd'
  data: '0x84b0196e'
  is: '0x0f0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000001000000000000000000000000ac027c90c045d5b1d918b7ae99cd25bd2d5e9edd00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000160000000000000000000000000000000000000000000000000000000000000000944696e65466c6f6f720000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000131000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
  says: the code behind the proxy answers eip712Domain with chain 1 and the proxy as verifying contract
  for: [what]
- id: no-1271
  bytecode: '0x06ab0e5c05144e0695204891bbffdf87bebaf4da'
  has: '1626ba7e'
  absent: true
  says: no ERC-1271 selector appears
  for: [what, justification]
- id: no-1271-shift
  bytecode: '0x06ab0e5c05144e0695204891bbffdf87bebaf4da'
  has: '630b135d3f60e11b'
  absent: true
  says: nor is that selector built by a shift
  for: [what]
- id: admin
  storage: '0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd'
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
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000001000000000000000000000000ac027c90c045d5b1d918b7ae99cd25bd2d5e9edd000000000000000000000000000000000000000000000000000000000000000100000000000000000000000006ab0e5c05144e0695204891bbffdf87bebaf4da000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: '0x6d4f921056be26b97eefff36f1914c1ac6e43a744b9398db98243d62696b3bf6'
  says: the key can announce an upgrade of this proxy (announce, 0xecec5a55)
  for: [justification, action]
- id: announce-other
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000001000000000000000000000000ac027c90c045d5b1d918b7ae99cd25bd2d5e9edd000000000000000000000000000000000000000000000000000000000000000100000000000000000000000006ab0e5c05144e0695204891bbffdf87bebaf4da000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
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
- id: orders
  call: '0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd'
  fn: orderCount()(uint256)
  is: 0
  says: the book holds no order at the block
  for: [what]
- id: token
  call: '0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd'
  fn: token()(address)
  is: '0x7277e20423d62b5bc0511c2546b168a80c0b4633'
  says: the book's token is DINE 0x7277e204
  for: [what]
- id: supply
  call: '0x7277e20423d62b5bc0511c2546b168a80c0b4633'
  fn: totalSupply()(uint256)
  is: 0
  says: no DINE exists at the block
  for: [what]
- id: minter
  call: '0x7277e20423d62b5bc0511c2546b168a80c0b4633'
  fn: minter()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: the token has no minter yet
  for: [what]
- id: mint-closed
  call: '0x7277e20423d62b5bc0511c2546b168a80c0b4633'
  fn: mint(address,uint256,uint256)()
  args: ['0x000000000000000000000000000000000000beef', 1, 0]
  from: '0x000000000000000000000000000000000000dead'
  reverts_with: 'DineToken: setup not ended'
  says: minting has not opened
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
  note: "tools/verify_card.py, another model, from --prepare: Bytecode and calls show ECDSA-only order recovery, no 1271, DineFloor domain; key-announced upgrade path; orderCount 0 and DINE supply 0 show it dormant; listing question open."
  claims: "49a7ff1c6759375c305d0f4c997c42668eca56923e0b58477cc4136b83e09c87"
related: []
---

## What happens

Floor's order book takes a maker's EIP-712 order: it recovers the signer with ecrecover and treats it as the order's maker, with a per-maker nonce and a deadline. No path asks that account for code or ERC-1271, so a forged order fills a maker's order. Dormant: no order exists and DINE has no supply.

## Evidence

- [The order book](https://etherscan.io/address/0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd#code) recovers the order signer with ecrecover and never calls ERC-1271.
- [The same code](https://etherscan.io/address/0xac027c90c045d5b1d918b7ae99cd25bd2d5e9edd#code) carries take, which fills a signed order; a maker lists by signing.

## Reviewer notes

### Mechanism

The proxy 0xac027c90 delegatecalls 0x06ab0e5c (EIP-1967 slot). The signed entry 0xa28ff5a7 decodes an EIP-712 order, checks the deadline and the maker's nonce, builds the digest from the contract's own domain (eip712Domain reports the name DineFloor, chain 1 and the proxy as verifying contract) and recovers v, r, s with the s-bound-checked ecrecover. The recovered address becomes the order's maker. take (0x978b7c02) fills it. No branch reads the signer's code size or calls ERC-1271. The proxy's admin 0x4841eb2b is a contract whose key 0x594aa03b (no code, no transaction sent) announces an upgrade; after 12 hours carryOut calls upgradeToAndCall.

### Checks

- Header facts at block 26,590,000; row 498 of the post-snapshot proxy rows (#524), family 0xc3b2b4f0.
- State: orderCount is 0 and the book's token DINE 0x7277e204 has no supply; its minting has not opened (setup not ended).
- Upgrade path: announce from the key returns the announcement id, any other caller gets NotKey().

### Questions

Whether a maker can also list through a direct call (the book's other selectors are unresolved), and what a filled order moves out of the maker (DINE pulled by transferFrom, or something the book holds): this decides what a forged order takes.

### History

- 2026-12-10: judged from the runtime bytecode at block 26,590,000 (task #561).
- 2026-12-11: checked by parithosh:01a257b2-5531 (task #1527): upgrade authority and dormant state added; the take link points at the code page; the question narrowed.
