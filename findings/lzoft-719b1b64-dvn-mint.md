---
id: lzoft-719b1b64-dvn-mint
format: 2
title: Forged bridge messages mint TOFT without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  name: LzOFT
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x719b1b6478aa1eb4de82f223e5b389045e234502#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x72ac832981e8193b0333a4a9db33efec1ff5a89f'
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
  source: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  file: '@layerzerolabs/lz-evm-oapp-v2/contracts/oft/OFT.sol'
  line: 84
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  fn: symbol()(string)
  is: TOFT
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  fn: totalSupply()(uint256)
  is: 0
  says: the supply the token reports is 0.000000 TOFT
  for: [evidence-3, notes]
- id: self-token
  call: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  fn: token()(address)
  is: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  fn: peers(uint32)(bytes32)
  args: [30106]
  is: '0x000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e234502'
  says: a sender is set for Avalanche, so its messages are accepted
  for: [what, notes]
- id: peer-30110
  call: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  fn: peers(uint32)(bytes32)
  args: [30110]
  is: '0x000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e234502'
  says: a sender is set for Arbitrum, so its messages are accepted
  for: [what, notes]
- id: peer-30181
  call: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  fn: peers(uint32)(bytes32)
  args: [30181]
  is: '0x000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e234502'
  says: a sender is set for Mantle, so its messages are accepted
  for: [what, notes]
- id: peer-30184
  call: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e234502'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x719b1b6478aa1eb4de82f223e5b389045e234502', 30106]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Avalanche counts
  for: [evidence-2, notes]
- id: library-30110
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x719b1b6478aa1eb4de82f223e5b389045e234502', 30110]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Arbitrum counts
  for: [evidence-2, notes]
- id: library-30181
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x719b1b6478aa1eb4de82f223e5b389045e234502', 30181]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Mantle counts
  for: [evidence-2, notes]
- id: library-30184
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x719b1b6478aa1eb4de82f223e5b389045e234502', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e234502000000000000000000000000000000000000000000000000000000000000759a'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df2000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Avalanche counts with 2 required verifier and 1 of 3 optional
  for: [what, evidence-2, justification]
- id: verifiers-30110
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e234502000000000000000000000000000000000000000000000000000000000000759e'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df2000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Arbitrum counts with 2 required verifier and 1 of 3 optional
  for: [what, evidence-2, notes]
- id: verifiers-30181
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e23450200000000000000000000000000000000000000000000000000000000000075e5'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df20000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  says: a message from Mantle counts with 2 required verifier and 1 of 3 optional
  for: [what, evidence-2, notes]
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e23450200000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df2000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Base counts with 2 required verifier and 1 of 3 optional
  for: [what, evidence-2, notes]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-d56e4eab
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-7a23612f
  call: '0x7a23612f07d81f16b26cf0b5a4c3eca0e8668df2'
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
- id: signer-d56e4eab-1
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signers(address)(bool)
  args: ['0x0d099360a069359fe7c9503ab44cbcb9eb2a7466']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0xd56e4eab
  for: [what, notes]
- id: signer-d56e4eab-2
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signers(address)(bool)
  args: ['0x94bc8ba19b4cce7aac14e2679942fc567e027c67']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0xd56e4eab
  for: [what, notes]
- id: signer-d56e4eab-3
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signers(address)(bool)
  args: ['0xddbdc840164da20bcf6aa85c3957396c14642ab1']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0xd56e4eab
  for: [what, notes]
- id: size-d56e4eab
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signerSize()(uint64)
  is: 3
  says: its signer set is exactly 3
  for: [what, notes]
- id: signer-7a23612f
  call: '0x7a23612f07d81f16b26cf0b5a4c3eca0e8668df2'
  fn: signers(address)(bool)
  args: ['0x20cbb0a8dd90fb5f0f9a88ae74896a82a7a4fd13']
  is: true
  says: the one signer of the quorum-1 verifier 0x7a23612f
  for: [what, notes]
- id: size-7a23612f
  call: '0x7a23612f07d81f16b26cf0b5a4c3eca0e8668df2'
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
- id: not-0d09-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x0d099360a069359fe7c9503ab44cbcb9eb2a7466']
  is: false
  says: a signer of 0xd56e4eab is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-94bc-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x94bc8ba19b4cce7aac14e2679942fc567e027c67']
  is: false
  says: a signer of 0xd56e4eab is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-ddbd-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0xddbdc840164da20bcf6aa85c3957396c14642ab1']
  is: false
  says: a signer of 0xd56e4eab is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-20cb-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x20cbb0a8dd90fb5f0f9a88ae74896a82a7a4fd13']
  is: false
  says: a signer of 0x7a23612f is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-86f0-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x86f0f839417da25586832187967fb830b9bc1d75']
  is: false
  says: a signer of 0xa59ba433 is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-598c-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x598ca3934788fdf2e8dc31a749a45609c54e64f7']
  is: false
  says: a signer of 0xa59ba433 is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-20cb-in-a59ba433
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args: ['0x20cbb0a8dd90fb5f0f9a88ae74896a82a7a4fd13']
  is: false
  says: a signer of 0x7a23612f is not a signer of 0xa59ba433
  for: [what, notes]
- id: not-20cb-in-d56e4eab
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signers(address)(bool)
  args: ['0x20cbb0a8dd90fb5f0f9a88ae74896a82a7a4fd13']
  is: false
  says: a signer of 0x7a23612f is not a signer of 0xd56e4eab
  for: [what, notes]
- id: not-86f0-in-d56e4eab
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signers(address)(bool)
  args: ['0x86f0f839417da25586832187967fb830b9bc1d75']
  is: false
  says: a signer of 0xa59ba433 is not a signer of 0xd56e4eab
  for: [what, notes]
- id: not-598c-in-d56e4eab
  call: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  fn: signers(address)(bool)
  args: ['0x598ca3934788fdf2e8dc31a749a45609c54e64f7']
  is: false
  says: a signer of 0xa59ba433 is not a signer of 0xd56e4eab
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
- id: dvn-ecdsa-d56e4eab
  source: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  file: contracts/uln/MultiSig.sol
  line: 65
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: dvn-duplicates-d56e4eab
  source: '0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc'
  file: contracts/uln/MultiSig.sol
  line: 68
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0x719b1b6478aa1eb4de82f223e5b389045e234502']
  is: '0x72ac832981e8193b0333a4a9db33efec1ff5a89f'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e234502000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759a0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df2000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  from: '0x72ac832981e8193b0333a4a9db33efec1ff5a89f'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000719b1b6478aa1eb4de82f223e5b389045e234502000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759a0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df2000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-key
  code: '0x72ac832981e8193b0333a4a9db33efec1ff5a89f'
  is: empty
  says: that account is a plain key
  for: [notes]
- id: delegate-sent
  nonce: '0x72ac832981e8193b0333a4a9db33efec1ff5a89f'
  min: 25
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0x719b1b6478aa1eb4de82f223e5b389045e234502'
  fn: owner()(address)
  is: '0x72ac832981e8193b0333a4a9db33efec1ff5a89f'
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
  says: 'every peer set on Ethereum at the block, read on its own chain: all four burn and mint and hold none'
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
  note: "tools/verify_card.py, another model, from --prepare: All four routes read (Mantle four keys, the others five), the owner's one key switches first, and every check re-ran ok at block 26,740,000."
  claims: "eb496f87da0a45fbcd4333cb2518006308c8297d3c45a7f24f0ae7a744153b61"
related: []
---

## What happens

This LayerZero bridge mints TOFT when a message from Avalanche, Arbitrum, Mantle or Base says so. Four forged verifier keys are enough on the Mantle route (five on the other three), or one key of the owner 0x72ac8329, which is also the delegate and can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0x719b1b6478aa1eb4de82f223e5b389045e234502#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x72ac832981e8193b0333a4a9db33efec1ff5a89f) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Avalanche through once three verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 1,000 TOFT, with no supply here before; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 84.

Peers are set for 4 chains: Avalanche, Arbitrum, Mantle and Base. Avalanche, Arbitrum and Base ask for two required verifiers (0x589dedbd quorum 2 and 0xd56e4eab quorum 2: four keys) plus one of three optional verifiers (0x38027580 quorum 2, 0x7a23612f quorum 1 and 0xa59ba433 quorum 1), so one more key: five. Mantle asks for 0x589dedbd quorum 2 and 0x7a23612f quorum 1 plus one of 0x38027580, 0xa59ba433 and 0xd56e4eab, so 2 + 1 + 1 = four keys. The weakest route is Mantle, four keys, and the verifiers on it share no signer. The run uses Avalanche. Who can change it: 0x72ac8329, a plain key that has sent 25 transactions, is the owner and the endpoint delegate (switch; refused from another account), and one key of it is fewer than the weakest route's four.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,472 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x72ac832981e8193b0333a4a9db33efec1ff5a89f
- Sourcify for 0x719b1b6478aa1eb4de82f223e5b389045e234502: verified, name LzOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted 1,000 new tokens, the supply here being 0; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0x72ac8329, the owner and delegate (plain key, 25 transactions sent), can set the verifiers at once (switch); the weakest route, Mantle, needs four (0x589dedbd quorum 2 plus 0x7a23612f quorum 1 plus 0xa59ba433 quorum 1), the other three five, so one key is fewer.
- Peers on other chains (peers-read): on Arbitrum, Mantle and Base token() is the peer itself and its own balance is 0, so those peers burn and mint; the Avalanche peer 0x719b1b64 is an adapter whose token() is 0x420fca01 and it holds none. No peer holds TOFT.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the owner's one key; peers scanned.
