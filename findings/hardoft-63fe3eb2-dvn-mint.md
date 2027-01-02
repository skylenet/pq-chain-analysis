---
id: hardoft-63fe3eb2-dvn-mint
format: 2
title: "Forged bridge messages mint HARD without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c"
  name: "HardOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xab1fcd3bd158efd40efc07cbeeb5220445862380"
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
  source: "0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c"
  fn: "symbol()(string)"
  is: "HARD"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c"
  fn: "totalSupply()(uint256)"
  is: 309000000
  says: "the supply here is 309 HARD"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x0000000000000000000000000f1e2c34f688d68af730cbd0b79bb4b5519e00e0"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000063fe3eb27e98da740ee24ab5cc1a17ebd20fec1c0000000000000000000000000000000000000000000000000000000000007596"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from BNB Chain counts with two required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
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
  args: ["0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c"]
  is: "0xab1fcd3bd158efd40efc07cbeeb5220445862380"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f9000000000000000000000000063fe3eb27e98da740ee24ab5cc1a17ebd20fec1c000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0xab1fcd3bd158efd40efc07cbeeb5220445862380"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f9000000000000000000000000063fe3eb27e98da740ee24ab5cc1a17ebd20fec1c000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-key"
  code: "0xab1fcd3bd158efd40efc07cbeeb5220445862380"
  is: "empty"
  says: "that account is a plain key"
  for: [notes]
- id: "delegate-sent"
  nonce: "0xab1fcd3bd158efd40efc07cbeeb5220445862380"
  min: 8
  says: "transactions it has sent"
  for: [notes]
- id: "owner"
  call: "0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c"
  fn: "owner()(address)"
  is: "0xab1fcd3bd158efd40efc07cbeeb5220445862380"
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
- id: "peers-read"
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
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: four routes each need three keys (0x589dedbd 2, 0xa59ba433 1); one plain key, the delegate 0xab1fcd3b (nonce 8), can switch the verifiers first; the Kava adapter holds 1,032.817113 HARD and pays it on a message from the Ethereum token (the full escrow passes; one unit more, another sender and another caller are refused); the BNB Chain and Tron peers burn and mint and the Solana store is Native with an empty escrow; under $1 million, value.basis held. MEDIUM holds."
  claims: "5185fe9a94cf53d5e3f2ea3db601cafaad5c889b6a275ae898d73122e648e1e9"
related: []
---

## What happens

HARD is a LayerZero token minted on a message from BNB Chain, Solana, Kava or Tron. Each route needs three forged verifier keys, or one forged key of the delegate, which can switch the verifiers first. Sent home to Kava, forged HARD releases the 1,032.82 HARD locked there.

## Evidence

- [Its code](https://etherscan.io/address/0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0xab1fcd3bd158efd40efc07cbeeb5220445862380) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once two verifiers' quorums sign it: three keys.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt), test keys in the verifiers' place mint 309 HARD, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Routes and the fewest keys each needs (routes): BNB Chain, Solana, Kava and Tron, two required verifiers each, 0x589dedbd (2 signers) and 0xa59ba433 (1): three keys. Who can change it: 0xab1fcd3b, a plain key that has sent 8 transactions, sets the verifiers (switch; refused from another account) and is the owner.

Where forged HARD can go: its adapter on Kava locks 1,032.817113 HARD and accepts this token as its Ethereum peer; a message from here pays it out (home-release). Its owner on Kava is 0x39c51795. The BNB Chain and Tron peers burn and mint; Solana's store is Native with an empty escrow (peers-read).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 13,580 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xab1fcd3bd158efd40efc07cbeeb5220445862380
- Sourcify for 0x63fe3eb27e98da740ee24ab5cc1a17ebd20fec1c: verified, name HardOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Every mainnet LayerZero v2 chain id in LayerZero's list read for a peer at block 26,740,000 (routes): BNB Chain, Solana, Kava and Tron.
- Fewest keys: 3 on each route; the switch: one key, fewer than any route needs.
- Runs: BNB Chain (run). Not run: a pause by the team.
- Where forged HARD can go: its adapter on Kava (0xadc565c6bc2dcc268abdd4408ac156e0d00fcb62) locks 1,032.817113 HARD and pays it on a message from here (home-release).
- What it is worth: no market price was found for HARD, so nothing shows it above $1 million; `value.basis` stays `held` and `value.usd` leaves it out, because our price list has no feed for it.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7590): every open route read; the front gives the fewest forged keys by either path, the weakest route or switching the verifiers first (#7194), and where forged tokens can go.
