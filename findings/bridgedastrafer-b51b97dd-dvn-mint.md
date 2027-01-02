---
id: bridgedastrafer-b51b97dd-dvn-mint
format: 2
title: Forged bridge messages mint ASTRAFER without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0xb51b97dd5569fab69495316b5a065cccff4b829d'
  name: BridgedAstrafer
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xb51b97dd5569fab69495316b5a065cccff4b829d#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x9169bad0878f16267cfaeb12e83f8cedbf9ec2ae'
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
  source: '0xb51b97dd5569fab69495316b5a065cccff4b829d'
  file: '@layerzerolabs/lz-evm-oapp-v2/contracts/oft/OFT.sol'
  line: 82
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0xb51b97dd5569fab69495316b5a065cccff4b829d'
  fn: symbol()(string)
  is: ASTRAFER
  says: the token's symbol
  for: [what]
- id: supply
  call: '0xb51b97dd5569fab69495316b5a065cccff4b829d'
  fn: totalSupply()(uint256)
  is: 97377274000000000000
  says: the supply the token reports is 97.377274 ASTRAFER
  for: [evidence-3, notes]
- id: self-token
  call: '0xb51b97dd5569fab69495316b5a065cccff4b829d'
  fn: token()(address)
  is: '0xb51b97dd5569fab69495316b5a065cccff4b829d'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0xb51b97dd5569fab69495316b5a065cccff4b829d'
  fn: peers(uint32)(bytes32)
  args: [30101]
  is: '0x000000000000000000000000a7f18d7a493c80378253b8129cbcfdfa85ddb7c8'
  says: a sender is set for Ethereum, so its messages are accepted
  for: [what, notes]
- id: peer-30109
  call: '0xb51b97dd5569fab69495316b5a065cccff4b829d'
  fn: peers(uint32)(bytes32)
  args: [30109]
  is: '0x000000000000000000000000a7f18d7a493c80378253b8129cbcfdfa85ddb7c8'
  says: a sender is set for Polygon, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xb51b97dd5569fab69495316b5a065cccff4b829d', 30101]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Ethereum counts
  for: [evidence-2, notes]
- id: library-30109
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xb51b97dd5569fab69495316b5a065cccff4b829d', 30109]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Polygon counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000b51b97dd5569fab69495316b5a065cccff4b829d0000000000000000000000000000000000000000000000000000000000007595'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Ethereum counts with 4 required verifiers, no optional one
  for: [what, evidence-2, justification]
- id: verifiers-30109
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000b51b97dd5569fab69495316b5a065cccff4b829d000000000000000000000000000000000000000000000000000000000000759d'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000007800000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Polygon counts with 4 required verifiers, no optional one
  for: [what, evidence-2, notes]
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
  args: ['0xb51b97dd5569fab69495316b5a065cccff4b829d']
  is: '0x9169bad0878f16267cfaeb12e83f8cedbf9ec2ae'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000b51b97dd5569fab69495316b5a065cccff4b829d000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759d0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000007800000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  from: '0x9169bad0878f16267cfaeb12e83f8cedbf9ec2ae'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000b51b97dd5569fab69495316b5a065cccff4b829d000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759d0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000007800000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-key
  code: '0x9169bad0878f16267cfaeb12e83f8cedbf9ec2ae'
  is: empty
  says: that account is a plain key
  for: [notes]
- id: delegate-sent
  nonce: '0x9169bad0878f16267cfaeb12e83f8cedbf9ec2ae'
  min: 10
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0xb51b97dd5569fab69495316b5a065cccff4b829d'
  fn: owner()(address)
  is: '0x9169bad0878f16267cfaeb12e83f8cedbf9ec2ae'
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran at block 26,740,000: both routes need six forged keys (quorums 2, 2, 1, 1), one plain owner-delegate key (nonce 10) can switch the verifiers first, the run mints and refuses one verifier short, and the peers were read (a 97.38 ASTRAFER lockbox on Polygon, far under $1M)."
  claims: "d85cb04d46bbeeff4b31662dac8c2f91272a3ab47a1b07c89fd2690a6c66f9d1"
related: []
---

## What happens

This LayerZero bridge mints ASTRAFER when a message from Polygon or Ethereum says so. Six forged verifier keys are enough on either route, or one key of the owner 0x9169bad0, which is also the delegate and can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0xb51b97dd5569fab69495316b5a065cccff4b829d#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x9169bad0878f16267cfaeb12e83f8cedbf9ec2ae) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message through once four verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt), test keys in the verifiers' place mint 97.38 ASTRAFER, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 82.

Peers are set for 2 chains, Ethereum and Polygon; both ask for the same four required verifiers (0x38027580 quorum 2, 0x589dedbd quorum 2, 0xa4fe5a5b quorum 1 and 0xa59ba433 quorum 1: six keys). The run uses Polygon. Who can change it: 0x9169bad0, a plain key that has sent 10 transactions, is the owner and the endpoint delegate (switch; refused from another account); one key of it is fewer than the six the routes need.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,172 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x9169bad0878f16267cfaeb12e83f8cedbf9ec2ae
- Sourcify for 0xb51b97dd5569fab69495316b5a065cccff4b829d: verified, name BridgedAstrafer
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0x9169bad0, the owner and delegate (plain key, 10 transactions sent), can set the verifiers at once (switch); both routes need six, so one key is fewer.
- Peers on other chains (peers-read): the Ethereum peer 0xa7f18d7a has no code on Ethereum; the Polygon peer 0xa7f18d7a holds 97.377274 ASTRAFER in a lockbox, about $0.13 at the market price found. Far under $1M, so `value.basis` stays held.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7577): every open route read; the front names the owner's one key; peers scanned.
