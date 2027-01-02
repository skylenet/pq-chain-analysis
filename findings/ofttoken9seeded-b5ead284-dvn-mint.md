---
id: ofttoken9seeded-b5ead284-dvn-mint
format: 2
title: Forged bridge messages mint wSOL without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0xb5ead284cd00fd0eb37e84327a4ee781172a07d6'
  name: OFTToken9Seeded
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xb5ead284cd00fd0eb37e84327a4ee781172a07d6#code
  proxy_of: '0xf884efd49e89d9f7bb3d986012cc7540daaf27ee'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0x3c8e1dade84091ae00feedb8745c397cffae1390'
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
  source: '0xf884efd49e89d9f7bb3d986012cc7540daaf27ee'
  file: '@layerzerolabs/oft-evm-upgradeable/contracts/oft/OFTUpgradeable.sol'
  line: 94
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0xb5ead284cd00fd0eb37e84327a4ee781172a07d6'
  fn: symbol()(string)
  is: wSOL
  says: the token's symbol
  for: [what]
- id: supply
  call: '0xb5ead284cd00fd0eb37e84327a4ee781172a07d6'
  fn: totalSupply()(uint256)
  is: 140699487000
  says: the supply the token reports is 140.699487 wSOL
  for: [evidence-3, notes]
- id: self-token
  call: '0xb5ead284cd00fd0eb37e84327a4ee781172a07d6'
  fn: token()(address)
  is: '0xb5ead284cd00fd0eb37e84327a4ee781172a07d6'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0xb5ead284cd00fd0eb37e84327a4ee781172a07d6'
  fn: peers(uint32)(bytes32)
  args: [30168]
  is: '0x8177cb5ce8e1e7e72f317b18231ca4cdce3faec3ecaf18ab97fb1d523a5fb279'
  says: a sender is set for Solana, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xb5ead284cd00fd0eb37e84327a4ee781172a07d6', 30168]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Solana counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000b5ead284cd00fd0eb37e84327a4ee781172a07d600000000000000000000000000000000000000000000000000000000000075d8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Solana counts with 3 required verifiers, no optional one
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
- id: signer-38027580-1
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0x0f1c93bd0615ff0c495d0eed0c57cc7cb37a0647']
  is: true
  says: one of the 2 signers of the quorum-2 verifier 0x38027580
  for: [what, notes]
- id: signer-38027580-2
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0xa456953c79c10d853d5e2f44395dae363e267206']
  is: true
  says: one of the 2 signers of the quorum-2 verifier 0x38027580
  for: [what, notes]
- id: size-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signerSize()(uint64)
  is: 2
  says: its signer set is exactly 2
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
- id: not-0f1c-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x0f1c93bd0615ff0c495d0eed0c57cc7cb37a0647']
  is: false
  says: a signer of 0x38027580 is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-a456-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0xa456953c79c10d853d5e2f44395dae363e267206']
  is: false
  says: a signer of 0x38027580 is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-6a2f-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x6a2fd45c6d6070ed25e5cd7d7142b9a54afeba5a']
  is: false
  says: a signer of 0xa4fe5a5b is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-6a2f-in-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0x6a2fd45c6d6070ed25e5cd7d7142b9a54afeba5a']
  is: false
  says: a signer of 0xa4fe5a5b is not a signer of 0x38027580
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
  args: ['0xb5ead284cd00fd0eb37e84327a4ee781172a07d6']
  is: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000b5ead284cd00fd0eb37e84327a4ee781172a07d6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000b5ead284cd00fd0eb37e84327a4ee781172a07d6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-code
  code: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  is: contract
  says: that account is a contract
  for: [notes]
- id: delegate-threshold
  call: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  fn: getThreshold()(uint256)
  is: 1
  says: it is a Safe that needs 1 of its 2 owners
  for: [notes]
- id: delegate-owners
  call: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  fn: getOwners()(address[])
  is: ['0x12d612647e8bcacec9148e477cade67bd07abc78', '0x5f8d40613d49179376a200cc808d322f4331453a']
  says: 'its two owners: a Timelock and a Safe'
  for: [notes]
- id: delegate-nonce
  call: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  fn: nonce()(uint256)
  is: 69
  says: transactions the Safe has sent
  for: [notes]
- id: timelock-delay
  call: '0x12d612647e8bcacec9148e477cade67bd07abc78'
  fn: getMinDelay()(uint256)
  is: 86400
  says: the Timelock waits one day before it executes
  for: [notes]
- id: timelock-admin
  call: '0x12d612647e8bcacec9148e477cade67bd07abc78'
  fn: hasRole(bytes32,address)(bool)
  args: ['0x0000000000000000000000000000000000000000000000000000000000000000', '0x12d612647e8bcacec9148e477cade67bd07abc78']
  is: true
  says: the Timelock is its own admin
  for: [notes]
- id: timelock-proposer
  call: '0x12d612647e8bcacec9148e477cade67bd07abc78'
  fn: hasRole(bytes32,address)(bool)
  args: ['0xb09aa5aeb3702cfd50b6b62bc4532604938f21248a27a1d5ca736082b6819cc1', '0x169a99b9958386a5d91e732ed08b344946a92391']
  is: true
  says: the Timelock takes proposals from the Safe 0x169a99b9
  for: [notes]
- id: timelock-executor-1
  call: '0x12d612647e8bcacec9148e477cade67bd07abc78'
  fn: hasRole(bytes32,address)(bool)
  args: ['0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63', '0x6074595197e5637c1b50fde0e6244ff43634289b']
  is: true
  says: the Timelock lets 0x60745951 execute a scheduled switch
  for: [notes]
- id: timelock-executor-2
  call: '0x12d612647e8bcacec9148e477cade67bd07abc78'
  fn: hasRole(bytes32,address)(bool)
  args: ['0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63', '0x7e1fbf7631ecba68d08bc75534c0c56bb5600ad6']
  is: true
  says: the Timelock lets 0x7e1fbf76 execute a scheduled switch
  for: [notes]
- id: timelock-executor-3
  call: '0x12d612647e8bcacec9148e477cade67bd07abc78'
  fn: hasRole(bytes32,address)(bool)
  args: ['0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63', '0x1034487e0b3442ab302b8368713773abeeef2e44']
  is: true
  says: the Timelock lets 0x1034487e execute a scheduled switch
  for: [notes]
- id: timelock-executor-4
  call: '0x12d612647e8bcacec9148e477cade67bd07abc78'
  fn: hasRole(bytes32,address)(bool)
  args: ['0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63', '0x192b678f988738e7f5e2641b3ef0cde603566705']
  is: true
  says: the Timelock lets 0x192b678f execute a scheduled switch
  for: [notes]
- id: timelock-executor-5
  call: '0x12d612647e8bcacec9148e477cade67bd07abc78'
  fn: hasRole(bytes32,address)(bool)
  args: ['0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63', '0x87327f19d857ae3530169acea0edd4ab1064229e']
  is: true
  says: the Timelock lets 0x87327f19 execute a scheduled switch
  for: [notes]
- id: proposer-safe-threshold
  call: '0x169a99b9958386a5d91e732ed08b344946a92391'
  fn: getThreshold()(uint256)
  is: 3
  says: the proposer Safe needs 3 of its 5 owners
  for: [notes]
- id: proposer-safe-owners
  call: '0x169a99b9958386a5d91e732ed08b344946a92391'
  fn: getOwners()(address[])
  is: ['0x6074595197e5637c1b50fde0e6244ff43634289b', '0x7e1fbf7631ecba68d08bc75534c0c56bb5600ad6', '0x1034487e0b3442ab302b8368713773abeeef2e44', '0x192b678f988738e7f5e2641b3ef0cde603566705', '0x87327f19d857ae3530169acea0edd4ab1064229e']
  says: the proposer Safe owners are five plain keys
  for: [notes]
- id: proposer-safe-nonce
  call: '0x169a99b9958386a5d91e732ed08b344946a92391'
  fn: nonce()(uint256)
  is: 231
  says: transactions the proposer Safe has sent
  for: [notes]
- id: nested-safe-threshold
  call: '0x5f8d40613d49179376a200cc808d322f4331453a'
  fn: getThreshold()(uint256)
  is: 6
  says: the other owner, a Safe, needs 6 of its 8 owners
  for: [notes]
- id: nested-safe-owners
  call: '0x5f8d40613d49179376a200cc808d322f4331453a'
  fn: getOwners()(address[])
  is: ['0x6074595197e5637c1b50fde0e6244ff43634289b', '0x7e1fbf7631ecba68d08bc75534c0c56bb5600ad6', '0x1034487e0b3442ab302b8368713773abeeef2e44', '0x192b678f988738e7f5e2641b3ef0cde603566705', '0x87327f19d857ae3530169acea0edd4ab1064229e', '0x5759c0b7e9dd894c1c4516558ee739746cf43f4f', '0x5b216a8fdf0dc78807730a17edc0374603e3666e', '0x8c9ab48884c20f5760f5ab57cfe0a02b7b43e9c6']
  says: the nested Safe owners are eight plain keys
  for: [notes]
- id: proposer-owner-sent-1
  nonce: '0x7e1fbf7631ecba68d08bc75534c0c56bb5600ad6'
  min: 45
  says: 'transactions 0x7e1fbf76 has sent: one of the proposer Safe keys'
  for: [notes]
- id: proposer-owner-sent-2
  nonce: '0x1034487e0b3442ab302b8368713773abeeef2e44'
  min: 55
  says: 'transactions 0x1034487e has sent: one of the proposer Safe keys'
  for: [notes]
- id: proposer-owner-sent-3
  nonce: '0x192b678f988738e7f5e2641b3ef0cde603566705'
  min: 63
  says: 'transactions 0x192b678f has sent: one of the proposer Safe keys'
  for: [notes]
- id: proposer-owner-sent-4
  nonce: '0x87327f19d857ae3530169acea0edd4ab1064229e'
  min: 170
  says: 'transactions 0x87327f19 has sent: one of the proposer Safe keys'
  for: [notes]
- id: owner
  call: '0xb5ead284cd00fd0eb37e84327a4ee781172a07d6'
  fn: owner()(address)
  is: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  says: the owner, who sets the senders and the delegate
  for: [notes]
- id: proxy-admin-owner
  call: '0x3c8e1dade84091ae00feedb8745c397cffae1390'
  fn: owner()(address)
  is: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  says: the proxy admin 0x3c8e1dad is owned by the same Safe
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
  says: 'peers read on its own chain: the Solana peer is an Adapter store that locks 140.699487 wSOL, far under $1M'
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran ok at block 26,740,000: one Solana route with five verifier keys, the proposer Safe's three keys can switch first, and the Solana peer locks 140.7 wSOL."
  claims: "66501ac5226c4a080f472adca8c89567ded2c62c87e6aa6139fdfc933080d3e5"
related: []
---

## What happens

This LayerZero bridge mints wSOL when a message from Solana says so. Five forged verifier keys are enough, or three keys of the owner Safe's Timelock path, which can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0xf884efd49e89d9f7bb3d986012cc7540daaf27ee#code) mints whatever amount a delivered message states.
- [Its owner Safe](https://etherscan.io/address/0x62c004a89edbd7becbdf54e14779b7e7f5b390f7) may replace the verifiers: its Timelock takes a 3-of-5 proposal, executed after a day. [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Solana through once three verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 140 wSOL, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 94.

A sender is set for one chain, Solana; the route asks for three required verifiers (0x38027580 quorum 2, 0x589dedbd quorum 2 and 0xa4fe5a5b quorum 1: five keys), and the three share no signer. Who can change it: the owner and endpoint delegate is the Safe 0x62c004a8 (1 of 2 owners), owned by the Timelock 0x12d61264 (delay one day) and the Safe 0x5f8d4061 (6 of 8). The Timelock's proposer is the Safe 0x169a99b9 (3 of 5 owners) and its executors are five plain keys, the same five that own the proposer Safe. Three keys of the proposer Safe, one of them an executor, schedule the switch and, after the day, execute it; the nested Safe needs six. Three is fewer than the route's five.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 2,739 bytes
- EIP-1967 implementation slot at block 26,740,000: 0xf884efd49e89d9f7bb3d986012cc7540daaf27ee
- EIP-1967 admin slot at block 26,740,000: 0x3c8e1dade84091ae00feedb8745c397cffae1390
- Sourcify for 0xb5ead284cd00fd0eb37e84327a4ee781172a07d6: verified, name TransparentUpgradeableProxy
- Sourcify for 0xf884efd49e89d9f7bb3d986012cc7540daaf27ee: verified, name OFTToken9Seeded
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: three, through the team's own Safe. The owner Safe 0x62c004a8 (1 of 2) is owned by the Timelock 0x12d61264 and the nested Safe 0x5f8d4061 (6 of 8); the Timelock's proposer Safe 0x169a99b9 needs 3 of its 5 owners, and one of the five executors (the same five keys) executes after the one-day delay. The Solana route needs five. The proxy admin 0x3c8e1dad is owned by the same Safe.
- Peers on other chains (peers-read): the Solana peer is an Adapter store (program 46KaqgEC2, upgrade authority 3q6mZWhx) that locks 140.699487 wSOL in escrow, about $8,090 at the market price found; its PeerConfig for Ethereum is this token and it has no rate limiter, so a genuine message from Ethereum releases that wSOL. Far under $1M, so `value.basis` stays held.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the three keys of the owner Safe's Timelock path; the Solana peer read.
