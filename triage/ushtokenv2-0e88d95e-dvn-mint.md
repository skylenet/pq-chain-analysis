---
id: ushtokenv2-0e88d95e-dvn-mint
format: 2
title: "Forged bridge messages mint tXYH without backing"
status: candidate
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x0e88d95e7fc07004d0ac8304f840b0872d432d84"
  name: "USHTokenV2"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x0e88d95e7fc07004d0ac8304f840b0872d432d84#code
  proxy_of: "0xe3dd2e7177c9325356eecd0d35aa630959d61aa2"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Require a verifier that checks post-quantum signatures on every route, once one exists."
evidence_level: executed
checks:
- id: "mint"
  source: "0xe3dd2e7177c9325356eecd0d35aa630959d61aa2"
  file: "contracts/vendor/layerzero-oft-upgradeable/oft/OFTUpgradeable.sol"
  line: 120
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x0e88d95e7fc07004d0ac8304f840b0872d432d84"
  fn: "symbol()(string)"
  is: "tXYH"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x0e88d95e7fc07004d0ac8304f840b0872d432d84"
  fn: "totalSupply()(uint256)"
  is: 687052530872196372839278
  says: "the supply here is 687,052 tXYH"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x0e88d95e7fc07004d0ac8304f840b0872d432d84"
  fn: "peers(uint32)(bytes32)"
  args: [30106]
  is: "0x0000000000000000000000000e88d95e7fc07004d0ac8304f840b0872d432d84"
  says: "a sender is set for Avalanche, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x0e88d95e7fc07004d0ac8304f840b0872d432d84", 30106]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from Avalanche counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa90000000000000000000000000e88d95e7fc07004d0ac8304f840b0872d432d84000000000000000000000000000000000000000000000000000000000000759a"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Avalanche counts with four required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-38027580"
  call: "0x380275805876ff19055ea900cdb2b46a94ecf20d"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-a4fe5a5b"
  call: "0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-a59ba433"
  call: "0xa59ba433ac34d2927232918ef5b2eaafcf130ba5"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0x0e88d95e7fc07004d0ac8304f840b0872d432d84"]
  is: "0xc107a41a3dce0f48e9e1dfedc05fbe3677565df8"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000000e88d95e7fc07004d0ac8304f840b0872d432d84000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759a0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0xc107a41a3dce0f48e9e1dfedc05fbe3677565df8"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000000e88d95e7fc07004d0ac8304f840b0872d432d84000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759a0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0xc107a41a3dce0f48e9e1dfedc05fbe3677565df8"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/29c434c362926cf47ee89d9037a30b1920bc1ca5/message-minters-below-46/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/29c434c362926cf47ee89d9037a30b1920bc1ca5/message-minters-below-46/MintersBelow46.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews: []
related: ["ushtokenv2-0e88d95e-signed-shortcut-lost"]
---

## What happens

This contract is the LayerZero bridge of tXYH: it mints tXYH when a message from Avalanche says so. The message counts once four verifiers have signed it with ECDSA keys. A quantum attacker who recovers six keys mints tXYH at will.

## Evidence

- [Its code](https://etherscan.io/address/0xe3dd2e7177c9325356eecd0d35aa630959d61aa2#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Avalanche through once four verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/29c434c362926cf47ee89d9037a30b1920bc1ca5/message-minters-below-46/run-1.txt), test keys in the verifiers' place mint 687,052 tXYH, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 120.

A sender is set for one chain, Avalanche. Who can change it: 0xc107a41a, a contract, sets the verifiers.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 130 bytes
- EIP-1967 implementation slot at block 26,740,000: 0xe3dd2e7177c9325356eecd0d35aa630959d61aa2
- EIP-1967 admin slot empty; the implementation has an upgrade function; owner() at block 26,740,000: no answer
- the verified source of 0xe3dd2e7177c9325356eecd0d35aa630959d61aa2 can upgrade: _authorizeUpgrade in USHTokenBase does not always revert
- Sourcify for 0x0e88d95e7fc07004d0ac8304f840b0872d432d84: verified, name ERC1967Proxy
- Sourcify for 0xe3dd2e7177c9325356eecd0d35aa630959d61aa2: verified, name USHTokenV2
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
