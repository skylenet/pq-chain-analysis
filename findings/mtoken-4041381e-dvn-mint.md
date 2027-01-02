---
id: mtoken-4041381e-dvn-mint
format: 2
title: Forged bridge messages mint mBTC without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x4041381e947cfd3d483d67a25c6aa9dc924250c5'
  name: MToken
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x4041381e947cfd3d483d67a25c6aa9dc924250c5#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x55b259d79d6f9cdaa5eb8972bc0f14594cd59d35'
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
  source: '0x4041381e947cfd3d483d67a25c6aa9dc924250c5'
  file: '@layerzerolabs/lz-evm-oapp-v2/contracts/oft/OFT.sol'
  line: 84
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x4041381e947cfd3d483d67a25c6aa9dc924250c5'
  fn: symbol()(string)
  is: mBTC
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x4041381e947cfd3d483d67a25c6aa9dc924250c5'
  fn: totalSupply()(uint256)
  is: 1364000000000000
  says: the supply the token reports is 0.001364 mBTC
  for: [evidence-3, notes]
- id: self-token
  call: '0x4041381e947cfd3d483d67a25c6aa9dc924250c5'
  fn: token()(address)
  is: '0x4041381e947cfd3d483d67a25c6aa9dc924250c5'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x4041381e947cfd3d483d67a25c6aa9dc924250c5'
  fn: peers(uint32)(bytes32)
  args: [30217]
  is: '0x000000000000000000000000560eff0dd24c90f6a090a9dd5b64701de6416627'
  says: a sender is set for Manta, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x4041381e947cfd3d483d67a25c6aa9dc924250c5', 30217]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Manta counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000004041381e947cfd3d483d67a25c6aa9dc924250c50000000000000000000000000000000000000000000000000000000000007609'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Manta counts with 3 required verifiers, no optional one
  for: [what, evidence-2, justification]
- id: quorum-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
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
  args: ['0x4041381e947cfd3d483d67a25c6aa9dc924250c5']
  is: '0x55b259d79d6f9cdaa5eb8972bc0f14594cd59d35'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f900000000000000000000000004041381e947cfd3d483d67a25c6aa9dc924250c5000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076090000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x55b259d79d6f9cdaa5eb8972bc0f14594cd59d35'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f900000000000000000000000004041381e947cfd3d483d67a25c6aa9dc924250c5000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076090000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-key
  code: '0x55b259d79d6f9cdaa5eb8972bc0f14594cd59d35'
  is: empty
  says: that account is a plain key
  for: [notes]
- id: delegate-sent
  nonce: '0x55b259d79d6f9cdaa5eb8972bc0f14594cd59d35'
  min: 88
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0x4041381e947cfd3d483d67a25c6aa9dc924250c5'
  fn: owner()(address)
  is: '0x55b259d79d6f9cdaa5eb8972bc0f14594cd59d35'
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran at block 26,740,000: the Manta route needs five forged keys (quorums 2, 2, 1), one plain owner-delegate key (nonce 88) can switch the verifiers first, the run mints and refuses one verifier short, and the peer was read (an adapter holding none)."
  claims: "7d6d3517ba9a8978142e3bf195e7a621691539817338a567fd543a904392177e"
related: []
---

## What happens

This LayerZero bridge mints mBTC when a message from Manta says so. Five forged verifier keys are enough, or one key of the owner 0x55b259d7, which is also the delegate and can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0x4041381e947cfd3d483d67a25c6aa9dc924250c5#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x55b259d79d6f9cdaa5eb8972bc0f14594cd59d35) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Manta through once three verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt), test keys in the verifiers' place mint 0.001364 mBTC, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 84.

A sender is set for one chain, Manta; the route asks for three required verifiers (0x38027580 quorum 2, 0x589dedbd quorum 2 and 0xa4fe5a5b quorum 1: five keys). Who can change it: 0x55b259d7, a plain key that has sent 88 transactions, is the owner and the endpoint delegate (switch; refused from another account), and one key of it is fewer than the route's five.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,188 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x55b259d79d6f9cdaa5eb8972bc0f14594cd59d35
- Sourcify for 0x4041381e947cfd3d483d67a25c6aa9dc924250c5: verified, name MToken
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0x55b259d7, the owner and delegate (plain key, 88 transactions sent), can set the verifiers at once (switch); the route needs five, so one key is fewer.
- Peers on other chains (peers-read): the Manta peer is an adapter whose token() is another contract (0x1468177d) and it holds none of it, so no originals are locked.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7577): every open route read; the front names the owner's one key; peers scanned.
