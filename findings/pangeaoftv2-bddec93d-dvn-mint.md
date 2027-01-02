---
id: pangeaoftv2-bddec93d-dvn-mint
format: 2
title: "Forged bridge messages mint PANGR and redeem Solana's lockbox"
status: confirmed
severity: CRITICAL
justification: "Forged verifier keys mint PANGR and redeem the 802,326,081 locked on Solana; the verifiers are pinned for good."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  name: "PangeaOFTV2"
  project: pangea
  label:
  code: verified
  code_url: https://etherscan.io/address/0xbddec93dd338677c7e2dc06f8dc718320d5a96ea#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x01341cc3a546428b1909635814dd4ce6e803038c"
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
  source: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  file: "lib/layerzero/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  fn: "symbol()(string)"
  is: "PANGR"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  fn: "totalSupply()(uint256)"
  is: 1000000000000000000
  says: "the supply here is 1,000,000,000 PANGR"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x0000000000000000000000004fd82b484444938aa229afe905e4c1e34f7a46ea"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xbddec93dd338677c7e2dc06f8dc718320d5a96ea", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000bddec93dd338677c7e2dc06f8dc718320d5a96ea0000000000000000000000000000000000000000000000000000000000007596"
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
  args: ["0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"]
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
  call: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  fn: "owner()(address)"
  is: "0x01341cc3a546428b1909635814dd4ce6e803038c"
  says: "the token's owner is its LaunchOwner contract"
  for: [justification, notes]
- id: "owner-no-delegate"
  bytecode: "0x01341cc3a546428b1909635814dd4ce6e803038c"
  has: "ca5eb5e1"
  absent: true
  says: "the LaunchOwner's code has no setDelegate selector, so it cannot name another delegate"
  for: [justification, notes]
- id: "owner-sealed"
  call: "0x01341cc3a546428b1909635814dd4ce6e803038c"
  fn: "sealed_()(bool)"
  is: true
  says: "its peers are sealed"
  for: [notes]
- id: "local-supply"
  call: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  fn: "localSupply()(uint256)"
  is: 216162995761182000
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
  call: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0xb6d3e152b0e35148c526cf50a64f7608c46e01667654b66b8a99103a960cf77a"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "peer-base"
  call: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x0000000000000000000000000f8f0df78f8c1b792d2b956083c7951f1eb626ea"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "peer-robinhood"
  call: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
  fn: "peers(uint32)(bytes32)"
  args: [30416]
  is: "0x000000000000000000000000c8af2ab278b346082be3010d08e07b90aaf8e6ea"
  says: "a sender is set for Robinhood, so its messages are accepted"
  for: [what, notes]
- id: "verifiers-solana"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000bddec93dd338677c7e2dc06f8dc718320d5a96ea00000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Solana counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "verifiers-base"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000bddec93dd338677c7e2dc06f8dc718320d5a96ea00000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000005fa03555f186e53a644405817e1beac894bd6562000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Base counts with 0 required verifiers, and two of 5 optional"
  for: [what, evidence-2, justification]
- id: "verifiers-robinhood"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000bddec93dd338677c7e2dc06f8dc718320d5a96ea00000000000000000000000000000000000000000000000000000000000076d0"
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
  source: "0xbddec93dd338677c7e2dc06f8dc718320d5a96ea"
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
  note: "tools/verify_card.py, another model, from --prepare: All four routes need two keys and nobody can switch the verifiers; the Solana adapter locks 802,326,081 PANGR that a return message releases, and nobody can pause or re-peer it."
  claims: "f22634bd9783efe353134128c431a13eaf320a4ebc922f4e85d6e63c0145b27e"
related: []
---

## What happens

This contract is the LayerZero bridge of PANGR: it mints PANGR when a message from any of its four routes (BNB Chain, Solana, Base, Robinhood) says so. Each counts once two verifiers have signed it with ECDSA keys. A quantum attacker who recovers two keys mints PANGR and redeems Solana's lockbox.

## Evidence

- [Its code](https://etherscan.io/address/0xbddec93dd338677c7e2dc06f8dc718320d5a96ea#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from any of its four routes through once two verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/3c732d235909ae8cc7404eae04f22b3fb2bd6a23/message-minters-below-41/run-1.txt), test keys in the verifiers' place mint 1,000,000,000 PANGR; [the Solana peer](https://github.com/skylenet/pq-chain-analysis/blob/ef4876ad565540ee819638d0e8c100d3de2d9b73/minter-homes/7619-solana-peers/README.md) locks 802,326,081 PANGR that a return message releases.

## Reviewer notes

### Mechanism

The endpoint delivers a message once the receive library has the approvals asked for; the token checks its sender and mints at OFT.sol line 85.

Peers are set for 4 chains; the run uses BNB Chain. All four routes need two keys: two optional verifiers with quorum 1 (two of five on BNB Chain, Solana and Base; two of three on Robinhood), no required verifier. Who can change it: nobody. The delegate, launch factory 0xf7052a4e, pins each route at launch and cannot change one afterwards; the owner, LaunchOwner 0x01341cc3, has no setDelegate and is sealed.

The Solana peer is an Adapter store, DJgbA1y6UNo3dHQgpDVCyHoYJBF16rZ15nhBbHrqgXGd, locking 802,326,081.382629 PANGR; a genuine return message from Ethereum unlocks it (check lockbox). Nobody can pause the store or drop the peers: its admin is the launch splitter's AUTHORITY PDA, with no instruction that does either, its pauser and unpauser are none, and the OFT program has no upgrade authority.

Rating: CRITICAL. Forged verifier keys mint PANGR and the units redeem the 802,326,081.382629 PANGR the Solana adapter locks (census #7302); nobody can change the Ethereum verifiers or stop the release. value.usd is $0, basis escrow.

### Checks

- eth_getCode at block 26,740,000: 13,095 bytes
- no proxy: EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone; no DELEGATECALL or upgrade selector
- owner() at block 26,740,000: 0x01341cc3a546428b1909635814dd4ce6e803038c
- Sourcify for 0xbddec93dd338677c7e2dc06f8dc718320d5a96ea: verified, name PangeaOFTV2
- value at block 26,740,000: $0; no feed prices the 802,326,081.382629 PANGR escrow (value.usd $0, basis escrow); whose empty. The run minted the reported supply.
- Refused in the run: the same message with one verifier missing.
- Who could stop it: nobody: the admin is the splitter's AUTHORITY PDA; the splitter has no instruction that pauses or re-peers; pauser and unpauser are none; the OFT program has no upgrade authority.
- The outbound send to Solana passes, grossed up to deliver the whole tvl_ld (check send).
- Not run: the other routes and a pause by the team.
- Peers on other chains (record: check peers-read): on BNB Chain, Base and Robinhood token() is the peer itself with balance 0, so they burn and mint; the Solana peer (eid 30168, check lockbox) is an Adapter store that locks the originals, which a return message releases.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: peers on other chains read for the home-lockbox rule (#7524): no EVM peer escrows the token; the Solana peer is an Adapter store that locks originals (check lockbox).
- 2027-01-02: HIGH to CRITICAL: Solana's adapter store locks 802,326,081.382629 PANGR that forged units sent home redeem; nobody on Solana can pause or re-peer (#7302, #7619).
