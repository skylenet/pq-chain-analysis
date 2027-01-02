---
id: zgeth-oft-b6a3ad99-dvn-mint
format: 2
title: "Forged bridge messages mint TASSHUB without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c"
  name: "ZGETH_OFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x104755b3bdc96cc79c685c54b267355b1bc73b8b"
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
  source: "0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c"
  file: "ZGETH_OFT.sol"
  line: 3296
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c"
  fn: "symbol()(string)"
  is: "TASSHUB"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c"
  fn: "totalSupply()(uint256)"
  is: 4696022970000000000000
  says: "the supply here is 4,696 TASSHUB"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0x7c7c8bd6e43653d64fd840163cd7c93569e7e795b266c1813163fc60025d9f98"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c", 30168]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from Solana counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000b6a3ad997d597e30eab9aeade4fb5ec8be44919c00000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Solana counts with one required verifier, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c"]
  is: "0x104755b3bdc96cc79c685c54b267355b1bc73b8b"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000b6a3ad997d597e30eab9aeade4fb5ec8be44919c000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x104755b3bdc96cc79c685c54b267355b1bc73b8b"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000b6a3ad997d597e30eab9aeade4fb5ec8be44919c000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0x104755b3bdc96cc79c685c54b267355b1bc73b8b"
  is: "delegation"
  target: "0x63c0c19a282a1b52b07dd5a65b58948a07dae32b"
  says: "that account is a key with an EIP-7702 delegation"
  for: [notes]
- id: "delegate-sent"
  nonce: "0x104755b3bdc96cc79c685c54b267355b1bc73b8b"
  min: 11
  says: "transactions it has sent"
  for: [notes]
- id: "owner"
  call: "0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c"
  fn: "owner()(address)"
  is: "0x104755b3bdc96cc79c685c54b267355b1bc73b8b"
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
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: the Solana route needs two keys (0x589dedbd 2); one key, the delegate 0x104755b3 with an EIP-7702 delegation (nonce 11), can switch the verifiers first; its Solana store holds 4,696.02297 TASSHUB in its token account and its peer account carries this token; no market price found, value.basis held. MEDIUM holds."
  claims: "e07c3d75df35db59903c11c6db894ab7d6ed6fb5510cc8fdf27ff3fc8c9b7211"
related: []
---

## What happens

TASSHUB is a LayerZero token minted on a message from Solana. Its route needs two forged verifier keys, or one forged key of the delegate (a key with an EIP-7702 delegation), which can switch the verifiers first. Sent home to Solana, forged TASSHUB releases the 4,696 TASSHUB locked there.

## Evidence

- [Its code](https://etherscan.io/address/0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c#code) mints whatever amount a delivered message states.
- [A key with a delegation](https://etherscan.io/address/0x104755b3bdc96cc79c685c54b267355b1bc73b8b) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Solana through once one verifier's quorum signs it: two keys.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt), test keys in the verifiers' place mint 4,696 TASSHUB, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at ZGETH_OFT.sol line 3296.

Routes and the fewest keys each needs (routes): Solana, one required verifier, 0x589dedbd (2 signers): two keys. Who can change it: 0x104755b3, a key with an EIP-7702 delegation that has sent 11 transactions, sets the verifiers (switch; refused from another account) and is the owner.

Where forged TASSHUB can go: its store on Solana (9NwhpmcGBHB4noXV3h3veEBfiLGDcQh2hsqzrhJpfQwZ) holds 4,696.02297 TASSHUB in its token account DCcyPiWdkYc6TXx4WJc5Vk3DLB51AzNo3LcmbyeeqyeV, and its peer account Wrnfu8wYZpD9rGytcif1w6L8j24kZ88rVTfwrwVDWwL carries this token; the store's byte 8 is 1 (adapter) (home-solana). Its program XS1q1Wgwfvu4RohwXHrCFJ3JsR2jYH9WZPp8e8nytbB is a different OFT program (179-byte store), and its programdata account was not found.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 11,930 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x104755b3bdc96cc79c685c54b267355b1bc73b8b
- Sourcify for 0xb6a3ad997d597e30eab9aeade4fb5ec8be44919c: verified, name ZGETH_OFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Every mainnet LayerZero v2 chain id in LayerZero's list read for a peer at block 26,740,000 (routes): only Solana.
- Fewest keys: 2; the switch: one key, fewer than the route needs.
- Runs: Solana (run). Not run: a pause by the team.
- Where forged TASSHUB can go: its Solana store holds 4,696.02297 TASSHUB and its peer account carries this token (home-solana).
- What it is worth: no market price was found for TASSHUB, so nothing shows it above $1 million; `value.basis` stays `held` and `value.usd` leaves it out.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7590): every open route read; the front gives the fewest forged keys by either path, the weakest route or switching the verifiers first (#7194), and where forged tokens can go.
