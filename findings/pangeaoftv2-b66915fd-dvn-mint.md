---
id: pangeaoftv2-b66915fd-dvn-mint
format: 2
title: "Forged bridge messages mint the launch token ETH and redeem Solana's lockbox"
status: confirmed
severity: CRITICAL
justification: "Forged verifier keys mint ETH and redeem the 816,527,218 locked on Solana; the verifiers are pinned for good."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  name: "PangeaOFTV2"
  project: pangea
  label:
  code: verified
  code_url: https://etherscan.io/address/0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x979eb3621e3f3a5017047a8df1882b45d3d3884d"
value:
  usd: 0
  whose:
  basis: escrow
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Move holders to a token whose verifiers can switch to post-quantum ones; this token's routes and Solana's lockbox are pinned for good."
evidence_level: executed
checks:
- id: "mint"
  source: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  file: "lib/layerzero/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  fn: "symbol()(string)"
  is: "ETH"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  fn: "totalSupply()(uint256)"
  is: 1000000000000000000
  says: "the supply here is 1,000,000,000 ETH"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x00000000000000000000000010f94a2198bfd5c86badc85e23ad23be2f13a6ea"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000b66915fddb41e5c5164f708e6ec1d830e8ebf6ea0000000000000000000000000000000000000000000000000000000000007596"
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
  args: ["0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"]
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
  call: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  fn: "owner()(address)"
  is: "0x979eb3621e3f3a5017047a8df1882b45d3d3884d"
  says: "the token's owner is its LaunchOwner contract"
  for: [justification, notes]
- id: "owner-no-delegate"
  bytecode: "0x979eb3621e3f3a5017047a8df1882b45d3d3884d"
  has: "ca5eb5e1"
  absent: true
  says: "the LaunchOwner's code has no setDelegate selector, so it cannot name another delegate"
  for: [justification, notes]
- id: "owner-sealed"
  call: "0x979eb3621e3f3a5017047a8df1882b45d3d3884d"
  fn: "sealed_()(bool)"
  is: true
  says: "its peers are sealed"
  for: [notes]
- id: "local-supply"
  call: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  fn: "localSupply()(uint256)"
  is: 199843717223467000
  says: "the balances on Ethereum add up to this; totalSupply() is the figure the platform reports"
  for: [evidence-3, notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/3c732d235909ae8cc7404eae04f22b3fb2bd6a23/message-minters-below-41/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/3c732d235909ae8cc7404eae04f22b3fb2bd6a23/message-minters-below-41/MintersBelow41.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: peers-read
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/3c732d235909ae8cc7404eae04f22b3fb2bd6a23/message-minters-below-41/peers.md"
  says: "on every EVM peer token() is the peer itself with a balance of 0; the Solana peer is not read"
  for: [notes]
- id: "solana-peers"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ef4876ad565540ee819638d0e8c100d3de2d9b73/minter-homes/7619-solana-peers/README.md"
  says: "on Solana the peer is an Adapter store that locks the originals: a genuine return message releases them"
  for: [what, notes]
- id: "peer-solana"
  call: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0x18aee0b23160f14de7cc2532544119aa1f473abc5e53b3e15cf497d154d162aa"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "peer-base"
  call: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x0000000000000000000000003cfbe7258490361a0838c8d04ce9ff3f8335d6ea"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "peer-robinhood"
  call: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  fn: "peers(uint32)(bytes32)"
  args: [30416]
  is: "0x00000000000000000000000005c18b8bc6a3ce57d82b5d88e46a283ae32416ea"
  says: "a sender is set for Robinhood, so its messages are accepted"
  for: [what, notes]
- id: "verifiers-solana"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000b66915fddb41e5c5164f708e6ec1d830e8ebf6ea00000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Solana counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "verifiers-base"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000b66915fddb41e5c5164f708e6ec1d830e8ebf6ea00000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Base counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "verifiers-robinhood"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000b66915fddb41e5c5164f708e6ec1d830e8ebf6ea00000000000000000000000000000000000000000000000000000000000076d0"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Robinhood counts with 0 required verifiers, and two of 3 optional"
  for: [what, evidence-2, justification]
- id: "lockbox"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ef4876ad565540ee819638d0e8c100d3de2d9b73/minter-homes/7619-solana-peers/README.md"
  says: "the Solana adapter store locks the originals; a genuine return message releases them; nobody can pause the store or drop the peers"
  for: [what, evidence-3, justification, notes]
- id: "send"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ef4876ad565540ee819638d0e8c100d3de2d9b73/minter-homes/7619-solana-peers/README.md"
  says: "on Ethereum, the send passes for the amount that delivers the whole tvl_ld to Solana"
  for: [justification, notes]
- id: "project"
  source: "0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea"
  file: "src/ITokenParams.sol"
  line: 12
  has: "Pangea launch"
  says: "the verified source names Pangea as the launch platform"
  for: [project]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:01a2d5e2-622a-77ab-a89e-00083917df3d, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: All four routes need two keys and nobody can switch the verifiers; the Solana adapter locks 816,527,218 ETH that a return message releases, and nobody can pause or re-peer it."
  claims: "4b84492660e27a8c38b5a1d419a78f44bf4c440bb2aeea2d0e4539ebd6417aff"
related: []
---

## What happens

This contract is the LayerZero bridge of ETH: it mints ETH when a message from any of its four routes (BNB Chain, Solana, Base, Robinhood) says so. Each counts once two verifiers have signed it with ECDSA keys. A quantum attacker who recovers two keys mints ETH and redeems Solana's lockbox.

## Evidence

- [Its code](https://etherscan.io/address/0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from any of its four routes through once two verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/3c732d235909ae8cc7404eae04f22b3fb2bd6a23/message-minters-below-41/run-1.txt), test keys in the verifiers' place mint 1,000,000,000 ETH; [the Solana peer](https://github.com/skylenet/pq-chain-analysis/blob/ef4876ad565540ee819638d0e8c100d3de2d9b73/minter-homes/7619-solana-peers/README.md) locks 816,527,218 ETH that a return message releases.

## Reviewer notes

### Mechanism

The endpoint delivers a message once the receive library has the approvals asked for; the token checks its sender and mints at OFT.sol line 85.

Peers are set for 4 chains; the run uses BNB Chain. All four routes need two keys: two optional verifiers with quorum 1 (two of five on BNB Chain, Solana and Base; two of three on Robinhood), no required verifier. Who can change it: nobody. The delegate, launch factory 0xf7052a4e, pins each route at launch and cannot change one afterwards; the owner, LaunchOwner 0x979eb362, has no setDelegate and is sealed.

The Solana peer is an Adapter store, 2fMSxMBJMHpfp9SoQ1aZ6ktdQNugBsT1Kxhx7UHYR3qK, locking 816,527,218.228060 ETH; a genuine return message from Ethereum unlocks it (check lockbox). Nobody can pause the store or drop the peers: its admin is the launch splitter's AUTHORITY PDA, with no instruction that does either, its pauser and unpauser are none, and the OFT program has no upgrade authority.

Rating: CRITICAL. Forged verifier keys mint ETH and the units redeem the 816,527,218.228060 ETH the Solana adapter locks (census #7302); nobody can change the Ethereum verifiers or stop the release. value.usd is $0, basis escrow.

### Checks

- eth_getCode at block 26,740,000: 13,095 bytes
- no proxy: EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone; no DELEGATECALL or upgrade selector
- owner() at block 26,740,000: 0x979eb3621e3f3a5017047a8df1882b45d3d3884d
- Sourcify for 0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea: verified, name PangeaOFTV2
- value at block 26,740,000: $0; no feed prices the 816,527,218.228060 ETH escrow (value.usd $0, basis escrow); whose empty. The run minted the reported supply.
- Refused in the run: the same message with one verifier missing.
- Who could stop it: nobody: the admin is the splitter's AUTHORITY PDA; the splitter has no instruction that pauses or re-peers; pauser and unpauser are none; the OFT program has no upgrade authority.
- The outbound send to Solana passes, grossed up to deliver the whole tvl_ld (check send).
- Not run: the other routes and a pause by the team.
- Peers on other chains (record: check peers-read): on BNB Chain, Base and Robinhood token() is the peer itself with balance 0, so they burn and mint; the Solana peer (eid 30168, check lockbox) is an Adapter store that locks the originals, which a return message releases.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: peers on other chains read for the home-lockbox rule (#7524): no EVM peer escrows the token; the Solana peer is an Adapter store that locks originals (check lockbox).
- 2027-01-02: HIGH to CRITICAL: Solana's adapter store locks 816,527,218.228060 ETH that forged units sent home redeem; nobody on Solana can pause or re-peer (#7302, #7619).
