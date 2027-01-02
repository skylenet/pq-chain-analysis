---
id: esportsoft-ec78c53a-dvn-mint
format: 2
title: "Forged bridge messages mint ESPORTS.w without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  name: "EsportsOFT"
  project: yooldo
  label:
  code: verified
  code_url: https://etherscan.io/address/0xec78c53a7b196b283f99eb40587c8359af327cb3#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x6740aec2a71ec81d9e9977eae948c0745bbca14f"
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
  source: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  fn: "symbol()(string)"
  is: "ESPORTS.w"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  fn: "totalSupply()(uint256)"
  is: 1000000000000000000
  says: "the supply here is 1 ESPORTS.w"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x000000000000000000000000b7200891e561ad3bfb632152b5f37d6c2739e4f5"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xec78c53a7b196b283f99eb40587c8359af327cb3", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000ec78c53a7b196b283f99eb40587c8359af327cb30000000000000000000000000000000000000000000000000000000000007596"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from BNB Chain counts with two required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-d56e4eab"
  call: "0xd56e4eab23cb81f43168f9f45211eb027b9ac7cc"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0xec78c53a7b196b283f99eb40587c8359af327cb3"]
  is: "0x00f5b6bdc169f2b6e6e625b740577f927b52b87d"
  says: "this account may change the verifiers"
  for: [what, evidence-2, justification, action, notes]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000ec78c53a7b196b283f99eb40587c8359af327cb3000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x00f5b6bdc169f2b6e6e625b740577f927b52b87d"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [what, evidence-2, justification, action, notes]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000ec78c53a7b196b283f99eb40587c8359af327cb3000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, notes]
- id: "delegate-key"
  code: "0x00f5b6bdc169f2b6e6e625b740577f927b52b87d"
  is: "empty"
  says: "that account is a plain key"
  for: [what, evidence-2, justification, action, notes]
- id: "delegate-sent"
  nonce: "0x00f5b6bdc169f2b6e6e625b740577f927b52b87d"
  min: 50
  says: "transactions it has sent"
  for: [what, evidence-2, justification, action, notes]
- id: "owner"
  call: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  fn: "owner()(address)"
  is: "0x6740aec2a71ec81d9e9977eae948c0745bbca14f"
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
- id: "owner-key"
  code: "0x6740aec2a71ec81d9e9977eae948c0745bbca14f"
  is: "empty"
  says: "the owner is a plain key"
  for: [notes]
- id: "owner-sent"
  nonce: "0x6740aec2a71ec81d9e9977eae948c0745bbca14f"
  is: 0
  says: "transactions it has sent"
  for: [notes]
- id: "set-delegate"
  call: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x6740aec2a71ec81d9e9977eae948c0745bbca14f"
  is: "0x"
  says: "from the owner, naming a new delegate passes"
  for: [notes]
- id: "set-delegate-other"
  call: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it is refused"
  for: [notes]
- id: "set-delegate-source"
  source: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  file: "@layerzerolabs/oapp-evm/contracts/oapp/OAppCore.sol"
  line: 80
  has: "function setDelegate(address _delegate) public onlyOwner"
  says: "the owner names the endpoint delegate"
  for: [notes]
- id: "pause"
  source: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  file: "contracts/EsportsOFT.sol"
  line: 73
  has: "function pause() external onlyOwner"
  says: "the owner can pause the token"
  for: [notes]
- id: "paused-update"
  source: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  file: "contracts/EsportsOFT.sol"
  line: 82
  has: 'require(!paused(), "EsportsOFT: token transfer while paused");'
  says: "a pause stops the bridge mint, which goes through _update"
  for: [notes]
- id: "project"
  source: "0xec78c53a7b196b283f99eb40587c8359af327cb3"
  file: "contracts/EsportsOFT.sol"
  line: 25
  has: 'OFT("Yooldo Games", "ESPORTS.w", _lzEndpoint, _delegate)'
  says: "the verified source names Yooldo Games as the token's project"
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
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; BNB route needs four verifier keys and the delegate (plain key, nonce 50) can switch first; BNB peer locks 1 ESPORTS.w; run minted the supply."
  claims: "493de78a9373459f4fee8ff285fa299b06c004c2959718ed6ccb99657b5567da"
- who: "skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; BNB route needs four verifier keys and the delegate (plain key, nonce 50) can switch first; BNB peer locks 1 ESPORTS.w; run minted the supply."
  claims: "6041f20d3947aeb79444df9318f51fbb6fcc1c3cd89d3753004e2a3744227b43"
related: []
---

## What happens

This LayerZero bridge mints ESPORTS.w when a message from BNB Chain says so. Four forged verifier keys are enough, or one forged key of its delegate, which can switch the verifiers first. A quantum attacker mints ESPORTS.w at will. Sent home to BNB Chain, they release the 1 ESPORTS.w locked there.

## Evidence

- [Its code](https://etherscan.io/address/0xec78c53a7b196b283f99eb40587c8359af327cb3#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x00f5b6bdc169f2b6e6e625b740577f927b52b87d) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt), test keys in the verifiers' place mint 1 ESPORTS.w, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

A sender is set for one chain, BNB Chain; it asks for two verifiers, four keys (routes). The run uses BNB Chain. Who can change it: 0x00f5b6bd, the delegate, a plain key that has sent 50 transactions, sets the verifiers (switch; refused from another account). That is one key, fewer than the route's four. The owner 0x6740aec2, a plain key that has sent no transaction (owner-key, owner-sent), sets the senders and can name a new delegate (set-delegate; refused from another account); its key is not counted here.

The owner can pause the token, which stops the bridge mint through _update, and freeze accounts (pause, paused-update; onlyOwner).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 15,375 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x6740aec2a71ec81d9e9977eae948c0745bbca14f
- Sourcify for 0xec78c53a7b196b283f99eb40587c8359af327cb3: verified, name EsportsOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Every v2 chain id of LayerZero's metadata read for a peer (routes): 30102 only. Its peer on BNB Chain is a lockbox that holds 1 ESPORTS.w (peers-held, home-reads); a genuine message from this contract releases it (home-reads).
- Where forged ESPORTS.w can go: its peer on BNB Chain holds 1 ESPORTS.w and is set to this contract for messages from Ethereum (home-reads, peers-held); that message is genuine, so no further key is needed; a forger takes the original too, not only new tokens.
- Fewest keys: four, on the BNB Chain route (routes); the delegate's one key is fewer (delegate, switch).
- Guards: the owner can pause the bridge mint and freeze accounts (pause, paused-update).

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd (#7565): every route read; front gives the route's four keys or the delegate's one key which switches the verifiers first (#7194); BNB Chain peer locks 1 ESPORTS.w that a genuine message releases; project Yooldo Games from source.
- 2027-01-02: MEDIUM kept, step 2: the team's side can switch the verifiers (#7194, 8295541869).
