---
id: pangeaoftv2-23f76e7a-dvn-mint
format: 2
title: Forged bridge messages mint XANGEA that redeems the originals locked on Solana
status: confirmed
severity: CRITICAL
justification: Forged verifier keys mint XANGEA that redeems the originals locked on Solana; nobody can change the verifiers.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  name: PangeaOFTV2
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x6cf24d9d31b47765902a388538b99dba18ef458f'
value:
  usd: 0
  whose: null
  basis: escrow
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Move holders to a token whose verifiers check post-quantum signatures; closing the Solana route stops the release but leaves the lock stuck.
evidence_level: executed
checks:
- id: mint
  source: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  file: lib/layerzero/oft-evm/contracts/OFT.sol
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for:
  - what
  - evidence-1
- id: symbol
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: symbol()(string)
  is: XANGEA
  says: the token's symbol
  for:
  - what
- id: supply
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: totalSupply()(uint256)
  is: 1000000000000000000
  says: the supply here is 1,000,000,000 XANGEA
  for:
  - evidence-3
  - notes
- id: self-token
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: token()(address)
  is: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for:
  - what
  - notes
- id: local-supply
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: localSupply()(uint256)
  is: 191295905017186000
  says: the balances on Ethereum add up to this; totalSupply() is the figure the platform reports
  for:
  - evidence-3
  - notes
- id: peer
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: peers(uint32)(bytes32)
  args:
  - 30102
  is: '0x000000000000000000000000c425dc27ebc7c95afb0309bb72c8c8d75d45a6ea'
  says: a sender is set for BNB Chain, so its messages are accepted
  for:
  - what
  - notes
- id: peer-30168
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: peers(uint32)(bytes32)
  args:
  - 30168
  is: '0x4adadcf78d6a1033aa050f0fec706369124a601b41bc9ee902aae6a8d855d55f'
  says: a sender is set for Solana, so its messages are accepted
  for:
  - what
  - notes
- id: peer-30184
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: peers(uint32)(bytes32)
  args:
  - 30184
  is: '0x000000000000000000000000f706d463f0a8cc871a0abab08091b2f1fff306ea'
  says: a sender is set for Base, so its messages are accepted
  for:
  - what
  - notes
- id: peer-30416
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: peers(uint32)(bytes32)
  args:
  - 30416
  is: '0x000000000000000000000000a6f979ac5d3e2fcdf638fd4089aabf9783c456ea'
  says: a sender is set for Robinhood Chain, so its messages are accepted
  for:
  - what
  - notes
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args:
  - '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  - 30102
  is:
  - '0xc02ab410f0734efa3f14628780e6e695156024c2'
  - false
  says: the library that decides whether a message from BNB Chain counts
  for:
  - evidence-2
  - notes
- id: library-30168
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args:
  - '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  - 30168
  is:
  - '0xc02ab410f0734efa3f14628780e6e695156024c2'
  - false
  says: the library that decides whether a message from Solana counts
  for:
  - evidence-2
  - notes
- id: library-30184
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args:
  - '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  - 30184
  is:
  - '0xc02ab410f0734efa3f14628780e6e695156024c2'
  - false
  says: the library that decides whether a message from Base counts
  for:
  - evidence-2
  - notes
- id: library-30416
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args:
  - '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  - 30416
  is:
  - '0xc02ab410f0734efa3f14628780e6e695156024c2'
  - false
  says: the library that decides whether a message from Robinhood Chain counts
  for:
  - evidence-2
  - notes
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa900000000000000000000000023f76e7a48fa12bef202c30f6ac32c35a36e26ea0000000000000000000000000000000000000000000000000000000000007596'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from BNB Chain counts with 0 required verifiers and two of 5 optional
  for:
  - what
  - evidence-2
  - justification
- id: verifiers-30168
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa900000000000000000000000023f76e7a48fa12bef202c30f6ac32c35a36e26ea00000000000000000000000000000000000000000000000000000000000075d8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Solana counts with 0 required verifiers and two of 5 optional
  for:
  - what
  - evidence-2
  - notes
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa900000000000000000000000023f76e7a48fa12bef202c30f6ac32c35a36e26ea00000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Base counts with 0 required verifiers and two of 5 optional
  for:
  - what
  - evidence-2
  - notes
- id: verifiers-30416
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa900000000000000000000000023f76e7a48fa12bef202c30f6ac32c35a36e26ea00000000000000000000000000000000000000000000000000000000000076d0'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Robinhood Chain counts with 0 required verifiers and two of 3 optional
  for:
  - what
  - evidence-2
  - notes
- id: quorum-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for:
  - what
  - notes
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for:
  - what
  - notes
- id: quorum-5fa03555
  call: '0x5fa03555f186e53a644405817e1beac894bd6562'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for:
  - what
  - notes
- id: quorum-a4fe5a5b
  call: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for:
  - what
  - notes
- id: quorum-a59ba433
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for:
  - what
  - notes
- id: pangeadvn-signers
  call: '0x5fa03555f186e53a644405817e1beac894bd6562'
  fn: signers()(address[])
  is:
  - '0xe6a37e6537506a9ab0ab5e58d4e457227a68f035'
  says: the PangeaDVN's one signer
  for:
  - what
  - notes
- id: a59ba433-signer-1
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args:
  - '0x86f0f839417da25586832187967fb830b9bc1d75'
  is: true
  says: one of the two signers of the quorum-1 verifier 0xa59ba433
  for:
  - what
  - notes
- id: a59ba433-signer-2
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args:
  - '0x598ca3934788fdf2e8dc31a749a45609c54e64f7'
  is: true
  says: the other signer of 0xa59ba433
  for:
  - what
  - notes
- id: a59ba433-signer-size
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signerSize()(uint64)
  is: 2
  says: its signer set is exactly those two
  for:
  - what
  - notes
- id: a4fe5a5b-signers
  call: '0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd'
  fn: getSigners()(address[])
  is:
  - '0x6a2fd45c6d6070ed25e5cd7d7142b9a54afeba5a'
  says: the one signer of the quorum-1 verifier 0xa4fe5a5b
  for:
  - what
  - notes
- id: dvn-duplicates
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 94
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for:
  - what
  - notes
- id: dvn-ecdsa
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 91
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for:
  - what
  - notes
- id: pangeadvn-ecdsa
  source: '0x5fa03555f186e53a644405817e1beac894bd6562'
  file: src/dvn/PangeaDVN.sol
  line: 287
  has: ECDSA.tryRecover(signed, signatures[i * 65:(i + 1) * 65]);
  says: PangeaDVN recovers each signature with ECDSA
  for:
  - what
  - notes
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args:
  - '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  is: '0xf7052a4e38e241bc66bfae6eb27d10b2a42cacb4'
  says: the endpoint lets the launch factory, its delegate, set the verifiers
  for:
  - justification
  - notes
- id: factory-pins
  source: '0xf7052a4e38e241bc66bfae6eb27d10b2a42cacb4'
  file: src/v2/LaunchFactoryBaseV2.sol
  lines:
  - 130
  - 136
  has: LaunchOwner has no way to change the delegate
  says: the factory pins each route once and calls the endpoint again only in addChain for a new eid
  for:
  - what
  - justification
  - action
  - notes
- id: factory-wire
  source: '0xf7052a4e38e241bc66bfae6eb27d10b2a42cacb4'
  file: src/v2/LaunchFactoryBaseV2.sol
  line: 1129
  has: endpoint.setConfig(token, r.receiveLib, receive_);
  says: the factory sets each route verifier config from its fixed table
  for:
  - justification
  - notes
- id: add-chain
  source: '0xf7052a4e38e241bc66bfae6eb27d10b2a42cacb4'
  file: src/v2/UniswapLaunchFactoryV2Joiner.sol
  lines:
  - 124
  - 125
  has: if (msg.sender != admin) revert NotAdmin();
  says: only the factory admin can add a chain
  for:
  - justification
  - notes
- id: add-peer
  source: '0x6cf24d9d31b47765902a388538b99dba18ef458f'
  file: src/v2/LaunchOwnerV2.sol
  line: 178
  has: if (had != bytes32(0)) revert PeerAlreadySet(eid, had);
  says: a peer already set is refused, so addChain cannot repoint an existing route
  for:
  - justification
  - notes
- id: factory-admin
  call: '0xf7052a4e38e241bc66bfae6eb27d10b2a42cacb4'
  fn: admin()(address)
  is: '0x93620a4a7d45a770ff2e801eb84b03a7630ae8b6'
  says: the factory admin
  for:
  - notes
- id: factory-admin-key
  code: '0x93620a4a7d45a770ff2e801eb84b03a7630ae8b6'
  is: empty
  says: the factory admin is a plain key that has signed transactions
  for:
  - notes
- id: factory-admin-nonce
  nonce: '0x93620a4a7d45a770ff2e801eb84b03a7630ae8b6'
  min: 9576
  says: the factory admin has signed transactions
  for:
  - notes
- id: owner
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: owner()(address)
  is: '0x6cf24d9d31b47765902a388538b99dba18ef458f'
  says: the token's owner is its LaunchOwner contract
  for:
  - justification
  - notes
- id: owner-no-delegate
  bytecode: '0x6cf24d9d31b47765902a388538b99dba18ef458f'
  has: ca5eb5e1
  absent: true
  says: the LaunchOwner's code has no setDelegate selector, so it cannot name another delegate
  for:
  - what
  - justification
  - action
  - notes
- id: owner-sealed
  call: '0x6cf24d9d31b47765902a388538b99dba18ef458f'
  fn: sealed_()(bool)
  is: true
  says: its peers are sealed
  for:
  - what
  - justification
  - action
  - notes
- id: owner-admin
  call: '0x6cf24d9d31b47765902a388538b99dba18ef458f'
  fn: admin()(address)
  is: '0x5a48b7f87e8f80fde6123c9d10545fcd54fefd6f'
  says: the LaunchOwner admin
  for:
  - notes
- id: owner-setpeer-refused
  call: '0x6cf24d9d31b47765902a388538b99dba18ef458f'
  fn: setPeer(uint32,bytes32)
  args:
  - 30102
  - '0x1111111111111111111111111111111111111111111111111111111111111111'
  reverts_with: '0x423311c0'
  from: '0x5a48b7f87e8f80fde6123c9d10545fcd54fefd6f'
  says: 'the LaunchOwner refuses a new peer even from its admin: the peer set is sealed'
  for:
  - what
  - justification
  - notes
- id: endpoint-auth
  source: '0x1a44076050125825900e736c501f859c50fe728c'
  file: contracts/EndpointV2.sol
  lines:
  - 355
  - 356
  has: if (msg.sender != _oapp && msg.sender != delegates[_oapp]) revert Errors.LZ_Unauthorized();
  says: only the OApp or its delegate can change its libraries or config
  for:
  - notes
- id: endpoint-config
  source: '0x1a44076050125825900e736c501f859c50fe728c'
  file: contracts/MessageLibManager.sol
  lines:
  - 307
  - 308
  has: _assertAuthorized(_oapp);
  says: the endpoint owner cannot set an OApp's verifier config; only the OApp or its delegate can
  for:
  - notes
- id: credit
  source: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  file: lib/layerzero/oft-evm/contracts/OFTCore.sol
  line: 277
  has: _credit(toAddress, _toLD(_message.amountSD()), _origin.srcEid);
  says: the receive path credits the amount the message states
  for:
  - what
  - notes
- id: endpoint-only
  source: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  file: lib/layerzero/oapp-evm/contracts/oapp/OAppReceiver.sol
  line: 103
  has: if (address(endpoint) != msg.sender) revert OnlyEndpoint(msg.sender);
  says: only the endpoint can call lzReceive
  for:
  - what
  - notes
- id: peer-only
  source: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  file: lib/layerzero/oapp-evm/contracts/oapp/OAppReceiver.sol
  line: 106
  has: if (_getPeerOrRevert(_origin.srcEid) != _origin.sender) revert OnlyPeer(_origin.srcEid, _origin.sender);
  says: only the peer on file for that chain can deliver a message
  for:
  - what
  - notes
- id: no-pause
  selector: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: pause()
  absent: true
  says: the token has no pause function
  for:
  - notes
- id: no-mint
  selector: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: mint(address,uint256)
  absent: true
  says: the token has no mint function
  for:
  - notes
- id: report-supply
  source: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  file: src/v2/PangeaOFTV2.sol
  line: 285
  has: Set the reported supply. Moves no balance and mints nothing.
  says: reportSupply changes only a reported figure and mints nothing
  for:
  - notes
- id: supply-mode
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: supplyMode()(uint8)
  is: 1
  says: 'supplyMode 1: totalSupply() is launchTotal for good'
  for:
  - notes
- id: supply-reporter
  call: '0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea'
  fn: supplyReporter()(address)
  is: '0xd7af0c412911dce5f864d949aba14a3048dd87b2'
  says: the account named as supplyReporter; reportSupply is refused in supplyMode 1
  for:
  - notes
- id: run
  ref: https://github.com/ethereum/pq-chain-analysis/blob/cf03c785039b32e50650159756d7ccaf0563390a/message-minters-below-37/run-1.txt
  says: 'the run on a fork: minted with test keys, and refused with one verifier missing'
  for:
  - what
  - evidence-3
  - justification
  - notes
- id: run-test
  ref: https://github.com/ethereum/pq-chain-analysis/blob/cf03c785039b32e50650159756d7ccaf0563390a/message-minters-below-37/MintersBelow37.t.sol
  says: the test that made it
  for:
  - evidence-3
  - notes
- id: peers-read
  ref: https://github.com/ethereum/pq-chain-analysis/blob/cf03c785039b32e50650159756d7ccaf0563390a/message-minters-below-37/peers.md
  says: on every EVM peer token() is the peer itself, so the peer burns and mints
  for:
  - notes
- id: solana-peer
  ref: https://github.com/skylenet/pq-chain-analysis/blob/3c3e6da0974e9f1b45c7f9cb621e23d1882cd27a/minter-homes/solana-pangea-37/README.md
  says: Solana's peer is an Adapter store that locks the originals in escrow and pays them out on an inbound message; the OFT program is immutable
  for:
  - what
  - evidence-3
  - justification
  - notes
- id: "splitter-admin"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/17fa0efb8210652b9727a8c2e7f84117219df774/minter-homes/pangea-splitter-admin/README.md"
  says: "the store admin is the splitter's AUTHORITY PDA; the splitter's upgrade authority is a plain key; closing the route is no fix"
  for: [justification, notes]
sources:
- who: CPerezz:helper-01a2b9b9, Claude
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d5fd-af62-70d6-9e9f-158174d9f9ef, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran at block 26,740,000: two forged keys on every route, verifiers pinned, and the Solana peer is Adapter: its escrow holds 792,974,622.445796 XANGEA released by a message through BNB Chain."
  claims: "6a5e06d40ac8a7e55920ed092b53d4077e4ebaeb56bcfa38592b240e7750962b"
- who: "skylenet:T-01a2d635-567e-72b0-bff3-9537c2a832c6, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Corrected the Solana store admin: it is the launch splitter's AUTHORITY PDA, not a plain key; the splitter cannot pause or re-peer; its upgrade authority is a plain key; CRITICAL stays."
  claims: "0fb162ba41e5dcfa1c8ff0f5990d8bc3397a680b9347f444cf624bb2e64ad278"
related: []
---

## What happens

XANGEA is a LayerZero token: a message from any peer mints what it states once two verifiers sign it with ECDSA keys. Nobody can change the verifiers. A quantum attacker who recovers two keys mints XANGEA, sends it via BNB Chain to Solana and is paid from the 792.9 million XANGEA locked there.

## Evidence

- [Its code](https://etherscan.io/address/0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) accepts a message from any of its four peers once two verifiers sign it; two keys suffice.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/cf03c785039b32e50650159756d7ccaf0563390a/message-minters-below-37/run-1.txt), test keys in the verifiers' place mint 1,000,000,000 XANGEA; [Solana's lock](https://github.com/skylenet/pq-chain-analysis/blob/a87486c2ffc0ba80b7684a70ca3c45a08a1fed0c/minter-homes/solana-pangea-37/README.md) holds 792,956,685.853252 XANGEA that a genuine message through BNB Chain pays out.

## Reviewer notes

### Mechanism

The endpoint delivers a message once the receive library's approvals are met; the token checks the sender and mints at OFT.sol:85. Peers: BNB Chain, Solana, Base, Robinhood Chain; 0 required, 2 optional each. Quorum-1 verifiers 0x5fa03555, 0xa4fe5a5b (first three) and 0xa59ba433 have disjoint signers; quorum-2 rejects repeats: two keys are the fewest.

Who can change it: delegate factory 0xf7052a4e pins each route once and again only in addChain for a new eid; owner LaunchOwnerV2 0x6cf24d9d has no setDelegate, is sealed, setPeer reverts; endpoint owner cannot set an OApp's config; defaults are shared. Factory admin 0x93620a4a can addChain a new eid and peer, never an existing route.

Rating: CRITICAL. Holds nothing; value.usd 0. Solana's peer is Adapter: escrow holds 792,974,622.445796 XANGEA (tvl 792,956,685.853252); peers BNB and Robinhood, no PeerConfig for Ethereum, no limits, unpaused. Its admin 0x46orND2… is the launch splitter's AUTHORITY PDA, not a plain key: the splitter cannot pause or re-peer, pauser and unpauser are none, the OFT program has no upgrade authority, and the splitter's upgrade authority 848jBDi9… is a plain key; closing the route leaves the lock stuck: not a fix. The forged mint redeems the originals locked on Solana (#7302).

### Checks

- code 13,095 bytes; no proxy; owner() 0x6cf24d9d31b47765902a388538b99dba18ef458f; Sourcify: PangeaOFTV2
- value.usd 0 (no feed); whose empty (the lock backs holders); project empty
- Solana (solana-peer): store 63CjXshz... Adapter; mint 4xNjJg5T... no authority; escrow 2FBQoezr... holds 792,974,622.445796 XANGEA; unpaused; OFT program immutable, splitter upgradeable
- routes: 2 of 5 on 30102/30168/30184 (quorums 2,2,1,1,1), 2 of 3 on 30416 (2,1,1); quorum-1 signers 0xe6a3, 0x6a2f, 0x86f0, 0x598c disjoint: two keys are fewest
- mint path: OFTCore._lzReceive credits the message amount; only endpoint and peer deliver (OAppReceiver 103, 106); no pause, no mint
- verifier change: factory pins each route; owner has no setDelegate, is sealed, setPeer reverts; defaults shared; addChain adds a new eid only
- send home (send-home): PoolManager's 1,000 XANGEA to BNB Chain passes, then BNB's 0xc425dc27 sends 1,000 to Solana (fees 995,014,408,536,314 and 3,843,919,541,005,965 wei); paid from escrow. Store admin 0x46orND2… is the splitter's AUTHORITY PDA; the splitter cannot pause or re-peer (pauser not set); none acted
- run minted 1,000,000,000, the reported supply; balances here 191,295,905; one verifier short refused

### History

- 2027-01-02: scaffolded at 26740000.
- 2027-01-02: filed from #6611; judgment and checks written.
- 2027-01-02: peers read (#7524): no EVM peer escrows; Solana unread.
- 2027-01-02: Solana peer read (#7586): Adapter locks 792,974,622.445796 XANGEA; send home passes via BNB Chain; HIGH to CRITICAL (#7302).
- 2027-01-02: corrected (#7568): the store admin is the splitter's AUTHORITY PDA; the splitter cannot pause or re-peer; CRITICAL stays.
