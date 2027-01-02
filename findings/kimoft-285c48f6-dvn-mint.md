---
id: kimoft-285c48f6-dvn-mint
format: 2
title: Forged bridge messages mint KIM without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  name: KimOFT
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x285c48f6beb6b7476bc05b2b8cf3fab93578e466#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x6f1130e4b96c681e2721667ddffca99dd6824a2d'
value:
  usd: 0
  whose: null
  basis: held
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Require a verifier that checks post-quantum signatures on every route, once one exists.
evidence_level: executed
checks:
- id: mint
  source: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  file: node_modules/@layerzerolabs/oft-evm/contracts/OFT.sol
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  fn: symbol()(string)
  is: KIM
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  fn: totalSupply()(uint256)
  is: 2050000000000000000
  says: the supply the token reports is 2.050000 KIM
  for: [evidence-3, notes]
- id: self-token
  call: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  fn: token()(address)
  is: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  fn: peers(uint32)(bytes32)
  args: [30101]
  is: '0x000000000000000000000000f9eb1e5c227d55ac2dfd71f0d85d128c3fd6cd83'
  says: a sender is set for Ethereum, so its messages are accepted
  for: [what, notes]
- id: peer-30111
  call: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  fn: peers(uint32)(bytes32)
  args: [30111]
  is: '0x0000000000000000000000005d1942345d63562fd38d17c28dcd22e7b3e9cfb4'
  says: a sender is set for Optimism, so its messages are accepted
  for: [what, notes]
- id: peer-30184
  call: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x0000000000000000000000005dc25aa049837b696d1dc0f966ac8df1491f819b'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: peer-30260
  call: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  fn: peers(uint32)(bytes32)
  args: [30260]
  is: '0x000000000000000000000000f9eb1e5c227d55ac2dfd71f0d85d128c3fd6cd83'
  says: a sender is set for Mode, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x285c48f6beb6b7476bc05b2b8cf3fab93578e466', 30101]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Ethereum counts
  for: [evidence-2, notes]
- id: library-30111
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x285c48f6beb6b7476bc05b2b8cf3fab93578e466', 30111]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Optimism counts
  for: [evidence-2, notes]
- id: library-30184
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x285c48f6beb6b7476bc05b2b8cf3fab93578e466', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: library-30260
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x285c48f6beb6b7476bc05b2b8cf3fab93578e466', 30260]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Mode counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000285c48f6beb6b7476bc05b2b8cf3fab93578e4660000000000000000000000000000000000000000000000000000000000007595'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Ethereum counts with 1 required verifiers, no optional one
  for: [what, evidence-2, justification]
- id: verifiers-30111
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000285c48f6beb6b7476bc05b2b8cf3fab93578e466000000000000000000000000000000000000000000000000000000000000759f'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Optimism counts with 1 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000285c48f6beb6b7476bc05b2b8cf3fab93578e46600000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Base counts with 1 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: verifiers-30260
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000285c48f6beb6b7476bc05b2b8cf3fab93578e4660000000000000000000000000000000000000000000000000000000000007634'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Mode counts with 1 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: dvn-duplicates
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 94
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: dvn-ecdsa
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 91
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0x285c48f6beb6b7476bc05b2b8cf3fab93578e466']
  is: '0x6f1130e4b96c681e2721667ddffca99dd6824a2d'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000285c48f6beb6b7476bc05b2b8cf3fab93578e466000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x6f1130e4b96c681e2721667ddffca99dd6824a2d'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000285c48f6beb6b7476bc05b2b8cf3fab93578e466000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-key
  code: '0x6f1130e4b96c681e2721667ddffca99dd6824a2d'
  is: empty
  says: that account is a plain key
  for: [notes]
- id: delegate-sent
  nonce: '0x6f1130e4b96c681e2721667ddffca99dd6824a2d'
  min: 646
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0x285c48f6beb6b7476bc05b2b8cf3fab93578e466'
  fn: owner()(address)
  is: '0x6f1130e4b96c681e2721667ddffca99dd6824a2d'
  says: the owner, who sets the senders and the delegate
  for: [notes]
- id: run
  ref: https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt
  says: 'the run on a fork: minted with test keys, and refused with one verifier missing'
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/MintersBelow36.t.sol
  says: the test that made it
  for: [evidence-3, notes]
- id: peers-read
  ref: https://github.com/skylenet/pq-chain-analysis/blob/e0857f9d64059e4efad1c906132b1708eb6cda49/minter-peers-7577/README.md
  says: 'every peer set on Ethereum at the block, read on its own chain: no lockbox holds more than $1M'
  for: [notes]
sources:
- who: CPerezz:helper-01a2b9b9, Claude
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran at block 26,740,000: all four routes need two keys of one quorum-2 verifier, one plain owner-delegate key (nonce 646) can switch the verifiers first, the run mints and refuses one verifier short, and the peers were read (a 5.8M KIM lockbox on Mode, far under $1M)."
  claims: "b5a28ef54db57406b40d797e0d95c0180293d4fc6b26c7b46dabe59ae3fd4b92"
related: []
---

## What happens

This LayerZero bridge mints KIM when a message from Ethereum, Optimism, Base or Mode says so. Two forged keys of its one verifier are enough on any route, or one key of the owner 0x6f1130e4, which is also the delegate and can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0x285c48f6beb6b7476bc05b2b8cf3fab93578e466#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x6f1130e4b96c681e2721667ddffca99dd6824a2d) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message through once two keys of one verifier sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt), test keys in the verifiers' place mint 2.05 KIM, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 4 chains: Ethereum, Optimism, Base and Mode. Every route asks for one required verifier (0x589dedbd, quorum 2 of its 3 signers: two keys). The run uses Optimism. Who can change it: 0x6f1130e4, a plain key that has sent 646 transactions, is the owner and the endpoint delegate (switch; refused from another account), and one key of it is fewer than the routes' two.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,491 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x6f1130e4b96c681e2721667ddffca99dd6824a2d
- Sourcify for 0x285c48f6beb6b7476bc05b2b8cf3fab93578e466: verified, name KimOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0x6f1130e4, the owner and delegate (plain key, 646 transactions sent), can set the verifiers at once (switch); the four routes each need two, so one key is fewer.
- Peers on other chains (peers-read): the Optimism and Base peers burn and mint and hold no KIM; the Ethereum peer 0xf9eb1e5c has no code on Ethereum; the Mode peer 0xf9eb1e5c holds 5,799,226.805112 KIM in a lockbox, about $29 at the market price found. Far under $1M, so `value.basis` stays held.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7577): every open route read; the front names the owner's one key; peers scanned.
