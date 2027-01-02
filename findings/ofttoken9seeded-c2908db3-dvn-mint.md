---
id: ofttoken9seeded-c2908db3-dvn-mint
format: 2
title: "Forged bridge messages mint jitoSOL without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b"
  name: "OFTToken9Seeded"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b#code
  proxy_of: "0x528ef87522e0ab8d79e93002cbfade726c52856e"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0xf6e11c5aaaca6527cf635d257eaa9a93c8164a43"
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
  source: "0x528ef87522e0ab8d79e93002cbfade726c52856e"
  file: "@layerzerolabs/oft-evm-upgradeable/contracts/oft/OFTUpgradeable.sol"
  line: 94
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b"
  fn: "symbol()(string)"
  is: "jitoSOL"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b"
  fn: "totalSupply()(uint256)"
  is: 236525614000
  says: "the supply here is 236 jitoSOL"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0x7f7c264eb5dce87bcef833ff0f8e004265deac7260f44305765754ff6fa430fc"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b", 30168]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Solana counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000c2908db337aa16fb22b01bd4e8ff91460b23ff4b00000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Solana counts with three required verifiers, no optional one"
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
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b"]
  is: "0x62c004a89edbd7becbdf54e14779b7e7f5b390f7"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000c2908db337aa16fb22b01bd4e8ff91460b23ff4b000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x62c004a89edbd7becbdf54e14779b7e7f5b390f7"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000c2908db337aa16fb22b01bd4e8ff91460b23ff4b000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0x62c004a89edbd7becbdf54e14779b7e7f5b390f7"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "delegate-threshold"
  call: "0x62c004a89edbd7becbdf54e14779b7e7f5b390f7"
  fn: "getThreshold()(uint256)"
  is: 1
  says: "it is a Safe that needs 1 of its 2 owners"
  for: [notes]
- id: "owner"
  call: "0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b"
  fn: "owner()(address)"
  is: "0x62c004a89edbd7becbdf54e14779b7e7f5b390f7"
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
- id: "home-solana"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/89ed52e84ad092574d33c9539a4254bb04117dbc/minter-homes-7590/release.txt"
  says: "Solana's store is an adapter (type 1) holding the escrow, accepts this token as its Ethereum peer, not paused, no rate limit"
  for: [what, notes]
- id: "safe-owners"
  call: "0x62c004a89edbd7becbdf54e14779b7e7f5b390f7"
  fn: "getOwners()(address[])"
  is: ["0x12d612647e8bcacec9148e477cade67bd07abc78", "0x5f8d40613d49179376a200cc808d322f4331453a"]
  says: "the Safe's owners"
  for: [what, notes]
- id: "owner-sent-12d6"
  nonce: "0x12d612647e8bcacec9148e477cade67bd07abc78"
  min: 1
  says: "transactions this owner has sent"
  for: [what, notes]
- id: "owner-sent-5f8d"
  nonce: "0x5f8d40613d49179376a200cc808d322f4331453a"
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
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: the Solana route needs five keys (0x38027580 2, 0x589dedbd 2, 0xa4fe5a5b 1); the Safe 0x62c004a8 needs 1 of 2 owners and both have sent transactions (nonce 1), so one key switches the verifiers first; the Solana store is an adapter holding 242.785097 jitoSOL, accepts this token as its peer for 30101, is not paused and has no rate limit; about $18,300, under $1 million so value.basis stays held. MEDIUM holds."
  claims: "ffd7e1e6b54c3962c977c574a50c9c596f7aceca547900f0f7183e22763397bd"
related: []
---

## What happens

jitoSOL is a LayerZero token minted on a message from Solana. Its route needs five forged verifier keys, or one key of the Safe that sets them (1 of 2 owners), which can switch the verifiers first. Sent home to Solana, forged jitoSOL releases the 242.79 jitoSOL locked there.

## Evidence

- [Its code](https://etherscan.io/address/0x528ef87522e0ab8d79e93002cbfade726c52856e#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Solana through once three verifiers' quorums sign it: five keys. [Its delegate](https://etherscan.io/address/0x62c004a89edbd7becbdf54e14779b7e7f5b390f7), a Safe that needs 1 of 2 owners, may replace them.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt), test keys in the verifiers' place mint 236 jitoSOL, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 94.

Routes and the fewest keys each needs (routes): Solana, three required verifiers, 0x38027580 (2 signers), 0x589dedbd (2), 0xa4fe5a5b (1): five keys. Who can change it: 0x62c004a8, a Safe that needs 1 of 2 owners; both owners have sent transactions (nonce 1), so one key switches the verifiers first (switch; refused from another account).

Where forged jitoSOL can go: its store on Solana (9aeaRHgETzGgd4c7i13eMte5ZMMceRi1n2Veegk3ZEJF) is an adapter (type 1) holding 242.785097 jitoSOL in its escrow, accepts this token as its Ethereum peer for 30101, is not paused, has no rate limit, and the program's lz_receive pays an Adapter store from the escrow (home-solana). Its admin is H4xe9o1oqyuxX3E2JNXzrouUA758ThNr5ju5yvHhvx94; the program's upgrade authority is 3q6mZWhxYCSBwjJNHA5v5SuGhjAsm1Qhy498AvNc6TgE.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 2,739 bytes
- EIP-1967 implementation slot at block 26,740,000: 0x528ef87522e0ab8d79e93002cbfade726c52856e
- EIP-1967 admin slot at block 26,740,000: 0xf6e11c5aaaca6527cf635d257eaa9a93c8164a43
- Sourcify for 0xc2908db337aa16fb22b01bd4e8ff91460b23ff4b: verified, name TransparentUpgradeableProxy
- Sourcify for 0x528ef87522e0ab8d79e93002cbfade726c52856e: verified, name OFTToken9Seeded
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Every mainnet LayerZero v2 chain id in LayerZero's list read for a peer at block 26,740,000 (routes): only Solana.
- Fewest keys: 5; the switch: one key of the Safe (1 of 2), fewer than the route needs.
- Runs: Solana (run). Not run: a pause by the team.
- Where forged jitoSOL can go: its Solana store locks 242.785097 jitoSOL and pays it on a message from here (home-solana).
- What it is worth: about $18,300 at a market price that no feed here checks, under $1 million, so `value.basis` stays `held`. `value.usd` leaves it out, because our price list has no feed for it.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7590): every open route read; the front gives the fewest forged keys by either path, the weakest route or switching the verifiers first (#7194), and where forged tokens can go.
