---
id: xtopazoft-1aa89c4a-dvn-mint
format: 2
title: "Forged bridge messages mint xTOPAZ without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  name: "XTopazOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xf407739e81574a3c9a3195bcb85ee694c94e540c"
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
  source: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  fn: "symbol()(string)"
  is: "xTOPAZ"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  fn: "totalSupply()(uint256)"
  is: 118000408979000000000000
  says: "the supply here is 118,000 xTOPAZ"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x0000000000000000000000007947b32e4b30413c83ee3602996edf97f6093748"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa90000000000000000000000001aa89c4ab9884cb65b759a3cc3a1690744d687a60000000000000000000000000000000000000000000000000000000000007596"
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
  args: ["0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"]
  is: "0xf407739e81574a3c9a3195bcb85ee694c94e540c"
  says: "this account may change the verifiers"
  for: [what, evidence-2, justification, action, notes]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000001aa89c4ab9884cb65b759a3cc3a1690744d687a6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0xf407739e81574a3c9a3195bcb85ee694c94e540c"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [what, evidence-2, justification, action, notes]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000001aa89c4ab9884cb65b759a3cc3a1690744d687a6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, notes]
- id: "delegate-code"
  code: "0xf407739e81574a3c9a3195bcb85ee694c94e540c"
  is: "contract"
  says: "that account is a contract"
  for: [what, evidence-2, notes]
- id: "delegate-threshold"
  call: "0xf407739e81574a3c9a3195bcb85ee694c94e540c"
  fn: "getThreshold()(uint256)"
  is: 1
  says: "it is a Safe that needs 1 of its 3 owners"
  for: [what, evidence-2, notes]
- id: "owner"
  call: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  fn: "owner()(address)"
  is: "0xf407739e81574a3c9a3195bcb85ee694c94e540c"
  says: "the owner, who sets the senders and the delegate"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/MintersBelow33.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: "delegate-owners"
  call: "0xf407739e81574a3c9a3195bcb85ee694c94e540c"
  fn: "getOwners()(address[])"
  is: ["0xd7e8557b8c78e131a9fa893ae12e8c2818234aea", "0x2347ba6939476b0be50f4e8ba7c2419555555225", "0x8c8d39fdbbf10d8cc574d5610696281dc3711190"]
  says: "the owners of that Safe"
  for: [what, notes]
- id: "delegate-owner-1"
  code: "0xd7e8557b8c78e131a9fa893ae12e8c2818234aea"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "delegate-owner-2"
  code: "0x2347ba6939476b0be50f4e8ba7c2419555555225"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "delegate-owner-3"
  code: "0x8c8d39fdbbf10d8cc574d5610696281dc3711190"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "owner-sent-d7e8"
  nonce: "0xd7e8557b8c78e131a9fa893ae12e8c2818234aea"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "owner-sent-2347"
  nonce: "0x2347ba6939476b0be50f4e8ba7c2419555555225"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "owner-sent-8c8d"
  nonce: "0x8c8d39fdbbf10d8cc574d5610696281dc3711190"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "pauser"
  call: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  fn: "pauser()(address)"
  is: "0xf407739e81574a3c9a3195bcb85ee694c94e540c"
  says: "the owner Safe is the pauser"
  for: [notes]
- id: "paused"
  call: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  fn: "paused()(bool)"
  is: false
  says: "the bridge is not paused at the block"
  for: [notes]
- id: "pause"
  source: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  file: "contracts/bridge/XTopazOFT.sol"
  lines: [44, 47]
  has: "function setPaused(bool paused_) external onlyPauserOrOwner"
  says: "the owner Safe or its pauser can pause the bridge in both directions"
  for: [notes]
- id: "pause-credit"
  source: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  file: "contracts/bridge/XTopazOFT.sol"
  line: 73
  has: "if (paused) revert Paused();"
  says: "the bridge mint stops while paused"
  for: [notes]
- id: "inbound-limit"
  call: "0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6"
  fn: "inboundAvailable(uint32)(uint256)"
  args: [30102]
  is: 115792089237316195423570985008687907853269984665640564039457584007913129639935
  says: "the inbound limit for BNB Chain is zero: unlimited"
  for: [notes]
- id: "routes"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/84b240396309d03f3df65933e5167d354466d9dc/minter-routes-7565/routes.txt"
  says: "every chain with a peer set, the verifiers each needs and their keys, and who can switch them"
  for: [what, evidence-2, justification, notes]
- id: "routes-script"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/84b240396309d03f3df65933e5167d354466d9dc/minter-routes-7565/lz2routes.py"
  says: "the script that read them"
  for: [notes]
- id: "peers-held"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/84b240396309d03f3df65933e5167d354466d9dc/minter-routes-7565/peers.md"
  says: "what each peer on another EVM chain holds of its token"
  for: [notes]
- id: "home-reads"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/84b240396309d03f3df65933e5167d354466d9dc/minter-routes-7565/home-reads.txt"
  says: "the lockbox peer's own peer for Ethereum, what it holds and its owner, each call pinned to a block of its chain"
  for: [what, notes]
- id: "home-script"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/84b240396309d03f3df65933e5167d354466d9dc/minter-routes-7565/homeread.py"
  says: "the script that read them"
  for: [notes]
sources:
- who: "CPerezz:helper-01a2b9b9, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; BNB route needs three verifier keys and the 1-of-3 owner Safe can switch first; BNB peer locks 145,071,213 xTOPAZ; run minted the supply."
  claims: "00d592a55e4ab78f9313d97fed2514f144d7931162e4b9446caf1662d4d30166"
- who: "skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; BNB route needs three verifier keys and the 1-of-3 owner Safe can switch first; BNB peer locks 145,071,213 xTOPAZ; run minted the supply."
  claims: "799b7991c9325e60e72594931f1b5009b7c61cef02398df444d03d2298c51a4c"
related: []
---

## What happens

This LayerZero bridge mints xTOPAZ when a message from BNB Chain says so. Three forged verifier keys are enough, or one forged key of its owner Safe, which can switch the verifiers first. A quantum attacker mints xTOPAZ at will. Sent home to BNB Chain, they release 145,071,213 xTOPAZ locked there.

## Evidence

- [Its code](https://etherscan.io/address/0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6#code) mints whatever amount a delivered message states.
- [One key of the Safe](https://etherscan.io/address/0xf407739e81574a3c9a3195bcb85ee694c94e540c) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt), test keys in the verifiers' place mint 118,000 xTOPAZ, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

A sender is set for one chain, BNB Chain; it asks for two verifiers, three keys (routes). The run uses BNB Chain. Who can change it: 0xf407739e, the delegate and owner, a Safe that needs 1 of its 3 owners (delegate-code, delegate-threshold, delegate-owners), sets the verifiers (switch; refused from another account). One key of its owners is fewer than the route's three; all three owners have sent transactions (owner-sent-d7e8, owner-sent-2347, owner-sent-8c8d).

The owner Safe, also the pauser, can pause the bridge in both directions (pause, pause-credit); the inbound limit for BNB Chain is zero, unlimited (inbound-limit, paused).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 15,149 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xf407739e81574a3c9a3195bcb85ee694c94e540c
- Routescan for 0x1aa89c4ab9884cb65b759a3cc3a1690744d687a6: verified, name XTopazOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Every v2 chain id read for a peer (routes): 30102 only. Its peer on BNB Chain is a lockbox that holds 145,071,213 xTOPAZ (peers-held, home-reads); a genuine message from this contract releases it (home-reads).
- Where forged xTOPAZ can go: its peer on BNB Chain holds 145,071,213 xTOPAZ and is set to this contract for messages from Ethereum (home-reads, peers-held); that message is genuine, so no further key is needed; a forger takes the originals too, not only new tokens.
- Fewest keys: one, of the owner Safe's owners (delegate, switch), fewer than the route's three (routes).
- Guards: the owner Safe is the pauser and can pause the bridge mint (pause, pause-credit); the inbound limit for BNB Chain is zero (inbound-limit).

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd (#7565): every route read; front gives the owner Safe's one key or the route's three (#7194); BNB Chain peer locks 145,071,213 xTOPAZ that a genuine message releases.
- 2027-01-02: MEDIUM kept, step 2: the team's side can switch the verifiers (#7194, 8295541869).
