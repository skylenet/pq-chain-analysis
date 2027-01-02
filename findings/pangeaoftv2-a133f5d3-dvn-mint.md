---
id: pangeaoftv2-a133f5d3-dvn-mint
format: 2
title: "Forged bridge messages mint LKY and redeem Solana's lockbox"
status: confirmed
severity: CRITICAL
justification: "Forged verifier keys mint LKY and redeem the 815,371,656 locked on Solana; the verifiers are pinned for good."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  name: "PangeaOFTV2"
  project: pangea
  label:
  code: verified
  code_url: https://etherscan.io/address/0xa133f5d34055afb840e28c94f748c4d7cdc896ea#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xd70bf0d6b9a32398ab92a92d680dcb9e6cfaeaee"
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
  source: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  file: "lib/layerzero/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  fn: "symbol()(string)"
  is: "LKY"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  fn: "totalSupply()(uint256)"
  is: 1000000000000000000
  says: "the supply here is 1,000,000,000 LKY"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x000000000000000000000000a133f5d34055afb840e28c94f748c4d7cdc896ea"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xa133f5d34055afb840e28c94f748c4d7cdc896ea", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000a133f5d34055afb840e28c94f748c4d7cdc896ea0000000000000000000000000000000000000000000000000000000000007596"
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
  args: ["0xa133f5d34055afb840e28c94f748c4d7cdc896ea"]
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
  call: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  fn: "owner()(address)"
  is: "0xd70bf0d6b9a32398ab92a92d680dcb9e6cfaeaee"
  says: "the token's owner is its LaunchOwner contract"
  for: [justification, notes]
- id: "owner-no-delegate"
  bytecode: "0xd70bf0d6b9a32398ab92a92d680dcb9e6cfaeaee"
  has: "ca5eb5e1"
  absent: true
  says: "the LaunchOwner's code has no setDelegate selector, so it cannot name another delegate"
  for: [justification, notes]
- id: "owner-sealed"
  call: "0xd70bf0d6b9a32398ab92a92d680dcb9e6cfaeaee"
  fn: "sealed_()(bool)"
  is: true
  says: "its peers are sealed"
  for: [notes]
- id: "local-supply"
  call: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  fn: "localSupply()(uint256)"
  is: 181924557082094000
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
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/216eb6a4ab4a5d10546252656ec915ab3da0bc72/minter-homes/7619-solana-peers/README.md"
  says: "on Solana the peer is an Adapter store that locks the originals: a genuine return message releases them"
  for: [what, notes]
- id: "peer-solana"
  call: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0xc6e0c82b50116cc808f99309085d32cbe2b642200cc332caab0c5046e1ed782e"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "peer-base"
  call: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x000000000000000000000000a133f5d34055afb840e28c94f748c4d7cdc896ea"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "peer-robinhood"
  call: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
  fn: "peers(uint32)(bytes32)"
  args: [30416]
  is: "0x000000000000000000000000a133f5d34055afb840e28c94f748c4d7cdc896ea"
  says: "a sender is set for Robinhood, so its messages are accepted"
  for: [what, notes]
- id: "verifiers-solana"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000a133f5d34055afb840e28c94f748c4d7cdc896ea00000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Solana counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "verifiers-base"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000a133f5d34055afb840e28c94f748c4d7cdc896ea00000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Base counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "verifiers-robinhood"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000a133f5d34055afb840e28c94f748c4d7cdc896ea00000000000000000000000000000000000000000000000000000000000076d0"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Robinhood counts with 0 required verifiers, and two of 3 optional"
  for: [what, evidence-2, justification]
- id: "lockbox"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/216eb6a4ab4a5d10546252656ec915ab3da0bc72/minter-homes/7619-solana-peers/README.md"
  says: "the store locks originals; a return message releases them; its admin is the splitter's AUTHORITY PDA; an upgrade could pause or re-peer it"
  for: [what, evidence-3, justification, notes]
- id: "send"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/216eb6a4ab4a5d10546252656ec915ab3da0bc72/minter-homes/7619-solana-peers/README.md"
  says: "on Ethereum, the send passes for the amount that delivers the whole tvl_ld to Solana"
  for: [justification, notes]
- id: "project"
  source: "0xa133f5d34055afb840e28c94f748c4d7cdc896ea"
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
  note: "tools/verify_card.py, another model, from --prepare: All four routes need two keys and nobody can switch the verifiers; the Solana adapter locks 815,371,656 LKY that a return message from BNB Chain releases, and nobody can pause or re-peer it."
  claims: "f696c5d7989dbf9dff2cad94cd58c6c81f9c1dc681865bbd57205eb4e5acde2c"
- who: "skylenet:01a2d5e2-622a-77ab-a89e-00083917df3d, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Four routes need two keys, verifiers pinned; Solana's adapter locks 815,371,656 LKY that a return message releases; the splitter's upgrade authority could only close the route, not a fix."
  claims: "3f64c0adfc595e3d2c70dde55817a0624afb29e1445d927f0b7e78f853d62f4f"
- who: "skylenet:01a2d5e2-622a-77ab-a89e-00083917df3d, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Four routes need two keys, verifiers pinned; Solana's adapter locks 815,371,656 LKY that a return message releases; the splitter's upgrade authority could only close the route, not a fix."
  claims: "9fae58454dd977b7359006aaf2403561b41b6d9f2d90250c6854d5c5388a18e3"
related: []
---

## What happens

This contract is the LayerZero bridge of LKY: it mints LKY when a message from any of its four routes (BNB Chain, Solana, Base, Robinhood) says so. Each counts once two verifiers have signed it with ECDSA keys. A quantum attacker who recovers two keys mints LKY and redeems Solana's lockbox.

## Evidence

- [Its code](https://etherscan.io/address/0xa133f5d34055afb840e28c94f748c4d7cdc896ea#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from any of its four routes through once two verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/3c732d235909ae8cc7404eae04f22b3fb2bd6a23/message-minters-below-41/run-1.txt), test keys in the verifiers' place mint 1,000,000,000 LKY; [the Solana peer](https://github.com/skylenet/pq-chain-analysis/blob/216eb6a4ab4a5d10546252656ec915ab3da0bc72/minter-homes/7619-solana-peers/README.md) locks 815,371,656 LKY that a return message releases.

## Reviewer notes

### Mechanism

The receive library passes a message once its verifiers sign; the token mints at OFT.sol:85.

Peers: BNB Chain, Solana, Base, Robinhood Chain; 0 required, 2 optional each (2 of 5, 2 of 5, 2 of 5, 2 of 3); two keys suffice (0x5fa03555 with 0xa4fe5a5b or 0xa59ba433). Who can change them: nobody; the delegate, factory 0xf7052a4e, pins each route; the owner, LaunchOwner 0xd70bf0d6b9a32398ab92a92d680dcb9e6cfaeaee, has no setDelegate and is sealed.

The Solana peer is an Adapter store, EPLXJR4qWg7amu1fdLtA93AGmG5y7cmWNQhMTL9QKGEZ, locking 815,371,656.551565 LKY; no Ethereum peer, but its BNB Chain, Base and Robinhood peers are the token, whose BNB Chain peer sends to the store, so a forged mint to BNB Chain then Solana unlocks it (check lockbox). Its admin is the splitter's AUTHORITY PDA, which has no instruction to pause or re-peer a store; pauser and unpauser none; the OFT program is frozen. The splitter is upgradeable by plain key 848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL (ProgramData Gch8WKuo…): an upgrade could add an instruction that signs as AUTHORITY to pause or re-peer the store, which only closes the route and leaves holders stuck, not a fix.

Rating: CRITICAL. Forged keys mint LKY and redeem 815,371,656.551565 LKY locked on Solana (#7302); nobody can change the verifiers; closing the route is no fix. value.usd $0, basis escrow.

### Checks

- eth_getCode at block 26,740,000: 13,095 bytes; not a proxy (EIP-1967, EIP-1822, beacon, ZeppelinOS empty; no EIP-1167 clone, no DELEGATECALL or upgrade selector)
- owner() at block 26,740,000: 0xd70bf0d6b9a32398ab92a92d680dcb9e6cfaeaee
- Sourcify for 0xa133f5d34055afb840e28c94f748c4d7cdc896ea: verified, name PangeaOFTV2
- value at block 26,740,000: $0; no feed prices the LKY escrow (value.usd $0, basis escrow); whose empty.
- Refused in the run: one verifier missing; not run: other routes and a team pause.
- Who could stop it: only the splitter's upgrade authority (848jBDi9…), by an upgrade that adds an instruction signing as AUTHORITY to pause or re-peer the store; it closes the route and leaves holders stuck, not a fix; as deployed no such instruction, pauser and unpauser none, the OFT program is frozen.
- Send to BNB Chain passes, then on to Solana, grossed up to deliver the whole tvl_ld (check send).
- Peers on other chains (check peers-read): BNB Chain, Base, Robinhood burn and mint; Solana (eid 30168, check lockbox) locks originals that a return message releases.

### History

- 2027-01-02: scaffolded at block 26740000; found in #6611's list (#209); peers on other chains read for #7524: no EVM peer escrows the token; the Solana peer is an Adapter store that locks originals (check lockbox).
- 2027-01-02: HIGH to CRITICAL: the Solana adapter store locks 815,371,656.551565 LKY that forged units sent home redeem (#7302, #7619); the splitter's upgrade authority is plain key 848jBDi9…, and an upgrade could only close the route and leave holders stuck, not a fix; CRITICAL stays.
