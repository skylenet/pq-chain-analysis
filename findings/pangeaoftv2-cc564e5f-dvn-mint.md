---
id: pangeaoftv2-cc564e5f-dvn-mint
format: 2
title: "Forged bridge messages mint PCAT without backing"
status: confirmed
severity: HIGH
justification: "Forged verifier keys mint at will and dilute holders; the launch factory pinned the verifiers for good."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  name: "PangeaOFTV2"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xcc564e5fea6c021e3168fc3342de9cda570566ea#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xc431646569613dc8b7339a5b438d0e0307ba7242"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Move holders to a token whose verifiers can switch to post-quantum ones; this token's routes are pinned for good."
evidence_level: executed
checks:
- id: "mint"
  source: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  file: "lib/layerzero/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  fn: "symbol()(string)"
  is: "PCAT"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  fn: "totalSupply()(uint256)"
  is: 985994784795778928
  says: "the supply here is 985,994,784 PCAT"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x000000000000000000000000cc564e5fea6c021e3168fc3342de9cda570566ea"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xcc564e5fea6c021e3168fc3342de9cda570566ea", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000cc564e5fea6c021e3168fc3342de9cda570566ea0000000000000000000000000000000000000000000000000000000000007596"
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
  args: ["0xcc564e5fea6c021e3168fc3342de9cda570566ea"]
  is: "0x42cbf0f8a66b04e9537b58e9f5921abf610fbb8a"
  says: "the endpoint lets the launch factory, its delegate, set the verifiers"
  for: [justification, notes]
- id: "factory-pins"
  source: "0x42cbf0f8a66b04e9537b58e9f5921abf610fbb8a"
  file: "src/v2/LaunchFactoryBaseV2.sol"
  lines: [110, 116]
  has: "LaunchOwner has no way to change the delegate"
  says: "the factory's source says it pins each route at launch and the LaunchOwner cannot change the delegate"
  for: [justification, action, notes]
- id: "owner"
  call: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  fn: "owner()(address)"
  is: "0xc431646569613dc8b7339a5b438d0e0307ba7242"
  says: "the token's owner is its LaunchOwner contract"
  for: [justification, notes]
- id: "owner-no-delegate"
  bytecode: "0xc431646569613dc8b7339a5b438d0e0307ba7242"
  has: "ca5eb5e1"
  absent: true
  says: "the LaunchOwner's code has no setDelegate selector, so it cannot name another delegate"
  for: [justification, notes]
- id: "owner-sealed"
  call: "0xc431646569613dc8b7339a5b438d0e0307ba7242"
  fn: "sealed_()(bool)"
  is: true
  says: "its peers are sealed"
  for: [notes]
- id: "local-supply"
  call: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  fn: "localSupply()(uint256)"
  is: 1000752218833335000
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
  call: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0xc8ed6bd52c86417a0ed56ec636e4deaba7a06eab9860ed6740282b3286f7e486"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "library-30168"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xcc564e5fea6c021e3168fc3342de9cda570566ea", 30168]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Solana counts"
  for: [evidence-2, notes]
- id: "verifiers-30168"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000cc564e5fea6c021e3168fc3342de9cda570566ea00000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Solana counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "peer-30184"
  call: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x000000000000000000000000cc564e5fea6c021e3168fc3342de9cda570566ea"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "library-30184"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xcc564e5fea6c021e3168fc3342de9cda570566ea", 30184]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Base counts"
  for: [evidence-2, notes]
- id: "verifiers-30184"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000cc564e5fea6c021e3168fc3342de9cda570566ea00000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Base counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "peer-30416"
  call: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  fn: "peers(uint32)(bytes32)"
  args: [30416]
  is: "0x000000000000000000000000cc564e5fea6c021e3168fc3342de9cda570566ea"
  says: "a sender is set for Robinhood Chain, so its messages are accepted"
  for: [what, notes]
- id: "library-30416"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xcc564e5fea6c021e3168fc3342de9cda570566ea", 30416]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Robinhood Chain counts"
  for: [evidence-2, notes]
- id: "verifiers-30416"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000cc564e5fea6c021e3168fc3342de9cda570566ea00000000000000000000000000000000000000000000000000000000000076d0"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Robinhood Chain counts with 0 required verifiers, and two of 3 optional"
  for: [what, evidence-2, justification]
- id: "self-token"
  call: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
  fn: "token()(address)"
  is: "0xcc564e5fea6c021e3168fc3342de9cda570566ea"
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
  note: "tools/verify_card.py, another model, from --prepare: Every fact and check re-ran at block 26,740,000: the four routes need two keys each (0x5fa03555 with 0xa4fe5a5b or 0xa59ba433), the launch factory pins the routes and the LaunchOwner has no setDelegate and is sealed; Solana's peer is a Native OFT store that mints on receive, tvl_ld 0, its escrow holds 21,945.807811 PCAT of fees only; the EVM peers burn and mint; no peer locks originals, so HIGH holds."
  claims: "d25e2c5c3eb45f4d0f20b925c7cd87cda5008713c1796b351d55048f5910b61e"
related: []
---

## What happens

PCAT is a LayerZero launch token: it mints on a message from BNB Chain, Solana, Base or Robinhood Chain. Two forged keys, one each from two single-signer verifiers, mint PCAT at will; nobody can change the verifiers.

## Evidence

- [Its code](https://etherscan.io/address/0xcc564e5fea6c021e3168fc3342de9cda570566ea#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) accepts a message from any of its four peers once two verifiers sign it; the two cheapest need one signature each.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/51ce13dabeb068f3d6ae1bfcb594fafc5319259e/message-minters-below-45/run-1.txt), test keys in the verifiers' place mint 985,994,784 PCAT; [Solana's store](https://github.com/skylenet/pq-chain-analysis/blob/c25bc4241b8f6b9b19e513660b48da436167dea0/minter-homes/solana-pangea-45/README.md) is Native and mints on receive, so no peer locks originals.

## Reviewer notes

### Mechanism

The receive library passes a message once its verifiers sign; the token checks its sender and mints at OFT.sol:85.

Peers: BNB Chain, Solana, Base, Robinhood Chain; 0 required, 2 optional each. Verifiers: 0x38027580 (2), 0x589dedbd (2), 0x5fa03555 (1), 0xa4fe5a5b (1), 0xa59ba433 (1); two keys suffice (0x5fa03555 with 0xa4fe5a5b or 0xa59ba433). Nobody can change them: the delegate factory 0x42cbf0f8 pins each route; the owner LaunchOwner 0xc4316465 has no setDelegate and is sealed.

Every peer burns and mints: the BNB Chain, Base and Robinhood peers are OFT tokens (token() is the peer itself, balance 0) and Solana's is a Native store that mints on receive; its escrow holds 21,945.807811 PCAT of fees only and tvl_ld is 0 ([record](https://github.com/skylenet/pq-chain-analysis/blob/c25bc4241b8f6b9b19e513660b48da436167dea0/minter-homes/solana-pangea-45/README.md)). None locks originals, so a forged mint creates new units and dilutes holders.

Rating: HIGH. Nobody can change the verifiers; a forged message mints PCAT to one account, and holders' tokens stay forgeable in a contract that cannot change. The token holds nothing and value.usd stays 0. The only fix is a new token holders move to. The verifiers' own admins are outside the token's administration, which is no fix.

### Checks

- eth_getCode at block 26,740,000: 13,095 bytes; not a proxy (EIP-1967, EIP-1822, beacon, ZeppelinOS slots empty; no DELEGATECALL)
- owner() at block 26,740,000: 0xc431646569613dc8b7339a5b438d0e0307ba7242
- Sourcify for 0xcc564e5fea6c021e3168fc3342de9cda570566ea: verified, name PangeaOFTV2
- All four routes at block 26,740,000: 0 required, 2 optional (2, 2, 1, 1, 1 on the first three; 2, 1, 1 on Robinhood Chain); two keys each; the run uses BNB Chain.
- Peers on the other chains: all burn and mint or mint on receive; Solana's store is Native, tvl_ld 0, escrow 21,945.807811 PCAT of fees only (record: home).
- Refused in the run: one verifier missing.

### History

- 2027-01-02: scaffolded at block 26740000; found in #6611's list of minters on a message from another chain (#209).
- 2027-01-02: front corrected (#7194): two keys on every route, one each from two single-signer verifiers.
- 2027-01-02: confirmed by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb (#7638): every route read; Solana's peer is Native, mints on receive; HIGH stands.
