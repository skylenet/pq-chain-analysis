---
id: meet-8f08776d-dvn-mint
format: 2
title: "Forged bridge messages mint IDOL without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  name: "Meet"
  project: meet48
  label:
  code: verified
  code_url: https://etherscan.io/address/0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x579049519437e2b133814b9802b30d7e5c9979da"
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
  source: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  fn: "symbol()(string)"
  is: "IDOL"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  fn: "totalSupply()(uint256)"
  is: 269000000000000000000
  says: "the supply here is 269 IDOL"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x000000000000000000000000b5980fd3ead26d07993b683218256a780060b1db"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa90000000000000000000000008f08776d4d008dd12fd1167cb572a3ebcd3eb6ca0000000000000000000000000000000000000000000000000000000000007596"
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
  args: ["0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"]
  is: "0xdda13e1e77a73c883083c68a070528db14d0c42c"
  says: "this account may change the verifiers"
  for: [what, evidence-2, justification, action, notes]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000008f08776d4d008dd12fd1167cb572a3ebcd3eb6ca000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0xdda13e1e77a73c883083c68a070528db14d0c42c"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [what, evidence-2, justification, action, notes]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000008f08776d4d008dd12fd1167cb572a3ebcd3eb6ca000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, notes]
- id: "delegate-key"
  code: "0xdda13e1e77a73c883083c68a070528db14d0c42c"
  is: "empty"
  says: "that account is a plain key"
  for: [what, evidence-2, justification, action, notes]
- id: "delegate-sent"
  nonce: "0xdda13e1e77a73c883083c68a070528db14d0c42c"
  min: 20
  says: "transactions it has sent"
  for: [what, evidence-2, justification, action, notes]
- id: "owner"
  call: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  fn: "owner()(address)"
  is: "0x579049519437e2b133814b9802b30d7e5c9979da"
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
- id: "owner-code"
  code: "0x579049519437e2b133814b9802b30d7e5c9979da"
  is: "contract"
  says: "the owner is a Safe"
  for: [notes]
- id: "owner-threshold"
  call: "0x579049519437e2b133814b9802b30d7e5c9979da"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "it is a Safe that needs 3 of its 4 owners"
  for: [notes]
- id: "owner-owners"
  call: "0x579049519437e2b133814b9802b30d7e5c9979da"
  fn: "getOwners()(address[])"
  is: ["0x4f56c06f1d79159d652c2ade4939b5fd022e44db", "0x3dc47353ec48c6091d92877040215743b424313b", "0xca3b03f72e03e5a202f337256160ec8c7c791bc7", "0xea2442f10641f8b964bf5232ce63ae3053edb623"]
  says: "the Safe's four owners"
  for: [notes]
- id: "owner-sent-4f56"
  nonce: "0x4f56c06f1d79159d652c2ade4939b5fd022e44db"
  min: 8
  says: "transactions this owner has sent"
  for: [notes]
- id: "set-delegate"
  call: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x579049519437e2b133814b9802b30d7e5c9979da"
  is: "0x"
  says: "from the owner, naming a new delegate passes"
  for: [notes]
- id: "set-delegate-other"
  call: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it is refused"
  for: [notes]
- id: "set-delegate-source"
  source: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  file: "@layerzerolabs/oapp-evm/contracts/oapp/OAppCore.sol"
  line: 80
  has: "function setDelegate(address _delegate) public onlyOwner"
  says: "the owner names the endpoint delegate"
  for: [notes]
- id: "pause"
  source: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  file: "contracts/Meet.sol"
  line: 35
  has: "function pause() external onlyOwner"
  says: "the owner can pause the bridge mint"
  for: [notes]
- id: "pause-credit"
  source: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  file: "contracts/Meet.sol"
  lines: [27, 33]
  has: "whenNotPaused"
  says: "the bridge mint (_credit) is paused while the owner pauses"
  for: [notes]
- id: "project"
  call: "0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca"
  fn: "name()(string)"
  is: "MEET48 Token"
  says: "the token names itself MEET48"
  for: [project]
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
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; BNB route needs three verifier keys and the delegate (plain key, nonce 20) can switch first; BNB peer locks 269 IDOL; run minted the supply."
  claims: "56efaace063328a16f7abacd27ca13cea29eb6f7a87ae560adc9ce10ec89b54c"
- who: "skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; BNB route needs three verifier keys and the delegate (plain key, nonce 20) can switch first; BNB peer locks 269 IDOL; run minted the supply."
  claims: "5a79144cd951cbf9f52d61dd1dd0517de55d00ac9a5e1e679cf918f0f10fbccf"
related: []
---

## What happens

This LayerZero bridge mints IDOL when a message from BNB Chain says so. Three forged verifier keys are enough, or one forged key of its delegate, which can switch the verifiers first. Either way a quantum attacker mints IDOL at will. Sent home to BNB Chain, they release the 269 IDOL locked there.

## Evidence

- [Its code](https://etherscan.io/address/0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0xdda13e1e77a73c883083c68a070528db14d0c42c) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt), test keys in the verifiers' place mint 269 IDOL, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

A sender is set for one chain, BNB Chain; it asks for two verifiers, three keys (routes). The run uses BNB Chain. Who can change it: 0xdda13e1e, the delegate, a plain key that has sent 20 transactions, sets the verifiers (switch; refused from another account). That is one key, fewer than the route's three. The owner 0x57904951 is a Safe that needs 3 of its 4 owners (owner-code, owner-threshold, owner-owners); it sets the senders and can name a new delegate with three keys (set-delegate; refused from another account); one of its owners has sent a transaction (owner-sent-4f56).

The owner can pause the bridge mint: _credit is whenNotPaused and pause is onlyOwner (pause, pause-credit).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,915 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x579049519437e2b133814b9802b30d7e5c9979da
- Sourcify for 0x8f08776d4d008dd12fd1167cb572a3ebcd3eb6ca: verified, name Meet
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Every v2 chain id read for a peer (routes): 30102 only. Its peer on BNB Chain is a lockbox that holds 269 IDOL (peers-held, home-reads); a genuine message from this contract releases it (home-reads).
- Where forged IDOL can go: its peer on BNB Chain holds 269 IDOL and is set to this contract for messages from Ethereum (home-reads, peers-held); that message is genuine, so no further key is needed; a forger takes the originals too, not only new tokens.
- Fewest keys: three, on the BNB Chain route (routes); the delegate's one key is fewer (delegate, switch).
- Guards: the owner can pause the bridge mint (pause, pause-credit).

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd (#7565): every route read; front gives the route's three keys or the delegate's one key which switches the verifiers first (#7194); BNB Chain peer locks 269 IDOL that a genuine message releases; project MEET48 from the token's name.
- 2027-01-02: MEDIUM kept, step 2: the team's side can switch the verifiers (#7194, 8295541869).
