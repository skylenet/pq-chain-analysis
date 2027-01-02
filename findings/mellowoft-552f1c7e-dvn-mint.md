---
id: mellowoft-552f1c7e-dvn-mint
format: 2
title: Forged bridge messages mint lskETH-OFT without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e'
  name: MellowOFT
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0xa62243c7a36e74d8280781242a3b0e019ce74e64'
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
  source: '0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e'
  file: lib/devtools/packages/oft-evm/contracts/OFT.sol
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e'
  fn: symbol()(string)
  is: lskETH-OFT
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e'
  fn: totalSupply()(uint256)
  is: 0
  says: the supply the token reports is 0.000000 lskETH-OFT
  for: [evidence-3, notes]
- id: self-token
  call: '0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e'
  fn: token()(address)
  is: '0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e'
  fn: peers(uint32)(bytes32)
  args: [30321]
  is: '0x0000000000000000000000001ddbebd9aabe4b9660d9bba5de2949da1ae4d229'
  says: a sender is set for Lisk, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e', 30321]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Lisk counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000552f1c7e18bc2013c7feec7b8f2cb18c8461469e0000000000000000000000000000000000000000000000000000000000007671'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Lisk counts with 2 required verifiers, no optional one
  for: [what, evidence-2, justification]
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
- id: signer-a4fe5a5b
  call: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  fn: signers(address)(bool)
  args: ['0x6a2fd45c6d6070ed25e5cd7d7142b9a54afeba5a']
  is: true
  says: the one signer of the quorum-1 verifier 0xa4fe5a5b
  for: [what, notes]
- id: size-a4fe5a5b
  call: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  fn: signerSize()(uint64)
  is: 1
  says: its signer set is exactly 1
  for: [what, notes]
- id: signer-a59ba433-1
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args: ['0x86f0f839417da25586832187967fb830b9bc1d75']
  is: true
  says: one of the 2 signers of the quorum-1 verifier 0xa59ba433
  for: [what, notes]
- id: signer-a59ba433-2
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args: ['0x598ca3934788fdf2e8dc31a749a45609c54e64f7']
  is: true
  says: one of the 2 signers of the quorum-1 verifier 0xa59ba433
  for: [what, notes]
- id: size-a59ba433
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signerSize()(uint64)
  is: 2
  says: its signer set is exactly 2
  for: [what, notes]
- id: not-6a2f-in-a59ba433
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args: ['0x6a2fd45c6d6070ed25e5cd7d7142b9a54afeba5a']
  is: false
  says: a signer of 0xa4fe5a5b is not a signer of 0xa59ba433
  for: [what, notes]
- id: dvn-ecdsa-a4fe5a5b
  source: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  file: contracts/uln/dvn/MultiSig.sol
  line: 104
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: dvn-duplicates-a4fe5a5b
  source: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  file: contracts/uln/dvn/MultiSig.sol
  line: 107
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e']
  is: '0xa62243c7a36e74d8280781242a3b0e019ce74e64'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000552f1c7e18bc2013c7feec7b8f2cb18c8461469e000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076710000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  from: '0xa62243c7a36e74d8280781242a3b0e019ce74e64'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000552f1c7e18bc2013c7feec7b8f2cb18c8461469e000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076710000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-code
  code: '0xa62243c7a36e74d8280781242a3b0e019ce74e64'
  is: contract
  says: that account is a contract
  for: [notes]
- id: delegate-threshold
  call: '0xa62243c7a36e74d8280781242a3b0e019ce74e64'
  fn: getThreshold()(uint256)
  is: 5
  says: it is a Safe that needs 5 of its 8 owners
  for: [notes]
- id: delegate-owners
  call: '0xa62243c7a36e74d8280781242a3b0e019ce74e64'
  fn: getOwners()(address[])
  is: ['0x185111c113d9b19ea4c424d3cd8628a1ee09be6a', '0x06c3992a6067bea8fb3af7f004edebc13656761f', '0x44a388bbd782ae1d7f4542aeb6c3569e2cfdf5a1', '0x8888843c607f4bbd6ad72128f478085256bdd15d', '0x93db2e90f8b2b073010b425f9350202330bd923e', '0xe83e43af6a8290ad77d0717c496841dd88e1d869', '0xa563feea4028fada193f1c1f454d446eeaa6cfd7', '0xf602d3816bc63fc5f5dc87bb56c537d0d0078532']
  says: its eight owners
  for: [notes]
- id: delegate-nonce
  call: '0xa62243c7a36e74d8280781242a3b0e019ce74e64'
  fn: nonce()(uint256)
  is: 3
  says: transactions the Safe has sent
  for: [notes]
- id: owner
  call: '0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e'
  fn: owner()(address)
  is: '0xa62243c7a36e74d8280781242a3b0e019ce74e64'
  says: the owner, who sets the senders and the delegate
  for: [notes]
- id: run
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt
  says: 'the run on a fork: minted with test keys, and refused with one verifier missing'
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/MintersBelow40.t.sol
  says: the test that made it
  for: [evidence-3, notes]
- id: peers-read
  ref: https://github.com/skylenet/pq-chain-analysis/blob/f850653da524d7dc3db21f64557ffd3f7a886d5f/minter-peers-7613/README.md
  says: 'the Lisk peer could not be read: the Lisk Chain shut down on 2 November 2026 and its endpoints no longer answer'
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
  note: "tools/verify_card.py, another model, from --prepare: The Lisk route read with two keys, the owner Safe needs five to switch, and every check re-ran ok at block 26,740,000."
  claims: "11bf832380cb80cb78b497b420d2601dcb9555ed78d41279abfa62cc50186b39"
related: []
---

## What happens

This LayerZero bridge mints lskETH-OFT when a message from Lisk says so. Two forged verifier keys of its one route are enough; the owner Safe 0xa62243c7 needs 5 of its 8 owners to switch the verifiers, so two keys on the route are fewer.

## Evidence

- [Its code](https://etherscan.io/address/0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Lisk through once two verifiers sign it: 0xa4fe5a5b and 0xa59ba433, one key each.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 1,000 lskETH-OFT, with no supply here before; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

A sender is set for one chain, Lisk; the route asks for two required verifiers (0xa4fe5a5b quorum 1 of its 1 signer and 0xa59ba433 quorum 1 of its 2: two keys), and they share no signer. The run uses Lisk. Who can change it: 0xa62243c7, a Safe that needs 5 of its 8 owners, is the owner and the endpoint delegate (switch; refused from another account). Five keys of the Safe are more than the route's two.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,244 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xa62243c7a36e74d8280781242a3b0e019ce74e64
- Sourcify for 0x552f1c7e18bc2013c7feec7b8f2cb18c8461469e: verified, name MellowOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted 1,000 new tokens, the supply here being 0; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: two, on the Lisk route: 0xa4fe5a5b's one signer plus one of 0xa59ba433's two. The owner Safe 0xa62243c7 needs 5 of its 8 owners, which is more.
- Peers on other chains (peers-read): the one peer, on Lisk (eid 30321), could not be read. The Lisk Chain shut down on 2 November 2026 and its public endpoints no longer answer; no peer state is claimed.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the two keys of the Lisk route; the Lisk peer could not be read because the chain closed.
