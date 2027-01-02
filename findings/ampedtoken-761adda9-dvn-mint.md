---
id: ampedtoken-761adda9-dvn-mint
format: 2
title: Forged bridge messages mint AMPED without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x761adda96819c4b31640679cd784594766f2681f'
  name: AmpedToken
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x761adda96819c4b31640679cd784594766f2681f#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0xd731ec387c051cdf260c27052c12c5e0f25969c8'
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
  source: '0x761adda96819c4b31640679cd784594766f2681f'
  file: '@layerzerolabs/oft-evm/contracts/OFT.sol'
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x761adda96819c4b31640679cd784594766f2681f'
  fn: symbol()(string)
  is: AMPED
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x761adda96819c4b31640679cd784594766f2681f'
  fn: totalSupply()(uint256)
  is: 42572477852000000000000
  says: the supply the token reports is 42,572.477852 AMPED
  for: [evidence-3, notes]
- id: self-token
  call: '0x761adda96819c4b31640679cd784594766f2681f'
  fn: token()(address)
  is: '0x761adda96819c4b31640679cd784594766f2681f'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x761adda96819c4b31640679cd784594766f2681f'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x00000000000000000000000099ed8c89d6ed3a05e73bfa0ce0213bb942061a65'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: peer-30309
  call: '0x761adda96819c4b31640679cd784594766f2681f'
  fn: peers(uint32)(bytes32)
  args: [30309]
  is: '0x00000000000000000000000099ed8c89d6ed3a05e73bfa0ce0213bb942061a65'
  says: a sender is set for Lightlink, so its messages are accepted
  for: [what, notes]
- id: peer-30332
  call: '0x761adda96819c4b31640679cd784594766f2681f'
  fn: peers(uint32)(bytes32)
  args: [30332]
  is: '0x0000000000000000000000004cae73a23078e7a94d1e828fa3baba5080c04fca'
  says: a sender is set for Sonic, so its messages are accepted
  for: [what, notes]
- id: peer-30367
  call: '0x761adda96819c4b31640679cd784594766f2681f'
  fn: peers(uint32)(bytes32)
  args: [30367]
  is: '0x00000000000000000000000099ed8c89d6ed3a05e73bfa0ce0213bb942061a65'
  says: a sender is set for HyperEVM, so its messages are accepted
  for: [what, notes]
- id: peer-30416
  call: '0x761adda96819c4b31640679cd784594766f2681f'
  fn: peers(uint32)(bytes32)
  args: [30416]
  is: '0x00000000000000000000000099ed8c89d6ed3a05e73bfa0ce0213bb942061a65'
  says: a sender is set for Robinhood Chain, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x761adda96819c4b31640679cd784594766f2681f', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: library-30309
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x761adda96819c4b31640679cd784594766f2681f', 30309]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Lightlink counts
  for: [evidence-2, notes]
- id: library-30332
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x761adda96819c4b31640679cd784594766f2681f', 30332]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Sonic counts
  for: [evidence-2, notes]
- id: library-30367
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x761adda96819c4b31640679cd784594766f2681f', 30367]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from HyperEVM counts
  for: [evidence-2, notes]
- id: library-30416
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x761adda96819c4b31640679cd784594766f2681f', 30416]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Robinhood Chain counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000761adda96819c4b31640679cd784594766f2681f00000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Base counts with 2 required verifiers, no optional one
  for: [what, evidence-2, justification]
- id: verifiers-30309
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000761adda96819c4b31640679cd784594766f2681f0000000000000000000000000000000000000000000000000000000000007665'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Lightlink counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: verifiers-30332
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000761adda96819c4b31640679cd784594766f2681f000000000000000000000000000000000000000000000000000000000000767c'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Sonic counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: verifiers-30367
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000761adda96819c4b31640679cd784594766f2681f000000000000000000000000000000000000000000000000000000000000769f'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  says: a message from HyperEVM counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: verifiers-30416
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000761adda96819c4b31640679cd784594766f2681f00000000000000000000000000000000000000000000000000000000000076d0'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Robinhood Chain counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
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
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0x761adda96819c4b31640679cd784594766f2681f']
  is: '0xd731ec387c051cdf260c27052c12c5e0f25969c8'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000761adda96819c4b31640679cd784594766f2681f000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  from: '0xd731ec387c051cdf260c27052c12c5e0f25969c8'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000761adda96819c4b31640679cd784594766f2681f000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-key
  code: '0xd731ec387c051cdf260c27052c12c5e0f25969c8'
  is: empty
  says: that account is a plain key
  for: [notes]
- id: delegate-sent
  nonce: '0xd731ec387c051cdf260c27052c12c5e0f25969c8'
  min: 44
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0x761adda96819c4b31640679cd784594766f2681f'
  fn: owner()(address)
  is: '0xd731ec387c051cdf260c27052c12c5e0f25969c8'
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
  says: 'every peer set on Ethereum at the block, read on its own chain: all five burn and mint and hold none'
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
  note: "tools/verify_card.py, another model, from --prepare: All five routes read with three keys each, the delegate's one key can switch first, and every check re-ran ok at block 26,740,000."
  claims: "4051ecfcee51e74f0ed015a2221f4e6d44293875586b061d980bb98483dfb26f"
related: []
---

## What happens

This LayerZero bridge mints AMPED when a message from Base, Lightlink, Sonic, HyperEVM or Robinhood Chain says so. Three forged verifier keys are enough on any route, or one key of the delegate 0xd731ec38, which can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0x761adda96819c4b31640679cd784594766f2681f#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0xd731ec387c051cdf260c27052c12c5e0f25969c8) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 42,572 AMPED, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 5 chains: Base, Lightlink, Sonic, HyperEVM and Robinhood Chain. Every route asks for two required verifiers (0x589dedbd quorum 2 of its 3 signers and 0xa59ba433 quorum 1 of its 2: three keys), and the two verifiers share no signer. The run uses Base. Who can change it: 0xd731ec38, a plain key that has sent 44 transactions, is the owner and the endpoint delegate (switch; refused from another account), and one key of it is fewer than the routes' three.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 17,669 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xd731ec387c051cdf260c27052c12c5e0f25969c8
- Etherscan for 0x761adda96819c4b31640679cd784594766f2681f: verified, name AmpedToken
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0xd731ec38, the owner and delegate (plain key, 44 transactions sent), can set the verifiers at once (switch); the five routes each need three, so one key is fewer.
- Peers on other chains (peers-read): on Base, Lightlink, Sonic, HyperEVM and Robinhood Chain token() is the peer itself and its own balance is 0, so those peers burn and mint and hold no AMPED.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the delegate's one key; peers scanned.
