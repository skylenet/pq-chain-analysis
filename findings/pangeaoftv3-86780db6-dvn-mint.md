---
id: pangeaoftv3-86780db6-dvn-mint
format: 2
title: "Forged bridge messages mint GTAR without backing"
status: confirmed
severity: HIGH
justification: "Forged verifier keys mint at will and dilute holders; the launch factory pinned the verifiers for good."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  name: "PangeaOFTV3"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x86780db695dfa929a9e15780460dbaa94e6746ea#code
  proxy_of:
  copies: 1
  family:
  upgradeable:
  admin: "0x9db65077a66acd79c0c2d17a6711b5017086a4f0"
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
  source: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  file: "lib/layerzero/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  fn: "symbol()(string)"
  is: "GTAR"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  fn: "totalSupply()(uint256)"
  is: 1133697648363043724
  says: "the supply here is 1,133,697,648 GTAR"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x00000000000000000000000086780db695dfa929a9e15780460dbaa94e6746ea"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x86780db695dfa929a9e15780460dbaa94e6746ea", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000086780db695dfa929a9e15780460dbaa94e6746ea0000000000000000000000000000000000000000000000000000000000007596"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000006a9f3126c0ea3eeb9cbe53205175c9673da6565f000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from BNB Chain counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "peer-30168"
  call: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0x2bc44bd2f1582e9170a55253759a1e3488b2c6f7ad829cf879ebc89e3c8d652f"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "library-30168"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x86780db695dfa929a9e15780460dbaa94e6746ea", 30168]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Solana counts"
  for: [evidence-2, notes]
- id: "verifiers-30168"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000086780db695dfa929a9e15780460dbaa94e6746ea00000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000006a9f3126c0ea3eeb9cbe53205175c9673da6565f000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Solana counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "peer-30184"
  call: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x00000000000000000000000086780db695dfa929a9e15780460dbaa94e6746ea"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "library-30184"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x86780db695dfa929a9e15780460dbaa94e6746ea", 30184]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Base counts"
  for: [evidence-2, notes]
- id: "verifiers-30184"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000086780db695dfa929a9e15780460dbaa94e6746ea00000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000006a9f3126c0ea3eeb9cbe53205175c9673da6565f000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Base counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "peer-30416"
  call: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  fn: "peers(uint32)(bytes32)"
  args: [30416]
  is: "0x00000000000000000000000086780db695dfa929a9e15780460dbaa94e6746ea"
  says: "a sender is set for Robinhood Chain, so its messages are accepted"
  for: [what, notes]
- id: "library-30416"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x86780db695dfa929a9e15780460dbaa94e6746ea", 30416]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Robinhood Chain counts"
  for: [evidence-2, notes]
- id: "verifiers-30416"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000086780db695dfa929a9e15780460dbaa94e6746ea00000000000000000000000000000000000000000000000000000000000076d0"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000006a9f3126c0ea3eeb9cbe53205175c9673da6565f000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Robinhood Chain counts with 0 required verifiers, and two of 3 optional"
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
- id: "quorum-6a9f3126"
  call: "0x6a9f3126c0ea3eeb9cbe53205175c9673da6565f"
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
  args: ["0x86780db695dfa929a9e15780460dbaa94e6746ea"]
  is: "0x228cf77d91f7edd0c69538336196ca0acacca30e"
  says: "the endpoint lets the launch factory, its delegate, set the verifiers"
  for: [justification, notes]
- id: "factory-pins"
  source: "0x228cf77d91f7edd0c69538336196ca0acacca30e"
  file: "src/v3/LaunchFactoryBaseV3.sol"
  lines: [145, 151]
  has: "LaunchOwner has no way to change the delegate"
  says: "the factory's source says it pins each route at launch and the LaunchOwner cannot change the delegate"
  for: [justification, action, notes]
- id: "owner"
  call: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  fn: "owner()(address)"
  is: "0x9db65077a66acd79c0c2d17a6711b5017086a4f0"
  says: "the token's owner is its LaunchOwner contract"
  for: [justification, notes]
- id: "owner-no-delegate"
  bytecode: "0x9db65077a66acd79c0c2d17a6711b5017086a4f0"
  has: "ca5eb5e1"
  absent: true
  says: "the LaunchOwner's code has no setDelegate selector, so it cannot name another delegate"
  for: [justification, notes]
- id: "owner-sealed"
  call: "0x9db65077a66acd79c0c2d17a6711b5017086a4f0"
  fn: "sealed_()(bool)"
  is: true
  says: "its peers are sealed"
  for: [notes]
- id: "local-supply"
  call: "0x86780db695dfa929a9e15780460dbaa94e6746ea"
  fn: "localSupply()(uint256)"
  is: 907021101314791000
  says: "the balances on Ethereum add up to this; totalSupply() is the figure the platform reports"
  for: [evidence-3, notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/9dc0683dc4fb79480f1d1c53f148d1fcb929926a/message-minters-below-39/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/9dc0683dc4fb79480f1d1c53f148d1fcb929926a/message-minters-below-39/MintersBelow39.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: peers-read
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/f948e2129f5e886e687f8deb79f6d09e4697c959/minter-routes-7594/peers.md"
  says: "on every EVM peer token() is the peer itself; its own balance is not an escrow; the Solana peer is read"
  for: [notes]
- id: "solana-peer"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/f948e2129f5e886e687f8deb79f6d09e4697c959/minter-routes-7594/peers.md"
  says: "the Solana peer is a Native OFT store that mints on receive and holds no originals"
  for: [what, justification, notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/f948e2129f5e886e687f8deb79f6d09e4697c959/minter-routes-7594/routes.txt"
  says: "every route at block 26,740,000: its peer, verifier set, quorum keys and minimum keys"
  for: [what, justification, notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d635-567e-72b0-bff3-9537c2a832c6, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Four routes each need two keys (0 required, 2 optional: 2 of 5 with quorums 2, 2, 1, 1, 1; 2 of 3 on Robinhood Chain); the factory pins the routes, the LaunchOwner is sealed, the Solana peer mints."
  claims: "8fa782ae78bf8fe05e20aa46e6a49eb775284fca135553456827cbf8c9d0190c"
related: []
---

## What happens

GTAR is a LayerZero launch token: it mints GTAR when a message from BNB Chain, Base, Solana or Robinhood Chain says so. Two forged keys, one each from two single-signer verifiers on any route, mint GTAR at will; nobody can change the verifiers.

## Evidence

- [Its code](https://etherscan.io/address/0x86780db695dfa929a9e15780460dbaa94e6746ea#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from any route through once two of its optional verifiers approve; the two cheapest need one signature each.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/9dc0683dc4fb79480f1d1c53f148d1fcb929926a/message-minters-below-39/run-1.txt), test keys in the verifiers' place mint 1,133,697,648 GTAR; the balances on Ethereum add up to 907,021,101.

## Reviewer notes

### Mechanism

The endpoint delivers a message once the receive library has the approvals asked for; the token checks its sender and mints at OFT.sol:85.

Peers: BNB Chain, Base, Solana and Robinhood Chain. Each route takes 0 required, 2 optional: 2 of 5 on the first three, 2 of 3 on Robinhood Chain. Verifiers: 0x38027580 (2), 0x589dedbd (2), 0x6a9f3126 (1), 0xa4fe5a5b (1), 0xa59ba433 (1). Two keys suffice: 0x6a9f3126 with 0xa4fe5a5b or 0xa59ba433 (0xa59ba433 on Robinhood Chain). Who can change them: nobody. The delegate, launch factory 0x228cf77d, pins each route at launch and cannot change one afterwards; the owner, LaunchOwner 0x9db65077a66acd79c0c2d17a6711b5017086a4f0, has no setDelegate and is sealed.

The BNB, Base and Robinhood Chain peers are the token itself and burn and mint; its own address holds a plain balance, not an escrow. The Solana peer is a Native OFT store that mints on receive ([record](https://github.com/skylenet/pq-chain-analysis/blob/f948e2129f5e886e687f8deb79f6d09e4697c959/minter-routes-7594/peers.md)). None locks originals, so a forged mint dilutes holders.

Rating: HIGH. Nobody can change the verifiers; a forged message mints GTAR to one account, and holders' tokens stay forgeable in a contract that cannot change. The token holds nothing; value.usd stays 0. The only fix is a new token holders move to. The verifiers' own admins are outside the token's administration, which is no fix.

### Checks

- eth_getCode at block 26,740,000: 14,448 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() at block 26,740,000: 0x9db65077a66acd79c0c2d17a6711b5017086a4f0
- Sourcify for 0x86780db695dfa929a9e15780460dbaa94e6746ea: verified, name PangeaOFTV3
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0; `value.usd` is what the contract itself holds. The run minted the supply the platform reports; what the tokens would sell for was not measured.
- All four routes at block 26,740,000: 0 required, 2 optional (2, 2, 1, 1, 1 keys on the first three; 2, 1, 1 on Robinhood Chain); two keys each.
- Peers on other chains: the BNB, Base and Robinhood Chain peers are the token itself and burn and mint; its own balance is not an escrow; the Solana peer is a Native OFT store that mints.
- Refused in the run: the same message with one verifier missing. Not run: a pause by the team.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: front corrected for the census's front rule (#7194): two keys on every route, one each from two single-signer verifiers; nobody can change the verifiers.
- 2027-01-02: peers on other chains read for the home-lockbox rule (#7524): every peer burns and mints; none locks originals, so HIGH stands.
