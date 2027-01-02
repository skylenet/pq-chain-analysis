---
id: kiloextoken-fcd05460-dvn-mint
format: 2
title: Forged bridge messages mint KILO without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  name: KiloExToken
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xfcd05460cb7f8f92ec5e82c939c599f531a7019a#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x5e9fac9406a5c182cf22deecdb6deae28b856c0c'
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
  source: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  file: '@layerzerolabs/oft-evm/contracts/OFT.sol'
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  fn: symbol()(string)
  is: KILO
  says: the token's symbol
  for: [what]
- id: supply
  call: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  fn: totalSupply()(uint256)
  is: 0
  says: the supply the token reports is 0.000000 KILO
  for: [evidence-3, notes]
- id: self-token
  call: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  fn: token()(address)
  is: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  fn: peers(uint32)(bytes32)
  args: [30102]
  is: '0x000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a'
  says: a sender is set for BNB Chain, so its messages are accepted
  for: [what, notes]
- id: peer-30184
  call: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: peer-30202
  call: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  fn: peers(uint32)(bytes32)
  args: [30202]
  is: '0x000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a'
  says: a sender is set for opBNB, so its messages are accepted
  for: [what, notes]
- id: peer-30217
  call: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  fn: peers(uint32)(bytes32)
  args: [30217]
  is: '0x000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a'
  says: a sender is set for Manta, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xfcd05460cb7f8f92ec5e82c939c599f531a7019a', 30102]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from BNB Chain counts
  for: [evidence-2, notes]
- id: library-30184
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xfcd05460cb7f8f92ec5e82c939c599f531a7019a', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: library-30202
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xfcd05460cb7f8f92ec5e82c939c599f531a7019a', 30202]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from opBNB counts
  for: [evidence-2, notes]
- id: library-30217
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xfcd05460cb7f8f92ec5e82c939c599f531a7019a', 30217]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Manta counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a0000000000000000000000000000000000000000000000000000000000007596'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df20000000000000000000000000000000000000000000000000000000000000000'
  says: a message from BNB Chain counts with 2 required verifiers, no optional one
  for: [what, evidence-2, justification]
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a00000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df20000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Base counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: verifiers-30202
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a00000000000000000000000000000000000000000000000000000000000075fa'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df20000000000000000000000000000000000000000000000000000000000000000'
  says: a message from opBNB counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: verifiers-30217
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a0000000000000000000000000000000000000000000000000000000000007609'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df20000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Manta counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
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
- id: not-20cb-in-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0x20cbb0a8dd90fb5f0f9a88ae74896a82a7a4fd13']
  is: false
  says: a signer of 0x7a23612f is not a signer of 0x38027580
  for: [what, notes]
- id: dvn-ecdsa-38027580
  source: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  file: contracts/uln/dvn/MultiSig.sol
  line: 91
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: dvn-duplicates-38027580
  source: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  file: contracts/uln/dvn/MultiSig.sol
  line: 94
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0xfcd05460cb7f8f92ec5e82c939c599f531a7019a']
  is: '0x5e9fac9406a5c182cf22deecdb6deae28b856c0c'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df20000000000000000000000000000000000000000000000000000000000000000'
  from: '0x5e9fac9406a5c182cf22deecdb6deae28b856c0c'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000fcd05460cb7f8f92ec5e82c939c599f531a7019a000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d0000000000000000000000007a23612f07d81f16b26cf0b5a4c3eca0e8668df20000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-code
  code: '0x5e9fac9406a5c182cf22deecdb6deae28b856c0c'
  is: contract
  says: that account is a contract
  for: [notes]
- id: delegate-threshold
  call: '0x5e9fac9406a5c182cf22deecdb6deae28b856c0c'
  fn: getThreshold()(uint256)
  is: 2
  says: it is a Safe that needs 2 of its 4 owners
  for: [notes]
- id: delegate-owners
  call: '0x5e9fac9406a5c182cf22deecdb6deae28b856c0c'
  fn: getOwners()(address[])
  is: ['0x1ff04630e3aaa9e693f2b92f1b8f6b2567b94bb6', '0xde3a4b43ec723d9e2895fe7149dd6b783f3f06b7', '0x3ed6a13046e2fabdfcd7fef779a58afd45c5c7cc', '0xadc4166233c534b54cfef672bcf79be157b5f60c']
  says: its 4 owners
  for: [notes]
- id: delegate-nonce
  call: '0x5e9fac9406a5c182cf22deecdb6deae28b856c0c'
  fn: nonce()(uint256)
  is: 6
  says: transactions the Safe has sent
  for: [notes]
- id: owner-sent-1
  nonce: '0x1ff04630e3aaa9e693f2b92f1b8f6b2567b94bb6'
  min: 1
  says: 'transactions 0x1ff04630 has sent: one of the Safe keys'
  for: [notes]
- id: owner-sent-2
  nonce: '0xde3a4b43ec723d9e2895fe7149dd6b783f3f06b7'
  min: 1
  says: 'transactions 0xde3a4b43 has sent: one of the Safe keys'
  for: [notes]
- id: owner-sent-3
  nonce: '0xadc4166233c534b54cfef672bcf79be157b5f60c'
  min: 1
  says: 'transactions 0xadc41662 has sent: one of the Safe keys'
  for: [notes]
- id: owner
  call: '0xfcd05460cb7f8f92ec5e82c939c599f531a7019a'
  fn: owner()(address)
  is: '0x5e9fac9406a5c182cf22deecdb6deae28b856c0c'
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
  note: "tools/verify_card.py, another model, from --prepare: All four routes read with three keys each, the owner Safe's two keys switch first, and every check re-ran ok at block 26,740,000."
  claims: "6e808f5cbcf7ace87bf237322fe90c6f132df8f0e4112d0d3fca59833108de01"
related: []
---

## What happens

This LayerZero bridge mints KILO when a message from BNB Chain, Base, opBNB or Manta says so. Three forged verifier keys are enough on any route, or two keys of the owner Safe 0x5e9fac94, which can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0xfcd05460cb7f8f92ec5e82c939c599f531a7019a#code) mints whatever amount a delivered message states.
- [Its owner Safe](https://etherscan.io/address/0x5e9fac9406a5c182cf22deecdb6deae28b856c0c) may replace the verifiers: 2 of its 4 owners. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 1,000 KILO, with no supply here before; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 4 chains: BNB Chain, Base, opBNB and Manta. Every route asks for two required verifiers (0x38027580 quorum 2 of its 2 signers and 0x7a23612f quorum 1 of its 1: three keys), and the two verifiers share no signer. The run uses BNB Chain. Who can change it: 0x5e9fac94, a Safe that needs 2 of its 4 owners, is the owner and the endpoint delegate (switch; refused from another account); three of its owners have sent transactions (nonces 60, 85 and 11), the fourth none. Two keys of the Safe are fewer than the route's three.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 13,302 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x5e9fac9406a5c182cf22deecdb6deae28b856c0c
- Sourcify for 0xfcd05460cb7f8f92ec5e82c939c599f531a7019a: verified, name KiloExToken
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted 1,000 new tokens, the supply here being 0; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: two, through the team's own Safe. The owner Safe 0x5e9fac94 needs 2 of its 4 owners, three of whom have sent transactions (nonces 60, 85 and 11), the fourth none; the routes need three (0x38027580 quorum 2 plus 0x7a23612f quorum 1).
- Peers on other chains (peers-read): on BNB Chain, Base, opBNB and Manta token() is the peer itself and its own balance is 0, so those peers burn and mint and hold no KILO.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the two keys of the owner Safe; peers scanned.
