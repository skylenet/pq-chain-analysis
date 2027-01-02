---
id: pharosoft-ed11b975-dvn-mint
format: 2
title: "Forged bridge messages mint PHTEST without backing"
status: confirmed
severity: HIGH
justification: "Forged verifier keys mint at will and dilute holders; the launch factory pinned the verifiers for good."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xed11b975352072379416d307ec26cb90917163b2"
  name: "PharosOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xed11b975352072379416d307ec26cb90917163b2#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x45d3b5731158b56966e6abcd19c681fe3ca28284"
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
  source: "0xed11b975352072379416d307ec26cb90917163b2"
  file: "node_modules/@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xed11b975352072379416d307ec26cb90917163b2"
  fn: "symbol()(string)"
  is: "PHTEST"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xed11b975352072379416d307ec26cb90917163b2"
  fn: "totalSupply()(uint256)"
  is: 999999191254830502544833679
  says: "the supply here is 999,999,191 PHTEST"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xed11b975352072379416d307ec26cb90917163b2"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x000000000000000000000000ed11b975352072379416d307ec26cb90917163b2"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xed11b975352072379416d307ec26cb90917163b2", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000ed11b975352072379416d307ec26cb90917163b20000000000000000000000000000000000000000000000000000000000007596"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from BNB Chain counts with 0 required verifiers, and two of 3 optional"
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
- id: "quorum-a59ba433"
  call: "0xa59ba433ac34d2927232918ef5b2eaafcf130ba5"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0xed11b975352072379416d307ec26cb90917163b2"]
  is: "0x50038b42018712da36ae2629a9f399675e1c035b"
  says: "the endpoint lets the launch factory, its delegate, set the verifiers"
  for: [justification, notes]
- id: "factory-pins"
  source: "0x50038b42018712da36ae2629a9f399675e1c035b"
  file: "src/PharosFactory.sol"
  lines: [37, 38]
  has: "After that this contract has no code that can touch the token's routes again."
  says: "the factory's source says it pins each route at launch and the PharosTokenOwner cannot change the delegate"
  for: [justification, action, notes]
- id: "owner"
  call: "0xed11b975352072379416d307ec26cb90917163b2"
  fn: "owner()(address)"
  is: "0x45d3b5731158b56966e6abcd19c681fe3ca28284"
  says: "the token's owner is its PharosTokenOwner contract"
  for: [justification, notes]
- id: "owner-no-delegate"
  bytecode: "0x45d3b5731158b56966e6abcd19c681fe3ca28284"
  has: "ca5eb5e1"
  absent: true
  says: "the PharosTokenOwner's code has no setDelegate selector, so it cannot name another delegate"
  for: [justification, notes]
- id: "owner-no-setpeer"
  bytecode: "0x45d3b5731158b56966e6abcd19c681fe3ca28284"
  has: "3400288b"
  absent: true
  says: "the PharosTokenOwner's code has no setPeer selector, so it cannot add a sender"
  for: [notes]
- id: "local-supply"
  call: "0xed11b975352072379416d307ec26cb90917163b2"
  fn: "localSupply()(uint256)"
  is: 249999651090787502544833679
  says: "the balances on Ethereum add up to this; totalSupply() is the figure the platform reports"
  for: [evidence-3, notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/MintersBelow42.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "every open route's verifier set and the fewest keys each app needs"
  for: [what, notes]
- id: "peers"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "on every EVM peer token() is the peer itself, with a balance of 0; no peer holds the token"
  for: [what, notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d5fd-af62-70d6-9e9f-158174d9f9ef, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: All checks re-read at block 26,740,000: each of the three routes needs three keys, the launch factory pins them, and the owner has no setDelegate or setPeer."
  claims: "f8268fc4e7fa456e3db3187088d6fdc75c9bf6c7887303442e9741d12ac502fc"
related: []
---


## What happens

This LayerZero bridge mints PHTEST on a message from BNB Chain, Base or Robinhood Chain. Each route needs two of three optional verifiers: three forged ECDSA keys are enough. Nobody can change the verifiers, so a quantum attacker mints PHTEST at will.

## Evidence

- [Its code](https://etherscan.io/address/0xed11b975352072379416d307ec26cb90917163b2#code) mints whatever amount a delivered message states.
- [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once two of three optional verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt), test keys in the verifiers' place mint 999,999,191 PHTEST; the balances on Ethereum add up to 249,999,651.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 3 chains, BNB Chain, Base and Robinhood Chain; the run uses BNB Chain. Each route needs three keys: no required verifier, and two of three optional (38027580 quorum 2, 589dedbd quorum 2, a59ba433 quorum 1), the quorum-1 verifier and one quorum-2 verifier the cheapest. Who can change it: nobody. The endpoint lets the delegate, the launch factory 0x50038b42, set the verifiers; its source says it pins each route at launch and cannot change one afterwards. The owner, a PharosTokenOwner contract 0x45d3b573, has no setDelegate and no setPeer.

Where forged PHTEST could go: every peer is the token itself and holds 0, so nothing is locked.

Rating: the token holds nothing; a forged mint creates new units, so the loss falls on holders by dilution and on whoever buys the minted tokens. Nothing in the token's administration can change the verifiers, and the only fix is a new token holders move to: HIGH, as for PANGEA (pangeaoft-6434e57e). The verifiers' own admins are outside the token's administration, which is no fix.

### Checks

- eth_getCode at block 26,740,000: 19,256 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x45d3b5731158b56966e6abcd19c681fe3ca28284
- Sourcify for 0xed11b975352072379416d307ec26cb90917163b2: verified, name PharosOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply the platform reports; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Routes read at block 26,740,000: BNB Chain, Base and Robinhood Chain each need three keys (peer, library, verifiers, quorum-38027580, quorum-589dedbd, quorum-a59ba433, routes).
- Peers on other chains (peers): on BNB Chain, Base and Robinhood, token() is the peer itself and its own balance is 0, so those peers burn and mint and hold no escrow.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: peers on other chains read for the home-lockbox rule (#7524): no EVM peer escrows the token.
- 2027-01-02: front corrected: three forged verifier keys on each of its three routes; nobody can change the verifiers (#7194, #7528).
