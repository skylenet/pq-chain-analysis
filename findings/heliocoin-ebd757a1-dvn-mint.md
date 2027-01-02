---
id: heliocoin-ebd757a1-dvn-mint
format: 2
title: Forged bridge messages mint HELIO without backing
status: confirmed
severity: HIGH
justification: Forged verifier keys mint at will and dilute holders; with no owner or delegate, nobody can switch its verifiers.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  name: HelioCoin
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xebd757a1217c2ef2ce772068f82e1e3ff34ab496#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: null
  admin: null
value:
  usd: 0
  whose: null
  basis: held
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Move holders to a token whose verifiers can switch to post-quantum ones; nobody can change this token's verifiers.
evidence_level: executed
checks:
- id: mint
  source: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  file: node_modules/@layerzerolabs/oft-evm/contracts/OFT.sol
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  fn: symbol()(string)
  is: HELIO
  says: the token's symbol
  for: [what]
- id: supply
  call: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  fn: totalSupply()(uint256)
  is: 247213506949586000000000000
  says: the supply the token reports is 247,213,506.949586 HELIO
  for: [evidence-3, notes]
- id: self-token
  call: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  fn: token()(address)
  is: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  fn: peers(uint32)(bytes32)
  args: [30102]
  is: '0x000000000000000000000000ebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  says: a sender is set for BNB Chain, so its messages are accepted
  for: [what, notes]
- id: peer-30184
  call: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x000000000000000000000000ebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: peer-30416
  call: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  fn: peers(uint32)(bytes32)
  args: [30416]
  is: '0x000000000000000000000000ebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  says: a sender is set for Robinhood Chain, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xebd757a1217c2ef2ce772068f82e1e3ff34ab496', 30102]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from BNB Chain counts
  for: [evidence-2, notes]
- id: library-30184
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xebd757a1217c2ef2ce772068f82e1e3ff34ab496', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: library-30416
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xebd757a1217c2ef2ce772068f82e1e3ff34ab496', 30416]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Robinhood Chain counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000ebd757a1217c2ef2ce772068f82e1e3ff34ab4960000000000000000000000000000000000000000000000000000000000007596'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000000000000000000000000000000000000000000400000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from BNB Chain counts with 1 required verifier and 2 of 4 optional
  for: [what, evidence-2, justification]
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000ebd757a1217c2ef2ce772068f82e1e3ff34ab49600000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000000000000000000000000000000000000000000400000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Base counts with 1 required verifier and 2 of 4 optional
  for: [what, evidence-2, notes]
- id: verifiers-30416
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000ebd757a1217c2ef2ce772068f82e1e3ff34ab49600000000000000000000000000000000000000000000000000000000000076d0'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000000000000000000000000000000000000000000400000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Robinhood Chain counts with 1 required verifier and 2 of 4 optional
  for: [what, evidence-2, notes]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-06559ee3
  call: '0x06559ee34d85a88317bf0bfe307444116c631b67'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-373a6e5c
  call: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: quorum()(uint64)
  is: 2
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
- id: signer-06559ee3
  call: '0x06559ee34d85a88317bf0bfe307444116c631b67'
  fn: signers(address)(bool)
  args: ['0xe437caabe4da93f93a278aa47bc83495aacdf2d2']
  is: true
  says: the one signer of the quorum-1 verifier 0x06559ee3
  for: [what, notes]
- id: size-06559ee3
  call: '0x06559ee34d85a88317bf0bfe307444116c631b67'
  fn: signerSize()(uint64)
  is: 1
  says: its signer set is exactly 1
  for: [what, notes]
- id: signer-373a6e5c
  call: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  fn: signers(address)(bool)
  args: ['0xd031f474f7e6e28845e1d4856b9b1aef28970397']
  is: true
  says: the one signer of the quorum-1 verifier 0x373a6e5c
  for: [what, notes]
- id: size-373a6e5c
  call: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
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
- id: not-e437-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0xe437caabe4da93f93a278aa47bc83495aacdf2d2']
  is: false
  says: a signer of 0x06559ee3 is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-d031-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0xd031f474f7e6e28845e1d4856b9b1aef28970397']
  is: false
  says: a signer of 0x373a6e5c is not a signer of 0x589dedbd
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
- id: dvn-ecdsa-373a6e5c
  source: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  file: contracts/uln/dvn/MultiSig.sol
  line: 104
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: dvn-duplicates-373a6e5c
  source: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  file: contracts/uln/dvn/MultiSig.sol
  line: 107
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0xebd757a1217c2ef2ce772068f82e1e3ff34ab496']
  is: '0x000000000000000000000000000000000000dead'
  says: the delegate is the dead address, so nobody may change the library or the verifiers
  for: [justification, action, notes]
- id: owner
  call: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  fn: owner()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: the owner is 0x0, so nobody can name a delegate
  for: [justification, action, notes]
- id: app-config
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x39e3f938000000000000000000000000ebd757a1217c2ef2ce772068f82e1e3ff34ab4960000000000000000000000000000000000000000000000000000000000007596'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000000000000000000000000000000000000000000400000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: these verifiers are the app's own setting, not LayerZero's default, so a change of the default does not reach it
  for: [justification, action, notes]
- id: owner-zero
  call: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  fn: owner()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: the owner is 0x0, so no account can call setDelegate, setPeer or setConfig on the token
  for: [justification, action, notes]
- id: delegate-dead
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0xebd757a1217c2ef2ce772068f82e1e3ff34ab496']
  is: '0x000000000000000000000000000000000000dead'
  says: the endpoint delegate is the dead address, so nobody can call setConfig as delegate
  for: [justification, action, notes]
- id: oapp-delegate-owner
  source: '0xebd757a1217c2ef2ce772068f82e1e3ff34ab496'
  file: node_modules/@layerzerolabs/oapp-evm/contracts/oapp/OAppCore.sol
  line: 80
  has: function setDelegate(address _delegate) public onlyOwner {
  says: the token sets its endpoint delegate only through an owner-only function
  for: [justification, action, notes]
- id: endpoint-auth
  source: '0x1a44076050125825900e736c501f859c50fe728c'
  file: contracts/EndpointV2.sol
  line: 356
  has: if (msg.sender != _oapp && msg.sender != delegates[_oapp]) revert Errors.LZ_Unauthorized();
  says: only the OApp or its delegate can change its libraries or config
  for: [justification, notes]
- id: endpoint-config
  source: '0x1a44076050125825900e736c501f859c50fe728c'
  file: contracts/MessageLibManager.sol
  line: 308
  has: _assertAuthorized(_oapp);
  says: the endpoint owner cannot set an OApp's verifier config; only the OApp or its delegate can
  for: [justification, notes]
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
  says: 'every peer set on Ethereum at the block, read on its own chain: all three burn and mint and hold none'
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
  note: "tools/verify_card.py, another model, from --prepare: All three routes read (four keys each), nobody can switch the verifiers, and every check re-ran ok at block 26,740,000."
  claims: "c32c026c7057fe50ad02fd3a7841b7c23317bba3665cd9d5b58f1833e364342a"
related: []
---

## What happens

This LayerZero bridge mints HELIO when a message from BNB Chain, Base or Robinhood Chain says so. Four forged verifier keys are enough on any route, and nobody can change the verifiers.

## Evidence

- [Its code](https://etherscan.io/address/0xebd757a1217c2ef2ce772068f82e1e3ff34ab496#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message through once three verifiers sign it: 0x589dedbd with two of its three keys and two of the three quorum-1 optional verifiers, four keys.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 247,213,506 HELIO, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 3 chains: BNB Chain, Base and Robinhood Chain. Every route asks for one required verifier (0x589dedbd, quorum 2 of its 3 signers) and two of four optional verifiers (0x06559ee3, 0x373a6e5c and 0xa59ba433, each quorum 1, and 0x38027580, quorum 2). The cheapest pair is two of the three quorum-1 verifiers: 2 + 1 + 1 = four keys, and the required verifier shares no signer with the quorum-1 verifiers. The run uses BNB Chain. Who can change it: nobody. Its owner is 0x0 and its endpoint delegate is the dead address, so nobody can call setDelegate, setConfig or setReceiveLibrary; the verifiers are the app's own setting, so a change of LayerZero's default does not reach it.

Rating: a forged mint creates new units, so the loss falls on holders by dilution and on whoever buys the minted tokens. Nothing in the token's administration can change the verifiers, and the only fix is a new token holders move to: HIGH. The verifiers' own admins are outside the token's administration, which is no fix.

### Checks

- eth_getCode at block 26,740,000: 11,035 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0xebd757a1217c2ef2ce772068f82e1e3ff34ab496: verified, name HelioCoin
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: four, on every route: the two keys of 0x589dedbd (quorum 2 of its 3 signers) plus one key of each of two quorum-1 optional verifiers (0x06559ee3, 0x373a6e5c or 0xa59ba433). The required verifier shares no signer with those three, and their signers are distinct addresses. 0x38027580 (quorum 2 of its 2) costs two keys, so it does not lower the count.
- Peers on other chains (peers-read): on BNB Chain, Base and Robinhood Chain token() is the peer itself and its own balance is 0, so those peers burn and mint and hold no HELIO.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the four keys and nobody able to switch; peers scanned.
