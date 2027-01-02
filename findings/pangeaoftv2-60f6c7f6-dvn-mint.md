---
id: pangeaoftv2-60f6c7f6-dvn-mint
format: 2
title: "Forged bridge messages mint TERMINAL and redeem Solana's locked originals"
status: confirmed
severity: CRITICAL
justification: "Forged verifier keys mint TERMINAL and redeem the 800,786,258 locked on Solana; the verifiers are pinned for good."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  name: "PangeaOFTV2"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x680c193bf0c05149fdf3301509aab6f5a08e128e"
value:
  usd: 0
  whose:
  basis: escrow
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Move holders to a token whose verifiers can switch to post-quantum ones; this token's routes are pinned for good."
evidence_level: executed
checks:
- id: "mint"
  source: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  file: "lib/layerzero/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  fn: "symbol()(string)"
  is: "TERMINAL"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  fn: "totalSupply()(uint256)"
  is: 1000000000000000000
  says: "the supply here is 1,000,000,000 TERMINAL"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x00000000000000000000000060f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000060f6c7f604cbdf8b416b8b20e263af9abbc026ea0000000000000000000000000000000000000000000000000000000000007596"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from BNB Chain counts with 0 required verifiers, and two of 5 optional"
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
- id: "quorum-5fa03555"
  call: "0x5fa03555f186e53a644405817e1beac894bd6562"
  fn: "quorum()(uint64)"
  is: 1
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
  args: ["0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"]
  is: "0xf7052a4e38e241bc66bfae6eb27d10b2a42cacb4"
  says: "the endpoint lets the launch factory, its delegate, set the verifiers"
  for: [justification, notes]
- id: "factory-pins"
  source: "0xf7052a4e38e241bc66bfae6eb27d10b2a42cacb4"
  file: "src/v2/LaunchFactoryBaseV2.sol"
  lines: [130, 136]
  has: "LaunchOwner has no way to change the delegate"
  says: "the factory's source says it pins each route at launch and the LaunchOwner cannot change the delegate"
  for: [justification, action, notes]
- id: "owner"
  call: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  fn: "owner()(address)"
  is: "0x680c193bf0c05149fdf3301509aab6f5a08e128e"
  says: "the token's owner is its LaunchOwner contract"
  for: [justification, notes]
- id: "owner-no-delegate"
  bytecode: "0x680c193bf0c05149fdf3301509aab6f5a08e128e"
  has: "ca5eb5e1"
  absent: true
  says: "the LaunchOwner's code has no setDelegate selector, so it cannot name another delegate"
  for: [justification, notes]
- id: "owner-sealed"
  call: "0x680c193bf0c05149fdf3301509aab6f5a08e128e"
  fn: "sealed_()(bool)"
  is: true
  says: "its peers are sealed"
  for: [notes]
- id: "local-supply"
  call: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  fn: "localSupply()(uint256)"
  is: 199879391945703000
  says: "the balances on Ethereum add up to this; totalSupply() is the figure the platform reports"
  for: [evidence-3, notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/51ce13dabeb068f3d6ae1bfcb594fafc5319259e/message-minters-below-45/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/51ce13dabeb068f3d6ae1bfcb594fafc5319259e/message-minters-below-45/MintersBelow45.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: peers-read
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/51ce13dabeb068f3d6ae1bfcb594fafc5319259e/message-minters-below-45/peers.md"
  says: "on every EVM peer token() is the peer itself with a balance of 0"
  for: [notes]
- id: "peer-30168"
  call: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0xe0e92fa900004da2bd02ff2c316dee41512e845a66e4f8df181d1f8dae058222"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "library-30168"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea", 30168]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Solana counts"
  for: [evidence-2, notes]
- id: "verifiers-30168"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000060f6c7f604cbdf8b416b8b20e263af9abbc026ea00000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Solana counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "peer-30184"
  call: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x00000000000000000000000060f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "library-30184"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea", 30184]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Base counts"
  for: [evidence-2, notes]
- id: "verifiers-30184"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000060f6c7f604cbdf8b416b8b20e263af9abbc026ea00000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Base counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "peer-30416"
  call: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  fn: "peers(uint32)(bytes32)"
  args: [30416]
  is: "0x00000000000000000000000060f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  says: "a sender is set for Robinhood Chain, so its messages are accepted"
  for: [what, notes]
- id: "library-30416"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea", 30416]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Robinhood Chain counts"
  for: [evidence-2, notes]
- id: "verifiers-30416"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000060f6c7f604cbdf8b416b8b20e263af9abbc026ea00000000000000000000000000000000000000000000000000000000000076d0"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Robinhood Chain counts with 0 required verifiers, and two of 3 optional"
  for: [what, evidence-2, justification]
- id: "self-token"
  call: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  fn: "token()(address)"
  is: "0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea"
  says: "the application is the token itself, so it mints rather than paying from an escrow"
  for: [what, notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/c25bc4241b8f6b9b19e513660b48da436167dea0/minter-homes/solana-pangea-45/README.md"
  says: "every route read at block 26,740,000: its peer, verifier set, quorum keys and the recorded peers"
  for: [what, notes]
- id: "home"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/c25bc4241b8f6b9b19e513660b48da436167dea0/minter-homes/solana-pangea-45/README.md"
  says: "Solana's store, its escrow, its peer configs, the launch record, and the splitter's open_bridge"
  for: [what, evidence-3, justification, notes]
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
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: the four routes need two keys each (0x5fa03555 with 0xa4fe5a5b or 0xa59ba433), the launch factory pins the routes and the LaunchOwner has no setDelegate and is sealed; Solana's adapter store locks 800,786,258.775693 TERMINAL (escrow 800,823,162.826122) that forged units sent home redeem; its admin is the launch splitter's AUTHORITY PDA, not a plain key, the splitter has no instruction to pause or re-peer a store, pauser and unpauser are none, and the OFT program has no upgrade authority; the splitter program's upgrade authority is a plain key and closing the route leaves holders stuck, so no fix can be counted on; the 30101 route is not open yet and open_bridge is open to any account; CRITICAL holds."
  claims: "016963d7c6e3671c922a8f0fd0a83f5b024c8c4422a226fa681f6fe7726a4507"
- who: "skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: the four routes need two keys each (0x5fa03555 with 0xa4fe5a5b or 0xa59ba433), the launch factory pins the routes and the LaunchOwner has no setDelegate and is sealed; Solana's adapter store locks 800,786,258.775693 TERMINAL (escrow 800,823,162.826122) that forged units sent home redeem; its admin is the launch splitter's AUTHORITY PDA, not a plain key, the splitter has no instruction to pause or re-peer a store, pauser and unpauser are none, and the OFT program has no upgrade authority; the splitter program's upgrade authority is a plain key and closing the route leaves holders stuck, so no fix can be counted on; the 30101 route is not open yet and open_bridge is open to any account; CRITICAL holds."
  claims: "6e1ba188e2ad7d06454bde08ef44d8a4bd452ffe2dac6fcb176ae8639f0b3e2f"
related: []
---

## What happens

TERMINAL is a LayerZero launch token: it mints on a message from BNB Chain, Solana, Base or Robinhood Chain. Two forged keys mint TERMINAL, and units sent home to Solana redeem the 800,786,258 TERMINAL locked there; nobody can change the verifiers.

## Evidence

- [Its code](https://etherscan.io/address/0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) accepts a message from any of its four peers once two verifiers sign it; the two cheapest need one signature each.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/51ce13dabeb068f3d6ae1bfcb594fafc5319259e/message-minters-below-45/run-1.txt), test keys in the verifiers' place mint 1,000,000,000 TERMINAL; [Solana's escrow](https://github.com/skylenet/pq-chain-analysis/blob/c25bc4241b8f6b9b19e513660b48da436167dea0/minter-homes/solana-pangea-45/README.md) holds 800,823,162.826122 TERMINAL, of which a message releases up to 800,786,258.775693.

## Reviewer notes

### Mechanism

The receive library passes a message once its verifiers sign; the token checks its sender and mints at OFT.sol:85.

Peers: BNB Chain, Solana, Base, Robinhood Chain; 0 required, 2 optional each. Verifiers: 0x38027580 (2), 0x589dedbd (2), 0x5fa03555 (1), 0xa4fe5a5b (1), 0xa59ba433 (1); two keys suffice (0x5fa03555 with 0xa4fe5a5b or 0xa59ba433). Nobody can change them: the delegate factory 0xf7052a4e pins each route; the owner LaunchOwner 0x680c193b has no setDelegate and is sealed.

The Solana peer is an Adapter store G8xZD8rYjikpik76SBU5S8axiaFxcBHmBe4QiRgyDf3P, locking 800,786,258.775693 TERMINAL (tvl_ld; escrow 800,823,162.826122); lz_receive releases up to tvl_ld ([record](https://github.com/skylenet/pq-chain-analysis/blob/c25bc4241b8f6b9b19e513660b48da436167dea0/minter-homes/solana-pangea-45/README.md)). Its 30101 route is not open yet; open_bridge is open to any account, sets the peer from the launch record (this token) and applies the route in force at launch (slot 456,666,963). Its admin is the launch splitter's AUTHORITY PDA 46orND2... (PDA(["authority"], Hb5uTpp...), bump 253), not a plain key: the splitter has no instruction to pause or re-peer a store, pauser and unpauser are none, and the OFT program is immutable. The splitter program's upgrade authority 848jBDi9... is a plain key; none has acted; closing the route leaves holders stuck: not a fix. Source not matched.

Rating: CRITICAL. Forged keys mint TERMINAL and redeem the 800,786,258 locked on Solana (#7302); nobody can change the Ethereum verifiers; closing the route is no fix. value.usd $0, basis escrow.

### Checks

- eth_getCode at block 26,740,000: 13,095 bytes; not a proxy (EIP-1967, EIP-1822, beacon, ZeppelinOS slots empty; no DELEGATECALL)
- owner() at block 26,740,000: 0x680c193bf0c05149fdf3301509aab6f5a08e128e
- Sourcify for 0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea: verified, name PangeaOFTV2
- All four routes at block 26,740,000: 0 required, 2 optional (2, 2, 1, 1, 1 on the first three; 2, 1, 1 on Robinhood Chain); two keys each; the run uses BNB Chain.
- What is at stake: 800,786,258.775693 TERMINAL in Solana's adapter escrow (tvl_ld; escrow 800,823,162.826122); no feed prices it, so value.usd is $0 (basis escrow).
- Solana (record: home): store G8xZD8rYjikpik76SBU5S8axiaFxcBHmBe4QiRgyDf3P, Adapter; admin the splitter's AUTHORITY PDA; paused false; pauser and unpauser none; program immutable; the launch record holds this token for 30101 and the peers on file for the rest.
- Refused in the run: one verifier missing.

### History

- 2027-01-02: scaffolded at block 26740000; found in #6611's list of minters on a message from another chain (#209).
- 2027-01-02: front corrected (#7194): two keys on every route, one each from two single-signer verifiers.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7638): Solana's adapter locks 800,786,258.775693 TERMINAL that forged units sent home redeem; HIGH to CRITICAL (step 3; #7302).
