---
id: midaslzmintburnoftadapter-55b40c5e-dvn-mint
format: 2
title: "Forged bridge messages mint obeatUSD without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6"
  name: "MidasLzMintBurnOFTAdapter"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6#code
  proxy_of:
  copies: 1
  family:
  upgradeable:
  admin: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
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
  source: "0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6"
  file: "@layerzerolabs/oft-evm/contracts/MintBurnOFTAdapter.sol"
  line: 111
  has: "minterBurner.mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "token"
  call: "0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6"
  fn: "token()(address)"
  is: "0x2ce15146958bf305dadebbbf31f2d5a4f2574b43"
  says: "the token this adapter mints"
  for: [what]
- id: "symbol"
  call: "0x2ce15146958bf305dadebbbf31f2d5a4f2574b43"
  fn: "symbol()(string)"
  is: "obeatUSD"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x2ce15146958bf305dadebbbf31f2d5a4f2574b43"
  fn: "totalSupply()(uint256)"
  is: 4000000000000000000
  says: "the supply here is 4 obeatUSD"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6"
  fn: "peers(uint32)(bytes32)"
  args: [30367]
  is: "0x0000000000000000000000005d6ffd092776ac02bbbcbf8eae8e62a75adb3e10"
  says: "a sender is set for HyperEVM, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6", 30367]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from HyperEVM counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000055b40c5ebc53c4b03a7cba602c6ceed3fc2349c6000000000000000000000000000000000000000000000000000000000000769f"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from HyperEVM counts with three required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-373a6e5c"
  call: "0x373a6e5c0c4e89e24819f00aa37ea370917aaff4"
  fn: "quorum()(uint64)"
  is: 1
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
  args: ["0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6"]
  is: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f9000000000000000000000000055b40c5ebc53c4b03a7cba602c6ceed3fc2349c6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000769f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  from: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f9000000000000000000000000055b40c5ebc53c4b03a7cba602c6ceed3fc2349c6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000769f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "delegate-threshold"
  call: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "it is a Safe that needs 2 of its 3 owners"
  for: [notes]
- id: "owner"
  call: "0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6"
  fn: "owner()(address)"
  is: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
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
- id: "safe-owners"
  call: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  fn: "getOwners()(address[])"
  is: ["0x8003544d32ee074aa8a1fb72129fa8ef7fe02e5f", "0x82b30194beae06d991bc71850f949ec8cb7e0cb7", "0x6799a3173b65b5accaf28c24606185b25af6a17b"]
  says: "the Safe's owners"
  for: [what, notes]
- id: "owner-sent-8003"
  nonce: "0x8003544d32ee074aa8a1fb72129fa8ef7fe02e5f"
  min: 1
  says: "transactions this owner has sent"
  for: [what, notes]
- id: "owner-sent-82b3"
  nonce: "0x82b30194beae06d991bc71850f949ec8cb7e0cb7"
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
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: the HyperEVM route needs four keys (0x373a6e5c 1, 0x589dedbd 2, 0xa4fe5a5b 1); the Safe 0xb60842e9 needs 2 of 3 owners, two of whom have sent transactions (nonces 1269 and 1), so two keys switch the verifiers first (setConfig passes from the Safe and is refused from another); its HyperEVM peer adapter holds none of obeatUSD; the run mints with test keys and refuses one verifier short. MEDIUM holds."
  claims: "2aca53c4d1e2730015a1bae7c44e2a82ba15be19be938f427102fa5367682ab7"
related: []
---

## What happens

This adapter mints obeatUSD when a message from HyperEVM says so. Its route needs four forged verifier keys; fewer, two keys of the Safe that sets them (2 of 3 owners), can switch the verifiers first and mint at will. Its HyperEVM peer is an adapter holding none.

## Evidence

- [Its code](https://etherscan.io/address/0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from HyperEVM through once three verifiers' quorums sign it: four keys. [Its delegate](https://etherscan.io/address/0xb60842e9dabcd1c52e354ac30e82a97661cb7e89), a Safe that needs 2 of 3 owners, may replace them.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt), test keys in the verifiers' place mint 4 obeatUSD, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The adapter then checks the sender it has on file for that chain and mints at MintBurnOFTAdapter.sol line 111.

Routes and the fewest keys each needs (routes): HyperEVM, three required verifiers, 0x373a6e5c (1 signer), 0x589dedbd (2), 0xa4fe5a5b (1): four keys. Who can change it: 0xb60842e9, a Safe that needs 2 of 3 owners; two of its owners have sent transactions (nonces 1269 and 1), so two keys switch the verifiers first (switch; refused from another account).

Peers: HyperEVM's peer is an adapter of obeatUSD (0x94bf32bd7de56e80778530919292beff503ec9e6) that holds none of it (peers-read-7590).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 13,682 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() at block 26,740,000: 0xb60842e9dabcd1c52e354ac30e82a97661cb7e89
- Sourcify for 0x55b40c5ebc53c4b03a7cba602c6ceed3fc2349c6: verified, name MidasLzMintBurnOFTAdapter
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Every mainnet LayerZero v2 chain id in LayerZero's list read for a peer at block 26,740,000 (routes): only HyperEVM.
- Fewest keys: 4; the switch: two keys of the Safe (2 of 3), fewer than the route needs.
- Runs: HyperEVM (run). Not run: a pause by the team.
- Where forged obeatUSD can go: its peer adapter on HyperEVM holds none of it (peers-read-7590).

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7590): every open route read; the front gives the fewest forged keys by either path, the weakest route or switching the verifiers first (#7194), and where forged tokens can go.
