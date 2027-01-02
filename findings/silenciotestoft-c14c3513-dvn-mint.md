---
id: silenciotestoft-c14c3513-dvn-mint
format: 2
title: "Forged bridge messages mint SLCT without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xc14c3513e0f1df5221a74fc831cbf474c950dcbe"
  name: "SilencioTestOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc14c3513e0f1df5221a74fc831cbf474c950dcbe#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x809e9fa94c4b39a2cb24691c9a69853fee4146bb"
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
  source: "0xc14c3513e0f1df5221a74fc831cbf474c950dcbe"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xc14c3513e0f1df5221a74fc831cbf474c950dcbe"
  fn: "symbol()(string)"
  is: "SLCT"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xc14c3513e0f1df5221a74fc831cbf474c950dcbe"
  fn: "totalSupply()(uint256)"
  is: 0
  says: "the supply here is 0 SLCT"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xc14c3513e0f1df5221a74fc831cbf474c950dcbe"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x000000000000000000000000cf426bc4fb42fe4f32e1cae104abaff3e739b558"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xc14c3513e0f1df5221a74fc831cbf474c950dcbe", 30184]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Base counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000c14c3513e0f1df5221a74fc831cbf474c950dcbe00000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Base counts with three required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-06559ee3"
  call: "0x06559ee34d85a88317bf0bfe307444116c631b67"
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
- id: "quorum-a4fe5a5b"
  call: "0xa4fe5a5b9a846458a70cd0748228aed3bf65c2cd"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0xc14c3513e0f1df5221a74fc831cbf474c950dcbe"]
  is: "0x809e9fa94c4b39a2cb24691c9a69853fee4146bb"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000c14c3513e0f1df5221a74fc831cbf474c950dcbe000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x809e9fa94c4b39a2cb24691c9a69853fee4146bb"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000c14c3513e0f1df5221a74fc831cbf474c950dcbe000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0x809e9fa94c4b39a2cb24691c9a69853fee4146bb"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "delegate-threshold"
  call: "0x809e9fa94c4b39a2cb24691c9a69853fee4146bb"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "it is a Safe that needs 3 of its 6 owners"
  for: [notes]
- id: "owner"
  call: "0xc14c3513e0f1df5221a74fc831cbf474c950dcbe"
  fn: "owner()(address)"
  is: "0x809e9fa94c4b39a2cb24691c9a69853fee4146bb"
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
- id: "peer-30168"
  call: "0xc14c3513e0f1df5221a74fc831cbf474c950dcbe"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0x2a21e7d124e289b17c60aa01e529b58749c885bbf92d369db6d3c032128699a0"
  says: "a sender is set for Solana, but the route is blocked"
  for: [what, notes]
- id: "library-30168"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xc14c3513e0f1df5221a74fc831cbf474c950dcbe", 30168]
  is: ["0x1ccbf0db9c192d969de57e25b3ff09a25bb1d862", false]
  says: "the route from Solana uses the BlockedMessageLib"
  for: [what, notes]
- id: "peer-30302"
  call: "0xc14c3513e0f1df5221a74fc831cbf474c950dcbe"
  fn: "peers(uint32)(bytes32)"
  args: [30302]
  is: "0x00000000000000000000000093621f4536ff0dc7455045c99d9c8cf5611b9a42"
  says: "a sender is set for peaq, so its messages are accepted"
  for: [what, notes]
- id: "library-30302"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xc14c3513e0f1df5221a74fc831cbf474c950dcbe", 30302]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from peaq counts"
  for: [evidence-2, notes]
- id: "verifiers-30302"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000c14c3513e0f1df5221a74fc831cbf474c950dcbe000000000000000000000000000000000000000000000000000000000000765e"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000300000000000000000000000006559ee34d85a88317bf0bfe307444116c631b67000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from peaq counts with three required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "safe-owners"
  call: "0x809e9fa94c4b39a2cb24691c9a69853fee4146bb"
  fn: "getOwners()(address[])"
  is: ["0xa729a97cb9f716242dac7c072ffc30100f8a3cb1", "0xd1fc4ee69888a521f647bf746269ab947ce1de6d", "0x1a155e027cdae85907efcb869f51d73cbe023f16", "0xc5942255077497f5c11356904c3c27038d00646e", "0x7f6f4252652c64aa0a14514565ea0c28c9b5b3bb", "0x042a46d89afde616fd7355295a9969b30adc658e"]
  says: "the Safe's owners"
  for: [what, notes]
- id: "owner-sent-7f6f"
  nonce: "0x7f6f4252652c64aa0a14514565ea0c28c9b5b3bb"
  min: 1
  says: "transactions this owner has sent"
  for: [what, notes]
- id: "owner-sent-042a"
  nonce: "0x042a46d89afde616fd7355295a9969b30adc658e"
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
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: Base and peaq each need four keys (0x06559ee3 1, 0x38027580 2, 0xa4fe5a5b 1) and the Solana route uses the BlockedMessageLib; the Safe 0x809e9fa9 needs 3 of 6 owners, two of whom have sent transactions (nonces 2 and 4), so three keys switch the verifiers first; the peaq adapter holds 10,000 SLCT and pays it on a message from the Ethereum token (full escrow passes; one unit more, another sender and another caller refused); the Base peer burns and mints and the Solana store is Native with an empty escrow; no market price found, value.basis held. MEDIUM holds."
  claims: "96550ee72f778562a89643a7df97ce42d94609a7f5a62b6f66594090c8446b23"
related: []
---

## What happens

SLCT is a LayerZero token minted from Base or peaq (its Solana route is blocked). Each open route needs four forged verifier keys, or three keys of the Safe that sets them (3 of 6 owners, two signed), which can switch them first. Sent home to peaq, forged SLCT releases the 10,000 locked there.

## Evidence

- [Its code](https://etherscan.io/address/0xc14c3513e0f1df5221a74fc831cbf474c950dcbe#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Base through once three verifiers' quorums sign it: four keys. [Its delegate](https://etherscan.io/address/0x809e9fa94c4b39a2cb24691c9a69853fee4146bb), a Safe that needs 3 of 6 owners, may replace them.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0c79b0de9a33f198afe117a4697afa4c3e8a4e1/message-minters-below-38/run-1.txt), test keys in the verifiers' place mint 1,000 SLCT, with no supply here before; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Routes and the fewest keys each needs (routes): Base and peaq, three required verifiers each, 0x06559ee3 (1 signer), 0x38027580 (2) and 0xa4fe5a5b (1): four keys. The Solana route is blocked: its receive library is the BlockedMessageLib 0x1ccbf0db9c192d969de57e25b3ff09a25bb1d862, whose verifier config call reverts (0x2657b6c3). Who can change it: 0x809e9fa9, a Safe that needs 3 of 6 owners; two of its owners have sent transactions (nonces 2 and 4), so three keys switch the verifiers first (switch; refused from another account).

Where forged SLCT can go: its adapter on peaq locks 10,000 SLCT and accepts this token as its Ethereum peer; a message from here pays it out (home-release). Its owner there is the same Safe 0x809e9fa9. The Base peer burns and mints; Solana's store is Native with an empty escrow (peers-read-7590).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,492 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x809e9fa94c4b39a2cb24691c9a69853fee4146bb
- Sourcify for 0xc14c3513e0f1df5221a74fc831cbf474c950dcbe: verified, name SilencioTestOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted 1,000 new tokens, the supply here being 0; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Every mainnet LayerZero v2 chain id in LayerZero's list read for a peer at block 26,740,000 (routes): Solana (blocked), Base and peaq.
- Fewest keys: 4 on each open route; the switch: three keys of the Safe (3 of 6), fewer than any route needs.
- Runs: Base (run). Not run: a pause by the team.
- Where forged SLCT can go: its adapter on peaq (0x93621f4536ff0dc7455045c99d9c8cf5611b9a42) locks 10,000 SLCT and pays it on a message from here (home-release).
- What it is worth: no market price was found for SLCT (the token names itself Silencio Test), so nothing shows it above $1 million; `value.basis` stays `held` and `value.usd` leaves it out.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7590): every open route read; the front gives the fewest forged keys by either path, the weakest route or switching the verifiers first (#7194), and where forged tokens can go.
