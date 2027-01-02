---
id: pangeaoftv3-b8d037e4-dvn-mint
format: 2
title: Forged bridge messages mint JOSÉ without backing
status: confirmed
severity: HIGH
justification: Forged verifier keys mint at will and dilute holders; the launch factory pinned the verifiers for good.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  name: PangeaOFTV3
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x5f737e1da277a6c5e2387c3a83997bdaad62748e'
value:
  usd: 0
  whose: null
  basis: held
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Move holders to a token whose verifiers can switch to post-quantum ones; this token's routes are pinned for good.
evidence_level: executed
checks:
- id: mint
  source: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  file: lib/layerzero/oft-evm/contracts/OFT.sol
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for:
  - what
  - evidence-1
- id: symbol
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: symbol()(string)
  is: JOSÉ
  says: the token's symbol
  for:
  - what
- id: supply
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: totalSupply()(uint256)
  is: 913896659313963000
  says: the supply here is 913,896,659 JOSÉ
  for:
  - evidence-3
  - notes
- id: self-token
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: token()(address)
  is: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for:
  - what
  - notes
- id: local-supply
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: localSupply()(uint256)
  is: 1118204898164322000
  says: the balances on Ethereum add up to this; totalSupply() is the figure the platform reports
  for:
  - evidence-3
  - notes
- id: peer
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: peers(uint32)(bytes32)
  args:
  - 30102
  is: '0x000000000000000000000000fc047296a7de069bea20b0239eee83dadc7a56ea'
  says: a sender is set for BNB Chain, so its messages are accepted
  for:
  - what
  - notes
- id: peer-30168
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: peers(uint32)(bytes32)
  args:
  - 30168
  is: '0x27506a84d7dec4852bb91f6d78bc3ffe0dc1e20a7947f1a11e8f213126290891'
  says: a sender is set for Solana, so its messages are accepted
  for:
  - what
  - notes
- id: peer-30184
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: peers(uint32)(bytes32)
  args:
  - 30184
  is: '0x000000000000000000000000d330088062b26cc5b211a744619b2673ecf1e6ea'
  says: a sender is set for Base, so its messages are accepted
  for:
  - what
  - notes
- id: peer-30416
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: peers(uint32)(bytes32)
  args:
  - 30416
  is: '0x000000000000000000000000c9739e591e88019363c897079b0065f2b4c9d6ea'
  says: a sender is set for Robinhood Chain, so its messages are accepted
  for:
  - what
  - notes
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args:
  - '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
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
  - '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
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
  - '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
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
  - '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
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
  data: '0x43ea4fa9000000000000000000000000b8d037e45f7bc3ac9e417d7cc8db4c2009c756ea0000000000000000000000000000000000000000000000000000000000007596'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000006a9f3126c0ea3eeb9cbe53205175c9673da6565f000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from BNB Chain counts with 0 required verifiers and two of 5 optional
  for:
  - what
  - evidence-2
  - justification
- id: verifiers-30168
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000b8d037e45f7bc3ac9e417d7cc8db4c2009c756ea00000000000000000000000000000000000000000000000000000000000075d8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000006a9f3126c0ea3eeb9cbe53205175c9673da6565f000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Solana counts with 0 required verifiers and two of 5 optional
  for:
  - what
  - evidence-2
  - notes
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000b8d037e45f7bc3ac9e417d7cc8db4c2009c756ea00000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000006a9f3126c0ea3eeb9cbe53205175c9673da6565f000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Base counts with 0 required verifiers and two of 5 optional
  for:
  - what
  - evidence-2
  - notes
- id: verifiers-30416
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000b8d037e45f7bc3ac9e417d7cc8db4c2009c756ea00000000000000000000000000000000000000000000000000000000000076d0'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000006a9f3126c0ea3eeb9cbe53205175c9673da6565f000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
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
- id: quorum-6a9f3126
  call: '0x6a9f3126c0ea3eeb9cbe53205175c9673da6565f'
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
  call: '0x6a9f3126c0ea3eeb9cbe53205175c9673da6565f'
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
  source: '0x6a9f3126c0ea3eeb9cbe53205175c9673da6565f'
  file: src/dvn/PangeaDVNV3.sol
  line: 308
  has: ECDSA.tryRecover(signed, signatures[i * 65:(i + 1) * 65]);
  says: PangeaDVN recovers each signature with ECDSA
  for:
  - what
  - notes
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args:
  - '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  is: '0x228cf77d91f7edd0c69538336196ca0acacca30e'
  says: the endpoint lets the launch factory, its delegate, set the verifiers
  for:
  - justification
  - notes
- id: factory-pins
  source: '0x228cf77d91f7edd0c69538336196ca0acacca30e'
  file: src/v3/LaunchFactoryBaseV3.sol
  lines:
  - 145
  - 151
  has: LaunchOwner has no way to change the delegate
  says: the factory pins each route once and calls the endpoint again only in addChain for a new eid
  for:
  - what
  - justification
  - action
  - notes
- id: factory-wire
  source: '0x228cf77d91f7edd0c69538336196ca0acacca30e'
  file: src/v3/LaunchFactoryBaseV3.sol
  line: 1218
  has: endpoint.setConfig(token, r.receiveLib, receive_);
  says: the factory sets each route verifier config from its fixed table
  for:
  - justification
  - notes
- id: add-chain
  source: '0x228cf77d91f7edd0c69538336196ca0acacca30e'
  file: src/v3/UniswapLaunchFactoryV3Joiner.sol
  lines:
  - 275
  - 275
  has: function addChain(bytes32 launchId, uint32 eid, bytes32 peer) external onlyAdmin {
  says: only the factory admin can add a chain
  for:
  - justification
  - notes
- id: add-peer
  source: '0x5f737e1da277a6c5e2387c3a83997bdaad62748e'
  file: src/v3/LaunchOwnerV3.sol
  line: 39
  has: if (had != bytes32(0)) revert PeerAlreadySet(eid, had);
  says: a peer already set is refused, so addChain cannot repoint an existing route
  for:
  - justification
  - notes
- id: add-chain-peer
  source: '0x228cf77d91f7edd0c69538336196ca0acacca30e'
  file: src/v3/UniswapLaunchFactoryV3Joiner.sol
  line: 280
  has: if (_isSolana(eid) || peer != bytes32(uint256(uint160(r.token)))) revert PeerNotTheLaunchs(eid, peer);
  says: a new chain must be the token itself and cannot be Solana
  for:
  - justification
  - notes
- id: factory-admin
  call: '0x228cf77d91f7edd0c69538336196ca0acacca30e'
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
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: owner()(address)
  is: '0x5f737e1da277a6c5e2387c3a83997bdaad62748e'
  says: the token's owner is its LaunchOwner contract
  for:
  - justification
  - notes
- id: owner-no-delegate
  bytecode: '0x5f737e1da277a6c5e2387c3a83997bdaad62748e'
  has: ca5eb5e1
  absent: true
  says: the LaunchOwner's code has no setDelegate selector, so it cannot name another delegate
  for:
  - what
  - justification
  - action
  - notes
- id: owner-sealed
  call: '0x5f737e1da277a6c5e2387c3a83997bdaad62748e'
  fn: sealed_()(bool)
  is: true
  says: its peers are sealed
  for:
  - what
  - justification
  - action
  - notes
- id: owner-admin
  call: '0x5f737e1da277a6c5e2387c3a83997bdaad62748e'
  fn: admin()(address)
  is: '0x5a48b7f87e8f80fde6123c9d10545fcd54fefd6f'
  says: the LaunchOwner admin
  for:
  - notes
- id: owner-setpeer-refused
  call: '0x5f737e1da277a6c5e2387c3a83997bdaad62748e'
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
  source: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  file: lib/layerzero/oft-evm/contracts/OFTCore.sol
  line: 277
  has: _credit(toAddress, _toLD(_message.amountSD()), _origin.srcEid);
  says: the receive path credits the amount the message states
  for:
  - what
  - notes
- id: endpoint-only
  source: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  file: lib/layerzero/oapp-evm/contracts/oapp/OAppReceiver.sol
  line: 103
  has: if (address(endpoint) != msg.sender) revert OnlyEndpoint(msg.sender);
  says: only the endpoint can call lzReceive
  for:
  - what
  - notes
- id: peer-only
  source: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  file: lib/layerzero/oapp-evm/contracts/oapp/OAppReceiver.sol
  line: 106
  has: if (_getPeerOrRevert(_origin.srcEid) != _origin.sender) revert OnlyPeer(_origin.srcEid, _origin.sender);
  says: only the peer on file for that chain can deliver a message
  for:
  - what
  - notes
- id: no-pause
  selector: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: pause()
  absent: true
  says: the token has no pause function
  for:
  - notes
- id: no-mint
  selector: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: mint(address,uint256)
  absent: true
  says: the token has no mint function
  for:
  - notes
- id: report-supply
  source: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  file: src/v3/PangeaOFTV3.sol
  line: 220
  has: if (supplyReporter == address(0) || msg.sender != supplyReporter) revert NotSupplyReporter();
  says: reportSupply changes only a reported figure and mints nothing
  for:
  - notes
- id: supply-mode
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: supplyMode()(uint8)
  is: 0
  says: 'supplyMode 0: totalSupply() is a reported figure'
  for:
  - notes
- id: supply-reporter
  call: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: supplyReporter()(address)
  is: '0xd7af0c412911dce5f864d949aba14a3048dd87b2'
  says: only this account can change the reported supply, which mints nothing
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
- id: gap-module
  source: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  file: src/v3/PangeaOFTV3.sol
  line: 145
  has: address public immutable gapModule;
  says: the token's DELEGATECALL goes only to the immutable gap module fixed at launch, not an upgrade path
  for:
  - upgradeable
  - notes
- id: no-upgrade
  selector: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: upgradeTo(address)
  absent: true
  says: the token has no upgradeTo function
  for:
  - upgradeable
  - notes
- id: no-upgrade-call
  selector: '0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea'
  fn: upgradeToAndCall(address,bytes)
  absent: true
  says: the token has no upgradeToAndCall function
  for:
  - upgradeable
  - notes
- id: solana-peer
  ref: https://github.com/skylenet/pq-chain-analysis/blob/a87486c2ffc0ba80b7684a70ca3c45a08a1fed0c/minter-homes/solana-pangea-37/README.md
  says: Solana's peer is a Native OFT store that mints and burns, with only fees in escrow; program immutable
  for:
  - notes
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran at block 26,740,000: every route needs two forged keys (quorum-1 verifiers disjoint), nobody can change the verifiers, and the Solana peer is Native (mints and burns, no lock)."
  claims: "a9f782c25e93bfac1cd19cad2be53a458b431a6e53eb8e0cda00ddef5ed13d5a"
related: []
---

## What happens

JOSÉ is a LayerZero token: a message from any of its four peers mints the amount it states once two verifiers sign it with ECDSA keys. Two keys are enough on every route, and nobody can change the verifiers. A quantum attacker who recovers two keys mints JOSÉ at will.

## Evidence

- [Its code](https://etherscan.io/address/0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) accepts a message from any of its four peers once two verifiers sign it; two keys suffice.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/cf03c785039b32e50650159756d7ccaf0563390a/message-minters-below-37/run-1.txt), test keys in the verifiers' place mint 913,896,659 JOSÉ; the balances on Ethereum add up to 1,118,204,898.

## Reviewer notes

### Mechanism

The endpoint delivers a message once the receive library's approvals are met; the token checks the sender and mints at OFT.sol:85. Peers: BNB Chain, Solana, Base, Robinhood Chain; 0 required, 2 optional each. Quorum-1 verifiers 0x6a9f3126, 0xa4fe5a5b (first three) and 0xa59ba433 have disjoint signers; quorum-2 rejects repeats: two keys are the fewest.

Who can change it: delegate factory 0x228cf77d pins each route once, and calls it again only in addChain for a new eid; owner LaunchOwnerV3 0x5f737e1d has no setDelegate, is sealed, setPeer reverts; the endpoint owner cannot set an OApp's config; defaults are shared infrastructure. Factory admin 0x93620a4a can addChain a new eid and peer (a new minter, the token itself and never Solana), never an existing route.

Rating: HIGH. Holds nothing; value.usd 0; totalSupply() is a reported figure reportSupply can set. EVM peers burn and mint; the Solana peer is Native (mints and burns, fees only): no peer locks originals.

### Checks

- code 14,448 bytes; not a proxy (DELEGATECALL only to the immutable gap module, no upgrade selector); upgradeable no; owner() 0x5f737e1da277a6c5e2387c3a83997bdaad62748e; Sourcify: PangeaOFTV3
- value.usd 0 (no feed); whose empty (holds nothing); source names no team, project empty
- Solana (solana-peer, slot 489,008,805): store 3eU2CLF9... Native; tvl 0; escrow 37,370.366805296 JOSÉ (fees); no PeerConfig for Ethereum; unpaused; program immutable
- routes: 2 of 5 on 30102/30168/30184 (quorums 2,2,1,1,1), 2 of 3 on 30416 (2,1,1); quorum-1 signers 0xe6a3, 0x6a2f, 0x86f0, 0x598c disjoint: two keys are fewest
- mint path: OFTCore._lzReceive credits the message amount; only endpoint and peer deliver (OAppReceiver 103, 106); no pause, no mint; reportSupply changes only a reported figure
- verifier change: factory pins each route; owner has no setDelegate, is sealed, setPeer reverts; endpoint owner cannot set an OApp's config; defaults are shared; addChain only adds a new eid
- run minted 913,896,659, the reported supply; balances here 1,118,204,898; one verifier short refused; other routes not run
- rated HIGH: the forged mint creates new units and redeems no pooled value

### History

- 2027-01-02: scaffolded by tools/new_finding.py at 26740000.
- 2027-01-02: filed from #6611; judgment, checks and run written.
- 2027-01-02: peers read (#7524): no EVM peer escrows; Solana unread.
- 2027-01-02: Solana peer read (#7586): Native, mints and burns, no lock; no PeerConfig for Ethereum; two keys on every route; confirmed HIGH.
