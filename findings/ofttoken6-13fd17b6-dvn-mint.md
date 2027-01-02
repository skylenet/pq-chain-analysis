---
id: ofttoken6-13fd17b6-dvn-mint
format: 2
title: Forged bridge messages mint FXRP without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x13fd17b60735be034b874e31ef4aed2cd613c9f9'
  name: OFTToken6
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x13fd17b60735be034b874e31ef4aed2cd613c9f9#code
  proxy_of: '0x9bdece7cf43856c0afccde17e1da1157976c25da'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0xa61df3c0a8509cfb1d20225e3c3663b8d6806152'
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
  source: '0x9bdece7cf43856c0afccde17e1da1157976c25da'
  file: '@layerzerolabs/oft-evm-upgradeable/contracts/oft/OFTUpgradeable.sol'
  line: 94
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x13fd17b60735be034b874e31ef4aed2cd613c9f9'
  fn: symbol()(string)
  is: FXRP
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x13fd17b60735be034b874e31ef4aed2cd613c9f9'
  fn: totalSupply()(uint256)
  is: 72071826927
  says: the supply the token reports is 72,071.826927 FXRP
  for: [evidence-3, notes]
- id: self-token
  call: '0x13fd17b60735be034b874e31ef4aed2cd613c9f9'
  fn: token()(address)
  is: '0x13fd17b60735be034b874e31ef4aed2cd613c9f9'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x13fd17b60735be034b874e31ef4aed2cd613c9f9'
  fn: peers(uint32)(bytes32)
  args: [30295]
  is: '0x0000000000000000000000008f8c29b0271d4c60435daf148df4a84edcb21c98'
  says: a sender is set for Flare, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x13fd17b60735be034b874e31ef4aed2cd613c9f9', 30295]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Flare counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa900000000000000000000000013fd17b60735be034b874e31ef4aed2cd613c9f90000000000000000000000000000000000000000000000000000000000007657'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Flare counts with 3 required verifiers, no optional one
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
- id: dvn2-duplicates
  source: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  file: contracts/uln/dvn/MultiSig.sol
  line: 107
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: dvn2-ecdsa
  source: '0x373a6e5c0c4e89e24819f00aa37ea370917aaff4'
  file: contracts/uln/dvn/MultiSig.sol
  line: 104
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0x13fd17b60735be034b874e31ef4aed2cd613c9f9']
  is: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f9000000000000000000000000013fd17b60735be034b874e31ef4aed2cd613c9f9000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076570000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f9000000000000000000000000013fd17b60735be034b874e31ef4aed2cd613c9f9000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076570000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000'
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
  call: '0x13fd17b60735be034b874e31ef4aed2cd613c9f9'
  fn: owner()(address)
  is: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  says: the owner, who sets the senders and the delegate
  for: [notes]
- id: proxy-admin-owner
  call: '0xa61df3c0a8509cfb1d20225e3c3663b8d6806152'
  fn: owner()(address)
  is: '0x62c004a89edbd7becbdf54e14779b7e7f5b390f7'
  says: the proxy admin 0xa61df3c0 is owned by the same Safe
  for: [notes]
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
  says: 'every peer set on Ethereum at the block, read on its own chain: no lockbox holds more than $1M'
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-ran at block 26,740,000: the Flare route needs five forged keys (quorums 2, 2, 1), the owner Safe 0x62c004a8 (1 of 2) is owned by a Timelock (one-day delay, proposer Safe 3 of 5, five executor keys) and a 6-of-8 Safe, so three keys switch the verifiers first; the run mints and refuses one verifier short; the Flare lockbox holds 95,871.83 FXRP, under $1M."
  claims: "a32c3308e6d69c77365db435be11f37fec624df9766661cad69e069902d43e7c"
related: []
---

## What happens

This LayerZero bridge mints FXRP when a message from Flare says so. Five forged verifier keys are enough, or three keys of the owner Safe's Timelock path, which can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0x9bdece7cf43856c0afccde17e1da1157976c25da#code) mints whatever amount a delivered message states.
- [Its owner Safe](https://etherscan.io/address/0x62c004a89edbd7becbdf54e14779b7e7f5b390f7) may replace the verifiers: its Timelock takes a 3-of-5 proposal, executed after a day. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Flare through once three verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/5ab00c84fa2fd9b679d534faee9aff5a1c66af97/message-minters-below-36/run-1.txt), test keys in the verifiers' place mint 72,071 FXRP, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 94.

A sender is set for one chain, Flare; the route asks for three required verifiers (0x38027580 quorum 2, 0x589dedbd quorum 2 and 0xa4fe5a5b quorum 1: five keys). Who can change it: the owner and endpoint delegate is the Safe 0x62c004a8 (1 of 2 owners), owned by the Timelock 0x12d61264 (delay one day) and the Safe 0x5f8d4061 (6 of 8). The Timelock's proposer is the Safe 0x169a99b9 (3 of 5 owners) and its executors are five plain keys, the same five that own the proposer Safe. Three keys of the proposer Safe, one of them an executor, schedule the switch and, after the day, execute it; the nested Safe needs six. Three is fewer than the route's five.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 2,739 bytes
- EIP-1967 implementation slot at block 26,740,000: 0x9bdece7cf43856c0afccde17e1da1157976c25da
- EIP-1967 admin slot at block 26,740,000: 0xa61df3c0a8509cfb1d20225e3c3663b8d6806152
- Sourcify for 0x13fd17b60735be034b874e31ef4aed2cd613c9f9: verified, name TransparentUpgradeableProxy
- Sourcify for 0x9bdece7cf43856c0afccde17e1da1157976c25da: verified, name OFTToken6
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: three, through the team's own Safe. The owner Safe 0x62c004a8 (1 of 2) is owned by the Timelock 0x12d61264 and the nested Safe 0x5f8d4061 (6 of 8); the Timelock's proposer Safe 0x169a99b9 needs 3 of its 5 owners, and one of the five executors (the same five keys) executes after the one-day delay. The Flare route needs five. The proxy admin 0xa61df3c0 is owned by the same Safe.
- Peers on other chains (peers-read): the Flare peer 0x8f8c29b0 holds 95,871.826927 FXRP in a lockbox, about $69,000 at the market price found. Under $1M, so `value.basis` stays held.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7577): every open route read; the front names the three keys of the owner Safe's Timelock path; peers scanned.
