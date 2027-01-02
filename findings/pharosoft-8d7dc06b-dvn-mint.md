---
id: pharosoft-8d7dc06b-dvn-mint
format: 2
title: Forged bridge messages mint PHAROS without backing
status: confirmed
severity: HIGH
justification: Forged verifier keys mint at will and dilute holders; the launch factory pinned the verifiers for good.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  name: PharosOFT
  project: pharos
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x8d7dc06b49317c1c30227f1118aae82f2979f7d3#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x5ae289d680710fef78076a22f494597e8daa61b6'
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
  source: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  file: node_modules/@layerzerolabs/oft-evm/contracts/OFT.sol
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  fn: symbol()(string)
  is: PHAROS
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  fn: totalSupply()(uint256)
  is: 999934359275134067735659979
  says: the supply the token reports is 999,934,359.275134 PHAROS
  for: [evidence-3, notes]
- id: self-token
  call: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  fn: token()(address)
  is: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: local-supply
  call: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  fn: localSupply()(uint256)
  is: 247628457435543067735659979
  says: the balances on Ethereum add up to this; totalSupply() is the figure the platform reports
  for: [evidence-3, notes]
- id: peer
  call: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  fn: peers(uint32)(bytes32)
  args: [30102]
  is: '0x0000000000000000000000008d7dc06b49317c1c30227f1118aae82f2979f7d3'
  says: a sender is set for BNB Chain, so its messages are accepted
  for: [what, notes]
- id: peer-30184
  call: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x0000000000000000000000008d7dc06b49317c1c30227f1118aae82f2979f7d3'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: peer-30416
  call: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  fn: peers(uint32)(bytes32)
  args: [30416]
  is: '0x0000000000000000000000008d7dc06b49317c1c30227f1118aae82f2979f7d3'
  says: a sender is set for Robinhood Chain, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x8d7dc06b49317c1c30227f1118aae82f2979f7d3', 30102]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from BNB Chain counts
  for: [evidence-2, notes]
- id: library-30184
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x8d7dc06b49317c1c30227f1118aae82f2979f7d3', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: library-30416
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x8d7dc06b49317c1c30227f1118aae82f2979f7d3', 30416]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Robinhood Chain counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000008d7dc06b49317c1c30227f1118aae82f2979f7d30000000000000000000000000000000000000000000000000000000000007596'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from BNB Chain counts with 0 required verifiers, and 2 of 3 optional
  for: [what, evidence-2, justification]
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000008d7dc06b49317c1c30227f1118aae82f2979f7d300000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Base counts with 0 required verifiers, and 2 of 3 optional
  for: [what, evidence-2, notes]
- id: verifiers-30416
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000008d7dc06b49317c1c30227f1118aae82f2979f7d300000000000000000000000000000000000000000000000000000000000076d0'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5'
  says: a message from Robinhood Chain counts with 0 required verifiers, and 2 of 3 optional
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
- id: quorum-a59ba433
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: a59ba433-signer-1
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args: ['0x86f0f839417da25586832187967fb830b9bc1d75']
  is: true
  says: one of the two signers of the quorum-1 verifier 0xa59ba433
  for: [what, notes]
- id: a59ba433-signer-2
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args: ['0x598ca3934788fdf2e8dc31a749a45609c54e64f7']
  is: true
  says: the other signer of 0xa59ba433
  for: [what, notes]
- id: a59ba433-signer-size
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signerSize()(uint64)
  is: 2
  says: its signer set is exactly those two
  for: [what, notes]
- id: signer-38027580-1
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0x0f1c93bd0615ff0c495d0eed0c57cc7cb37a0647']
  is: true
  says: one of the two signers of the quorum-2 verifier 0x38027580
  for: [what, notes]
- id: signer-38027580-2
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0xa456953c79c10d853d5e2f44395dae363e267206']
  is: true
  says: the other signer of 0x38027580
  for: [what, notes]
- id: size-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signerSize()(uint64)
  is: 2
  says: its signer set is exactly those two
  for: [what, notes]
- id: signer-589dedbd-1
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x03429038953855beec609022284894049746c164']
  is: true
  says: one of the three signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: signer-589dedbd-2
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x238fc6e3ffa0615925c96b23633f446881978ab5']
  is: true
  says: a second signer of 0x589dedbd
  for: [what, notes]
- id: signer-589dedbd-3
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x9b16cf4574c8e1084a3b38c9d8da3631bb200190']
  is: true
  says: its third signer
  for: [what, notes]
- id: size-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signerSize()(uint64)
  is: 3
  says: its signer set is exactly those three
  for: [what, notes]
- id: shared-86f0-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0x86f0f839417da25586832187967fb830b9bc1d75']
  is: false
  says: a signer of 0xa59ba433 is not a signer of 0x38027580
  for: [notes]
- id: shared-86f0-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x86f0f839417da25586832187967fb830b9bc1d75']
  is: false
  says: nor of 0x589dedbd
  for: [notes]
- id: shared-598c-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0x598ca3934788fdf2e8dc31a749a45609c54e64f7']
  is: false
  says: the other signer of 0xa59ba433 is not a signer of 0x38027580
  for: [notes]
- id: shared-598c-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x598ca3934788fdf2e8dc31a749a45609c54e64f7']
  is: false
  says: nor of 0x589dedbd
  for: [notes]
- id: shared-0f1c-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x0f1c93bd0615ff0c495d0eed0c57cc7cb37a0647']
  is: false
  says: a signer of 0x38027580 is not a signer of 0x589dedbd
  for: [notes]
- id: shared-a456-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0xa456953c79c10d853d5e2f44395dae363e267206']
  is: false
  says: nor is the other, so the three verifiers share no signer
  for: [notes]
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
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0x8d7dc06b49317c1c30227f1118aae82f2979f7d3']
  is: '0xaa40c979041122b1ae7c7b559ee953cd1216b804'
  says: the endpoint delegate is the launch factory, which wrote the routes once
  for: [justification, notes]
- id: factory-pins
  source: '0xaa40c979041122b1ae7c7b559ee953cd1216b804'
  file: src/PharosFactory.sol
  line: 38
  has: After that this contract has no code that can touch the token's routes again.
  says: the factory pins each route at launch and has no code that can touch them again
  for: [what, justification, action, notes]
- id: factory-wire
  source: '0xaa40c979041122b1ae7c7b559ee953cd1216b804'
  file: src/PharosFactory.sol
  line: 311
  has: endpoint.setConfig(token, r.receiveLib, recv);
  says: the factory sets each route verifier config from its fixed table
  for: [justification, notes]
- id: token-sealed
  source: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  file: src/PharosOFT.sol
  line: 41
  has: verifiers can never change again.
  says: the token source says the peers, libraries and verifiers can never change again
  for: [what, justification, notes]
- id: owner
  call: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  fn: owner()(address)
  is: '0x5ae289d680710fef78076a22f494597e8daa61b6'
  says: the token's owner is its PharosTokenOwner contract
  for: [justification, notes]
- id: owner-no-delegate
  bytecode: '0x5ae289d680710fef78076a22f494597e8daa61b6'
  has: ca5eb5e1
  absent: true
  says: the PharosTokenOwner's code has no setDelegate selector, so it cannot name another delegate
  for: [justification, notes]
- id: owner-no-setpeer
  bytecode: '0x5ae289d680710fef78076a22f494597e8daa61b6'
  has: 3400288b
  absent: true
  says: the PharosTokenOwner's code has no setPeer selector, so it cannot add a sender
  for: [notes]
- id: owner-sealed
  source: '0x5ae289d680710fef78076a22f494597e8daa61b6'
  file: src/PharosTokenOwner.sol
  line: 11
  has: no setPeer, no setDelegate, no message inspector, no ownership transfer, no renounce
  says: the owner has no setPeer, no setDelegate and no ownership transfer
  for: [justification, notes]
- id: endpoint-auth
  source: '0x1a44076050125825900e736c501f859c50fe728c'
  file: contracts/EndpointV2.sol
  lines: [355, 356]
  has: if (msg.sender != _oapp && msg.sender != delegates[_oapp]) revert Errors.LZ_Unauthorized();
  says: only the OApp or its delegate can change its libraries or config
  for: [notes]
- id: endpoint-config
  source: '0x1a44076050125825900e736c501f859c50fe728c'
  file: contracts/MessageLibManager.sol
  lines: [307, 308]
  has: _assertAuthorized(_oapp);
  says: the endpoint owner cannot set an OApp's verifier config; only the OApp or its delegate can
  for: [notes]
- id: project
  source: '0x8d7dc06b49317c1c30227f1118aae82f2979f7d3'
  file: src/PharosOFT.sol
  line: 20
  has: /// @title PharosOFT
  says: the verified source names Pharos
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
  says: 'every peer set on Ethereum at the block, read on its own chain: all burn and mint and hold no PHAROS'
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran at block 26,740,000: all three routes need three forged keys (the quorum-1 verifier 0xa59ba433 plus either quorum-2 verifier, no shared signer; 0x38027580's signers rotated at block 26,609,380), nobody can change the verifiers (factory pins the routes once; owner has no setDelegate or setPeer), the run mints and refuses one verifier short, and the peers burn and mint."
  claims: "c880437203f36058ef65d9a7ddb3272aab5a92064a6b43416e2e7a6a97ec0580"
related: []
---

## What happens

This LayerZero launch token mints PHAROS when a message from BNB Chain, Base or Robinhood Chain says so. Three forged verifier keys are enough on any route, and nobody can change the verifiers.

## Evidence

- [Its code](https://etherscan.io/address/0x8d7dc06b49317c1c30227f1118aae82f2979f7d3#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message through once two of three verifiers sign it; the cheapest pair is three keys.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt), test keys in the verifiers' place mint 999,934,359 PHAROS; the balances on Ethereum add up to 247,628,457.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 3 chains (BNB Chain, Base and Robinhood Chain); each asks for no required verifier and two of three optional verifiers (0x38027580 quorum 2, 0x589dedbd quorum 2 and 0xa59ba433 quorum 1). The cheapest pair is 0xa59ba433 (one key) and either quorum-2 verifier (two keys): three keys, and the three verifiers share no signer. The run uses BNB Chain. Who can change it: nobody. The endpoint delegate is the launch factory 0xaa40c979, whose source writes each route once at launch and says it never touches the token's routes again; the owner is PharosTokenOwner 0x5ae289d6, which has no setDelegate and no setPeer. The endpoint lets only the OApp or its delegate change its config.

Rating: nothing in the token's administration can change the verifiers, and the only fix is a new token holders move to: HIGH.

### Checks

- eth_getCode at block 26,740,000: 19,256 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x5ae289d680710fef78076a22f494597e8daa61b6
- Sourcify for 0x8d7dc06b49317c1c30227f1118aae82f2979f7d3: verified, name PharosOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply the platform reports; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: three, on every route: the quorum-1 verifier 0xa59ba433's one signer plus the two keys of either quorum-2 verifier (0x38027580 or 0x589dedbd). The three verifiers share no signer, so no pair of verifiers needs fewer. 0x38027580 rotated its two signers at block 26,609,380, before the block.
- Peers on other chains (peers-read): on BNB Chain, Base and Robinhood Chain token() is the peer itself and its own balance is 0, so those peers burn and mint and hold no PHAROS.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7577): every open route read; the front names the three keys; the factory pin and the sealed owner read; peers scanned.
