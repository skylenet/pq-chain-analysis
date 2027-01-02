---
id: vaulttoken-1373a6a6-dvn-mint
format: 2
title: Forged bridge messages mint zvUSDC without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9'
  name: VaultToken
  project: zircuit
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9#code
  proxy_of: '0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0xc0a7c631f50abaaab9942839720803e16a24172d'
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
  source: '0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b'
  file: contracts/common/layer-zero/OFTUpgradeable.sol
  line: 116
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9'
  fn: symbol()(string)
  is: zvUSDC
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9'
  fn: totalSupply()(uint256)
  is: 987969000000000000
  says: the supply the token reports is 0.987969 zvUSDC
  for: [evidence-3, notes]
- id: self-token
  call: '0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9'
  fn: token()(address)
  is: '0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x000000000000000000000000b3589d27214ff92f40bacb6e8f2087d3ffe6113e'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: peer-30303
  call: '0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9'
  fn: peers(uint32)(bytes32)
  args: [30303]
  is: '0x00000000000000000000000091e6ad7cb1287eb9f6156f5969fd94292f0c7f20'
  says: a sender is set for Zircuit, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: library-30303
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9', 30303]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Zircuit counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000001373a6a6fcfa8cc06a898ceabdf63d0250676ad900000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000030c00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Base counts with 1 required verifier and 1 of 2 optional
  for: [what, evidence-2, justification]
- id: verifiers-30303
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000001373a6a6fcfa8cc06a898ceabdf63d0250676ad9000000000000000000000000000000000000000000000000000000000000765f'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000030c00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Zircuit counts with 1 required verifier and 1 of 2 optional
  for: [what, evidence-2, notes]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-a4fe5a5b
  call: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-a59ba433
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: quorum()(uint64)
  is: 1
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
- id: dvn2-duplicates
  source: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  file: contracts/uln/dvn/MultiSig.sol
  line: 107
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: dvn2-ecdsa
  source: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  file: contracts/uln/dvn/MultiSig.sol
  line: 104
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9']
  is: '0xc0a7c631f50abaaab9942839720803e16a24172d'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f900000000000000000000000001373a6a6fcfa8cc06a898ceabdf63d0250676ad9000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000030c00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  from: '0xc0a7c631f50abaaab9942839720803e16a24172d'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f900000000000000000000000001373a6a6fcfa8cc06a898ceabdf63d0250676ad9000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000030c00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-code
  code: '0xc0a7c631f50abaaab9942839720803e16a24172d'
  is: contract
  says: that account is a contract
  for: [notes]
- id: delegate-threshold
  call: '0xc0a7c631f50abaaab9942839720803e16a24172d'
  fn: getThreshold()(uint256)
  is: 3
  says: it is a Safe that needs 3 of its 5 owners
  for: [notes]
- id: delegate-owners
  call: '0xc0a7c631f50abaaab9942839720803e16a24172d'
  fn: getOwners()(address[])
  is: ['0x0402dded94d0bea5dc5d5c51d8ff4705bb2149ef', '0x0080e79e5f53f7f0e9c186a849d6bd6f246c635f', '0x5de1f4c72148ff67fc3076b69ceb8251fc553c9f', '0x86c2917e56e32815c194f8bdd5edb9f25bcf4180', '0xd97e4fa145cecb3d642130a4ff0bae8a175e9c88']
  says: the five owners of that Safe
  for: [notes]
- id: delegate-nonce
  call: '0xc0a7c631f50abaaab9942839720803e16a24172d'
  fn: nonce()(uint256)
  is: 37
  says: transactions the Safe has sent
  for: [notes]
- id: owner-sent-1
  nonce: '0x0080e79e5f53f7f0e9c186a849d6bd6f246c635f'
  min: 474
  says: 'transactions 0x0080e79e has sent: one of the Safe keys'
  for: [notes]
- id: owner-sent-2
  nonce: '0x86c2917e56e32815c194f8bdd5edb9f25bcf4180'
  min: 9
  says: 'transactions 0x86c2917e has sent: one of the Safe keys'
  for: [notes]
- id: owner-sent-3
  nonce: '0xd97e4fa145cecb3d642130a4ff0bae8a175e9c88'
  min: 16
  says: 'transactions 0xd97e4fa1 has sent: one of the Safe keys'
  for: [notes]
- id: owner
  call: '0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9'
  fn: owner()(address)
  is: '0xc0a7c631f50abaaab9942839720803e16a24172d'
  says: the owner, who sets the senders and the delegate
  for: [notes]
- id: project
  call: '0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9'
  fn: name()(string)
  is: 'Zircuit Finance Vault Token: USDC'
  says: the token names itself a Zircuit Finance vault token
  for: [project]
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran at block 26,740,000: both routes need three forged keys (quorum-2 0x589dedbd plus one quorum-1 optional verifier), the owner Safe 0xc0a7c631 needs 3 of 5 owners (three have sent transactions), three either way; the run mints and refuses one verifier short; both peers burn and mint and hold no originals; the token names Zircuit."
  claims: "e9f4a6a21b73df348ba478432a8c5dae3b58804f4ee9c39f96edaa5527db9b52"
related: []
---

## What happens

This LayerZero bridge mints zvUSDC when a message from Base or Zircuit says so. Three forged verifier keys are enough on either route, and three keys of the owner Safe 0xc0a7c631, which can switch the verifiers first, are also three: three either way.

## Evidence

- [Its code](https://etherscan.io/address/0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b#code) mints whatever amount a delivered message states.
- [A Safe](https://etherscan.io/address/0xc0a7c631f50abaaab9942839720803e16a24172d) of 3 of 5 owners may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Base through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt), test keys in the verifiers' place mint 0.988 zvUSDC, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 116.

Peers are set for 2 chains, Base and Zircuit; each asks for one required verifier (0x589dedbd, quorum 2) and one of two optional verifiers (0xa4fe5a5b or 0xa59ba433, quorum 1): three keys. The run uses Base. Who can change it: 0xc0a7c631, a Safe that needs 3 of its 5 owners, is the owner and the endpoint delegate (switch; refused from another account); three of its owners have sent transactions (nonces 474, 9 and 16). Three keys of the Safe are not fewer than the route's three.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 965 bytes
- EIP-1967 implementation slot at block 26,740,000: 0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b
- EIP-1967 admin slot empty; the implementation has an upgrade function; owner() at block 26,740,000: 0xc0a7c631f50abaaab9942839720803e16a24172d
- the verified source of 0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b can upgrade: _authorizeUpgrade in VaultToken does not always revert
- Sourcify and Etherscan (a Similar Match only) for 0x1373a6a6fcfa8cc06a898ceabdf63d0250676ad9: not verified; Etherscan shows only a Similar Match of 0x0080878c02eac855cb7c1f05d31c1c069c24a817, a lead
- Sourcify for 0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b: verified, name VaultToken
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: three, either way. Each route needs three (0x589dedbd quorum 2 plus one of 0xa4fe5a5b or 0xa59ba433 quorum 1); the owner Safe 0xc0a7c631 needs 3 of its 5 owners, three of whom have sent transactions (nonces 474, 9 and 16), the other two none.
- Peers on other chains (peers-read): the Base and Zircuit peers are the token itself and burn and mint; the Base peer holds 0.1 zvUSDC and the Zircuit peer 0 of their own balances, not another holder's.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7577): every open route read; the front names the three keys; peers scanned.
