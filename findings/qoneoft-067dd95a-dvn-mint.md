---
id: qoneoft-067dd95a-dvn-mint
format: 2
title: "Forged bridge messages mint QONE without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x067dd95a17f0aeb7b432819be44d878c0ea80a74"
  name: "QONEOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x067dd95a17f0aeb7b432819be44d878c0ea80a74#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xaa9b7a390314aef33b181f99e59329c8f1835bee"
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
  source: "0x067dd95a17f0aeb7b432819be44d878c0ea80a74"
  file: "node_modules/@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x067dd95a17f0aeb7b432819be44d878c0ea80a74"
  fn: "symbol()(string)"
  is: "QONE"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x067dd95a17f0aeb7b432819be44d878c0ea80a74"
  fn: "totalSupply()(uint256)"
  is: 6709407704000000000000
  says: "the supply here is 6,709 QONE"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x067dd95a17f0aeb7b432819be44d878c0ea80a74"
  fn: "peers(uint32)(bytes32)"
  args: [30367]
  is: "0x000000000000000000000000169c5e62128dcffb4b8a33db79d15e163cde647b"
  says: "a sender is set for HyperEVM, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x067dd95a17f0aeb7b432819be44d878c0ea80a74", 30367]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from HyperEVM counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000067dd95a17f0aeb7b432819be44d878c0ea80a74000000000000000000000000000000000000000000000000000000000000769f"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from HyperEVM counts with three required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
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
- id: "quorum-a59ba433"
  call: "0xa59ba433ac34d2927232918ef5b2eaafcf130ba5"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0x067dd95a17f0aeb7b432819be44d878c0ea80a74"]
  is: "0xaa9b7a390314aef33b181f99e59329c8f1835bee"
  says: "this account may change the verifiers"
  for: [what, evidence-2, justification, action, notes]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000067dd95a17f0aeb7b432819be44d878c0ea80a74000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000769f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0xaa9b7a390314aef33b181f99e59329c8f1835bee"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [what, evidence-2, justification, action, notes]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000067dd95a17f0aeb7b432819be44d878c0ea80a74000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000769f0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000003000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, notes]
- id: "delegate-code"
  code: "0xaa9b7a390314aef33b181f99e59329c8f1835bee"
  is: "contract"
  says: "that account is a contract"
  for: [what, evidence-2, notes]
- id: "delegate-threshold"
  call: "0xaa9b7a390314aef33b181f99e59329c8f1835bee"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "it is a Safe that needs 2 of its 3 owners"
  for: [what, evidence-2, notes]
- id: "owner"
  call: "0x067dd95a17f0aeb7b432819be44d878c0ea80a74"
  fn: "owner()(address)"
  is: "0xaa9b7a390314aef33b181f99e59329c8f1835bee"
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
  call: "0xaa9b7a390314aef33b181f99e59329c8f1835bee"
  fn: "getOwners()(address[])"
  is: ["0xa59f6e60744c7acce2405d64a0925fd7df90293c", "0x8cb0267cb059a6bd3101c505ea76819ee1e7d337", "0x6bd6f8175805bd361cf526e49645fd0c75c50e0e"]
  says: "the owners of that Safe"
  for: [what, notes]
- id: "delegate-owner-1"
  code: "0xa59f6e60744c7acce2405d64a0925fd7df90293c"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "delegate-owner-2"
  code: "0x8cb0267cb059a6bd3101c505ea76819ee1e7d337"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "delegate-owner-3"
  code: "0x6bd6f8175805bd361cf526e49645fd0c75c50e0e"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "owner-sent-a59f"
  nonce: "0xa59f6e60744c7acce2405d64a0925fd7df90293c"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "owner-sent-6bd6"
  nonce: "0x6bd6f8175805bd361cf526e49645fd0c75c50e0e"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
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
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; HyperEVM route needs four verifier keys and the 2-of-3 owner Safe can switch first; HyperEVM peer locks 7,773.41 QONE; run minted the supply."
  claims: "89a9f523c99e4ea364a97cef69a9e12546b0ada403cd7e32aeddafbca3107d91"
related: []
---

## What happens

This LayerZero bridge mints QONE when a message from HyperEVM says so. Four forged verifier keys are enough, or two forged keys of its owner Safe, which can switch the verifiers first. A quantum attacker mints QONE at will. Sent home to HyperEVM, they release the 7,773.41 QONE locked there.

## Evidence

- [Its code](https://etherscan.io/address/0x067dd95a17f0aeb7b432819be44d878c0ea80a74#code) mints whatever amount a delivered message states.
- [Two keys of the Safe](https://etherscan.io/address/0xaa9b7a390314aef33b181f99e59329c8f1835bee) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from HyperEVM through once three verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt), test keys in the verifiers' place mint 6,709 QONE, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

A sender is set for one chain, HyperEVM; it asks for three verifiers, four keys (routes). The run uses HyperEVM. Who can change it: 0xaa9b7a39, the delegate and owner, a Safe that needs 2 of its 3 owners (delegate-code, delegate-threshold, delegate-owners), sets the verifiers (switch; refused from another account). Two keys of its owners are fewer than the route's four; two of its owners have sent transactions (owner-sent-a59f, owner-sent-6bd6).

The bridge mint has no cap, pause or rate limit.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,191 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xaa9b7a390314aef33b181f99e59329c8f1835bee
- Sourcify for 0x067dd95a17f0aeb7b432819be44d878c0ea80a74: verified, name QONEOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Every v2 chain id of LayerZero's metadata read for a peer (routes): 30367 only. Its peer on HyperEVM is a lockbox that holds 7,773.41 QONE (peers-held, home-reads); a genuine message from this contract releases it (home-reads).
- Where forged QONE can go: its peer on HyperEVM holds 7,773.41 QONE and is set to this contract for messages from Ethereum (home-reads, peers-held); that message is genuine, so no further key is needed. So a forger takes the originals too, not only new tokens.
- Fewest keys: two, of the owner Safe's owners (delegate, switch), fewer than the route's four (routes).
- Guards: the bridge mint has no cap, pause or rate limit.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd (#7565): every open route read; the front gives the fewest forged keys, the Safe's two or the route's four (#7194); its peer on HyperEVM locks 7,773.41 QONE that a genuine message releases.
- 2027-01-02: MEDIUM kept, step 2: the team's own side can switch the verifiers (#7565; #7194, 8295541869).
