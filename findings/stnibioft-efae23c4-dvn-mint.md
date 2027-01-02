---
id: stnibioft-efae23c4-dvn-mint
format: 2
title: Forged bridge messages mint stNIBI without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  name: stNibiOFT
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x29e2021753b0c79621347cb0e89106d662f2c9a2'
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
  source: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  file: '@layerzerolabs/oft-evm/contracts/OFT.sol'
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  fn: symbol()(string)
  is: stNIBI
  says: the token's symbol
  for: [what]
- id: supply
  call: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  fn: totalSupply()(uint256)
  is: 1020000000000000000000
  says: the supply the token reports is 1,020.000000 stNIBI
  for: [evidence-3, notes]
- id: self-token
  call: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  fn: token()(address)
  is: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  fn: peers(uint32)(bytes32)
  args: [30109]
  is: '0x0000000000000000000000000a8caa075ad19aa9e6e2effc9d1e3d75cb49ec5f'
  says: a sender is set for Polygon, so its messages are accepted
  for: [what, notes]
- id: peer-30110
  call: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  fn: peers(uint32)(bytes32)
  args: [30110]
  is: '0x0000000000000000000000000a8caa075ad19aa9e6e2effc9d1e3d75cb49ec5f'
  says: a sender is set for Arbitrum, so its messages are accepted
  for: [what, notes]
- id: peer-30184
  call: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x0000000000000000000000000a8caa075ad19aa9e6e2effc9d1e3d75cb49ec5f'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: peer-30369
  call: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  fn: peers(uint32)(bytes32)
  args: [30369]
  is: '0x000000000000000000000000efae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  says: a sender is set for Nibiru, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e', 30109]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Polygon counts
  for: [evidence-2, notes]
- id: library-30110
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e', 30110]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Arbitrum counts
  for: [evidence-2, notes]
- id: library-30184
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: library-30369
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e', 30369]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Nibiru counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000efae23c4c08faea28b2f43bf77a6ff36181c0d3e000000000000000000000000000000000000000000000000000000000000759d'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000008fafae7dd957044088b3d0f67359c327c6200d180000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Polygon counts with 2 required verifiers, no optional one
  for: [what, evidence-2, justification]
- id: verifiers-30110
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000efae23c4c08faea28b2f43bf77a6ff36181c0d3e000000000000000000000000000000000000000000000000000000000000759e'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000008fafae7dd957044088b3d0f67359c327c6200d180000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Arbitrum counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000efae23c4c08faea28b2f43bf77a6ff36181c0d3e00000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000008fafae7dd957044088b3d0f67359c327c6200d180000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Base counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: verifiers-30369
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000efae23c4c08faea28b2f43bf77a6ff36181c0d3e00000000000000000000000000000000000000000000000000000000000076a1'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000008fafae7dd957044088b3d0f67359c327c6200d180000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Nibiru counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-8fafae7d
  call: '0x8fafae7dd957044088b3d0f67359c327c6200d18'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: signer-589dedbd-1
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x03429038953855beec609022284894049746c164']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: signer-589dedbd-2
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x238fc6e3ffa0615925c96b23633f446881978ab5']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: signer-589dedbd-3
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x9b16cf4574c8e1084a3b38c9d8da3631bb200190']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: size-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signerSize()(uint64)
  is: 3
  says: its signer set is exactly 3
  for: [what, notes]
- id: signer-8fafae7d-1
  call: '0x8fafae7dd957044088b3d0f67359c327c6200d18'
  fn: signers(address)(bool)
  args: ['0x5ab40527aa622960e26a171c58011de58dfa5be9']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x8fafae7d
  for: [what, notes]
- id: signer-8fafae7d-2
  call: '0x8fafae7dd957044088b3d0f67359c327c6200d18'
  fn: signers(address)(bool)
  args: ['0x7e1879a1fba74d8107e2e3ee42f5fea5e6500f5b']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x8fafae7d
  for: [what, notes]
- id: signer-8fafae7d-3
  call: '0x8fafae7dd957044088b3d0f67359c327c6200d18'
  fn: signers(address)(bool)
  args: ['0xe4059e1b02d8d74fc82d27bd5006ecc3605d9cec']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x8fafae7d
  for: [what, notes]
- id: size-8fafae7d
  call: '0x8fafae7dd957044088b3d0f67359c327c6200d18'
  fn: signerSize()(uint64)
  is: 3
  says: its signer set is exactly 3
  for: [what, notes]
- id: not-5ab4-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x5ab40527aa622960e26a171c58011de58dfa5be9']
  is: false
  says: a signer of 0x8fafae7d is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-7e18-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x7e1879a1fba74d8107e2e3ee42f5fea5e6500f5b']
  is: false
  says: a signer of 0x8fafae7d is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-e405-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0xe4059e1b02d8d74fc82d27bd5006ecc3605d9cec']
  is: false
  says: a signer of 0x8fafae7d is not a signer of 0x589dedbd
  for: [what, notes]
- id: dvn-ecdsa-589dedbd
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 91
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: dvn-duplicates-589dedbd
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 94
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e']
  is: '0x29e2021753b0c79621347cb0e89106d662f2c9a2'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000efae23c4c08faea28b2f43bf77a6ff36181c0d3e000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759d0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000008fafae7dd957044088b3d0f67359c327c6200d180000000000000000000000000000000000000000000000000000000000000000'
  from: '0x29e2021753b0c79621347cb0e89106d662f2c9a2'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000efae23c4c08faea28b2f43bf77a6ff36181c0d3e000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759d0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000008fafae7dd957044088b3d0f67359c327c6200d180000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-code
  code: '0x29e2021753b0c79621347cb0e89106d662f2c9a2'
  is: delegation
  target: '0xd2e28229f6f2c235e57de2ebc727025a1d0530fb'
  says: that account is a key with an EIP-7702 delegation
  for: [notes]
- id: delegate-sent
  nonce: '0x29e2021753b0c79621347cb0e89106d662f2c9a2'
  min: 68
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e'
  fn: owner()(address)
  is: '0x29e2021753b0c79621347cb0e89106d662f2c9a2'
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
  says: 'peers read on their own chains: the Nibiru peer locks 2,176.215128 stNIBI, far under $1M; the other three hold none'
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
  note: "tools/verify_card.py, another model, from --prepare: All four routes read with four verifier keys, the owner key with 68 transactions can switch first, and every check re-ran ok at block 26,740,000."
  claims: "a403d9590e65af83edb842fc2641027cdee0713a3811e4bf245a0e247ae327f8"
related: []
---

## What happens

This LayerZero bridge mints stNIBI when a message from Polygon, Arbitrum, Base or Nibiru says so. Four forged verifier keys are enough on any route, or one key of the owner 0x29e20217, which is also the delegate and can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e#code) mints whatever amount a delivered message states.
- [One key with an EIP-7702 delegation](https://etherscan.io/address/0x29e2021753b0c79621347cb0e89106d662f2c9a2) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Polygon through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 1,020 stNIBI, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 4 chains: Polygon, Arbitrum, Base and Nibiru. Every route asks for two required verifiers (0x589dedbd quorum 2 of its 3 signers and 0x8fafae7d quorum 2 of its 3: four keys), and the two share no signer. The run uses Polygon. Who can change it: 0x29e20217, a key with an EIP-7702 delegation that has sent 68 transactions, is the owner and the endpoint delegate (switch; refused from another account), and one key of it is fewer than the routes' four.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,539 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x29e2021753b0c79621347cb0e89106d662f2c9a2
- Sourcify for 0xefae23c4c08faea28b2f43bf77a6ff36181c0d3e: verified, name stNibiOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0x29e20217, the owner and delegate (a key with an EIP-7702 delegation, 68 transactions sent), can set the verifiers at once (switch); the four routes each need four (0x589dedbd quorum 2 plus 0x8fafae7d quorum 2), so one key is fewer.
- Peers on other chains (peers-read): on Polygon, Arbitrum and Base token() is the peer itself and its own balance is 0, so those peers burn and mint; the Nibiru peer 0xefae23c4 is an adapter whose token() is 0xca0a9fb5 (stNIBI, 6 decimals) and it holds 2,176.215128 stNIBI in a lockbox, far under $1M. `value.basis` stays held.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the owner's one key; peers scanned.
