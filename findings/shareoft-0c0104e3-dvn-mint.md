---
id: shareoft-0c0104e3-dvn-mint
format: 2
title: "Forged bridge messages mint xBTC without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x0c0104e35a101de9af2e0cb307a15e1175580bd5"
  name: "ShareOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x0c0104e35a101de9af2e0cb307a15e1175580bd5#code
  proxy_of: "0xa06a65032b78106ea47d122387e40e1fbcba942d"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0xe5c6a6b3e6a71cd13f8cda825a0b97589bbb9334"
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
  source: "0xa06a65032b78106ea47d122387e40e1fbcba942d"
  file: "lib/devtools/packages/oft-evm-upgradeable/contracts/oft/OFTUpgradeable.sol"
  line: 94
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x0c0104e35a101de9af2e0cb307a15e1175580bd5"
  fn: "symbol()(string)"
  is: "xBTC"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x0c0104e35a101de9af2e0cb307a15e1175580bd5"
  fn: "totalSupply()(uint256)"
  is: 52954409000000000000
  says: "the supply here is 52.95 xBTC"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x0c0104e35a101de9af2e0cb307a15e1175580bd5"
  fn: "peers(uint32)(bytes32)"
  args: [30110]
  is: "0x000000000000000000000000a06a65032b78106ea47d122387e40e1fbcba942d"
  says: "a sender is set for Arbitrum, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x0c0104e35a101de9af2e0cb307a15e1175580bd5", 30110]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Arbitrum counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa90000000000000000000000000c0104e35a101de9af2e0cb307a15e1175580bd5000000000000000000000000000000000000000000000000000000000000759e"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000002000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d"
  says: "a message from Arbitrum counts with three required verifiers, and one of 2 optional"
  for: [what, evidence-2, justification]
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
- id: "quorum-373a6e5c"
  call: "0x373a6e5c0c4e89e24819f00aa37ea370917aaff4"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-38027580"
  call: "0x380275805876ff19055ea900cdb2b46a94ecf20d"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0x0c0104e35a101de9af2e0cb307a15e1175580bd5"]
  is: "0x6c745f4fb15f5b382593cde1c2227231c5478785"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000000c0104e35a101de9af2e0cb307a15e1175580bd5000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759e0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000002000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d"
  from: "0x6c745f4fb15f5b382593cde1c2227231c5478785"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000000c0104e35a101de9af2e0cb307a15e1175580bd5000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759e0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000002000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0x6c745f4fb15f5b382593cde1c2227231c5478785"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "owner"
  call: "0x0c0104e35a101de9af2e0cb307a15e1175580bd5"
  fn: "owner()(address)"
  is: "0x6c745f4fb15f5b382593cde1c2227231c5478785"
  says: "the owner, who sets the senders and the delegate"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/MintersBelow38.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/routes.txt"
  says: "every route read at block 26,740,000: its peer, verifier set, quorum keys and the delegate's keys"
  for: [what, notes]
- id: "peers-read-7590"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/peers.txt"
  says: "what each peer is: burn-and-mint or an adapter, and what it holds"
  for: [what, notes]
- id: "home"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/README.md"
  says: "where forged tokens can go: the originals locked at the other end, paid to whoever sends the token home"
  for: [what, notes]
- id: "home-release"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/release.txt"
  says: "the lockbox pays the whole escrow on a message from the Ethereum token; one more unit, another sender and another caller are refused"
  for: [what, notes]
- id: "timelock-delay"
  call: "0x6c745f4fb15f5b382593cde1c2227231c5478785"
  fn: "getMinDelay()(uint256)"
  is: 172800
  says: "the owner Timelock waits two days"
  for: [what, notes]
- id: "timelock-proposer"
  call: "0x6c745f4fb15f5b382593cde1c2227231c5478785"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0xb09aa5aeb3702cfd50b6b62bc4532604938f21248a27a1d5ca736082b6819cc1", "0xe4cf02d7657e4f3d124b24c7e574bdc99ebd4571"]
  is: true
  says: "the Safe is a proposer of the Timelock"
  for: [what, notes]
- id: "timelock-executor"
  call: "0x6c745f4fb15f5b382593cde1c2227231c5478785"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63", "0xe4cf02d7657e4f3d124b24c7e574bdc99ebd4571"]
  is: true
  says: "the Safe is an executor of the Timelock"
  for: [what, notes]
- id: "proxyadmin-owner"
  call: "0xe5c6a6b3e6a71cd13f8cda825a0b97589bbb9334"
  fn: "owner()(address)"
  is: "0x6c745f4fb15f5b382593cde1c2227231c5478785"
  says: "the proxy admin is owned by the Timelock"
  for: [notes]
- id: "safe-threshold"
  call: "0xe4cf02d7657e4f3d124b24c7e574bdc99ebd4571"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "it is a Safe that needs 2 of its 3 owners"
  for: [what, notes]
- id: "safe-owners"
  call: "0xe4cf02d7657e4f3d124b24c7e574bdc99ebd4571"
  fn: "getOwners()(address[])"
  is: ["0xcb7dee93b092f6b4a081a6f626670830dd17d2c5", "0x96255781592e1f7cd53cfe61654c2e4391a11eba", "0x3afd7a1a77bf9369654677de99388bd7620c8321"]
  says: "the Safe's owners"
  for: [what, notes]
- id: "owner-sent-cb7d"
  nonce: "0xcb7dee93b092f6b4a081a6f626670830dd17d2c5"
  min: 1
  says: "transactions this owner has sent"
  for: [what, notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: Arbitrum and HyperEVM each need five keys (0x589dedbd 2, 0xa4fe5a5b 1, 0xa59ba433 1 and one of two optional, 0x373a6e5c 1 or 0x38027580 2); the owner is the Timelock 0x6c745f4f (2-day delay, getMinDelay 172800), whose proposer and executor is the Safe 0xe4cf02d7 (2 of 3 owners, one has sent 155 transactions) and which owns the proxy admin 0xe5c6a6b3, so two keys of the Safe switch the verifiers after two days; the HyperEVM adapter holds 653.546063 xBTC and pays it on a message from the Ethereum token (full escrow passes; one unit more, another sender and another caller refused); the Arbitrum peer burns and mints; no market price found, value.basis held. MEDIUM holds."
  claims: "04be254902fb9551393a6060faa576ebb5321792550d733b9b2e2f76c6bd6f70"
related: []
---

## What happens

xBTC is a LayerZero token minted on a message from Arbitrum or HyperEVM. Each route needs five forged verifier keys; fewer, two keys of the Safe that controls its Timelock owner (2 of 3), can switch them after a two-day delay. Sent home to HyperEVM, forged xBTC releases the 653.55 locked there.

## Evidence

- [Its code](https://etherscan.io/address/0xa06a65032b78106ea47d122387e40e1fbcba942d#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Arbitrum through once three required verifiers and one of two optional sign it: five keys. [Its owner](https://etherscan.io/address/0x6c745f4fb15f5b382593cde1c2227231c5478785) is a Timelock that can replace them after two days.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt), test keys in the verifiers' place mint 52.95 xBTC, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 94.

Routes and the fewest keys each needs (routes): Arbitrum and HyperEVM, three required verifiers, 0x589dedbd (2 signers), 0xa4fe5a5b (1) and 0xa59ba433 (1), and one of two optional, 0x373a6e5c (1) or 0x38027580 (2): five keys. Who can change it: 0x6c745f4f, a Timelock with a 2-day delay (getMinDelay 172800). Its proposer and executor is the Safe 0xe4cf02d7, 2 of 3 owners (nonces 155, 0, 0), which owns the proxy admin 0xe5c6a6b3; 0xcb7dee93 (an owner, nonce 155) is also a proposer and canceller, not an executor. Two keys of the Safe switch the verifiers after the delay (switch; refused from another account).

Where forged xBTC can go: its adapter on HyperEVM locks 653.546063 xBTC and accepts this token as its Ethereum peer; a message from here pays it out (home-release). Its owner there is the same Timelock 0x6c745f4f. The Arbitrum peer burns and mints (peers-read-7590).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 1,141 bytes
- EIP-1967 implementation slot at block 26,740,000: 0xa06a65032b78106ea47d122387e40e1fbcba942d
- EIP-1967 admin slot at block 26,740,000: 0xe5c6a6b3e6a71cd13f8cda825a0b97589bbb9334
- Etherscan for 0x0c0104e35a101de9af2e0cb307a15e1175580bd5: verified, name TransparentUpgradeableProxy
- Etherscan for 0xa06a65032b78106ea47d122387e40e1fbcba942d: verified, name ShareOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Every mainnet LayerZero v2 chain id in LayerZero's list read for a peer at block 26,740,000 (routes): Arbitrum and HyperEVM.
- Fewest keys: 5; the switch: two keys of the Safe (2 of 3) and two days.
- Runs: Arbitrum (run). Not run: a pause by the team.
- Where forged xBTC can go: its adapter on HyperEVM (0xc92cdd68986c268a468a3cb11894b9ebbb8c3914) locks 653.546063 xBTC and pays it on a message from here (home-release).
- What it is worth: no market price was found for xBTC, so nothing shows it above $1 million; `value.basis` stays `held` and `value.usd` leaves it out.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7590): every open route read; the front gives the fewest forged keys by either path, the weakest route or switching the verifiers first (#7194), and where forged tokens can go.
