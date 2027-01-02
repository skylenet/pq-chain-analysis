---
id: usdead-d6fd1e42-dvn-mint
format: 2
title: "Forged bridge messages mint USDeAD without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  name: "USDeAD"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xd6fd1e42bd989799bdca6bd9bef471d66a05dead#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x549d893a3b7afbf7798b97f5019da0a8c8843c6e"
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
  source: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  file: "lib/LayerZero-v2/packages/layerzero-v2/evm/oapp/contracts/oft/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  fn: "symbol()(string)"
  is: "USDeAD"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  fn: "totalSupply()(uint256)"
  is: 1473995000000000000
  says: "the supply here is 1.474 USDeAD"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x000000000000000000000000d6fd1e42bd989799bdca6bd9bef471d66a05dead"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xd6fd1e42bd989799bdca6bd9bef471d66a05dead", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000d6fd1e42bd989799bdca6bd9bef471d66a05dead0000000000000000000000000000000000000000000000000000000000007596"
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
  args: ["0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"]
  is: "0x7046b35f7c83fb38c8d5460c418f1533ab69a4cb"
  says: "this account may change the verifiers"
  for: [what, evidence-2, justification, action, notes]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000d6fd1e42bd989799bdca6bd9bef471d66a05dead000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x7046b35f7c83fb38c8d5460c418f1533ab69a4cb"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [what, evidence-2, justification, action, notes]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000d6fd1e42bd989799bdca6bd9bef471d66a05dead000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, notes]
- id: "delegate-key"
  code: "0x7046b35f7c83fb38c8d5460c418f1533ab69a4cb"
  is: "empty"
  says: "that account is a plain key"
  for: [what, evidence-2, justification, action, notes]
- id: "delegate-sent"
  nonce: "0x7046b35f7c83fb38c8d5460c418f1533ab69a4cb"
  min: 145
  says: "transactions it has sent"
  for: [what, evidence-2, justification, action, notes]
- id: "owner"
  call: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  fn: "owner()(address)"
  is: "0x549d893a3b7afbf7798b97f5019da0a8c8843c6e"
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
  code: "0x549d893a3b7afbf7798b97f5019da0a8c8843c6e"
  is: "contract"
  says: "the owner is a contract"
  for: [notes]
- id: "owner-owner"
  call: "0x549d893a3b7afbf7798b97f5019da0a8c8843c6e"
  fn: "owner()(address)"
  is: "0x1f802b022da65cfc82561587ef20c4d198a69b42"
  says: "the owner contract's own owner"
  for: [notes]
- id: "owner-owner-key"
  code: "0x1f802b022da65cfc82561587ef20c4d198a69b42"
  is: "empty"
  says: "the owner contract's owner is a plain key"
  for: [notes]
- id: "owner-owner-sent"
  nonce: "0x1f802b022da65cfc82561587ef20c4d198a69b42"
  min: 11
  says: "transactions it has sent"
  for: [notes]
- id: "set-delegate"
  call: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x549d893a3b7afbf7798b97f5019da0a8c8843c6e"
  is: "0x"
  says: "from the owner contract, naming a new delegate passes"
  for: [notes]
- id: "set-delegate-other"
  call: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it is refused"
  for: [notes]
- id: "set-delegate-source"
  source: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  file: "lib/LayerZero-v2/packages/layerzero-v2/evm/oapp/contracts/oapp/OAppCore.sol"
  line: 80
  has: "function setDelegate(address _delegate) public onlyOwner"
  says: "the owner names the endpoint delegate"
  for: [notes]
- id: "owner-mint"
  source: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  file: "src/Core/UsDead.sol"
  lines: [29, 33]
  has: "function mint(address _to, uint256 _amount) external onlyOwner"
  says: "the owner mints any amount to anyone, with no message at all"
  for: [notes]
- id: "owner-mint-call"
  call: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  data: "0x40c10f19000000000000000000000000c0ffee770000000000000000000000000000000000000000000000000000000000000000000000000000003635c9adc5dea00000"
  from: "0x549d893a3b7afbf7798b97f5019da0a8c8843c6e"
  is: "0x"
  says: "from the owner, minting 1,000 USDeAD to a stranger passes"
  for: [notes]
- id: "owner-mint-other"
  call: "0xd6fd1e42bd989799bdca6bd9bef471d66a05dead"
  data: "0x40c10f19000000000000000000000000c0ffee770000000000000000000000000000000000000000000000000000000000000000000000000000003635c9adc5dea00000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it is refused"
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
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; weakest routes need two verifier keys and the delegate (plain key, nonce 145) can switch first; owner contract also mints; run minted the supply."
  claims: "5da9af01388e02c3b4632016368d7b6c2483593927dfedecf9042aafec8a3ae4"
related: []
---

## What happens

This LayerZero bridge mints USDeAD when a message from another chain says so. Two forged verifier keys on its Arbitrum route are enough, or one forged key of its delegate, which can switch the verifiers first. Either way a quantum attacker mints USDeAD at will.

## Evidence

- [Its code](https://etherscan.io/address/0xd6fd1e42bd989799bdca6bd9bef471d66a05dead#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x7046b35f7c83fb38c8d5460c418f1533ab69a4cb) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Arbitrum through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt), test keys in the verifiers' place mint 1.474 USDeAD, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 10 chains; five routes ask for two verifiers, two keys (Arbitrum, Scroll, Hyperliquid, Monad and MegaETH), Solana and Tron for two verifiers, three keys, and BNB Chain, Optimism and Base for two verifiers, four keys (routes). The run uses BNB Chain. Who can change it: 0x7046b35f, the delegate, a plain key that has sent 145 transactions, sets the verifiers (switch; refused from another account). That is one key, fewer than the weakest route's two. The owner 0x549d893a is a contract whose own owner is 0x1f802b02, a plain key that has sent 11 transactions (owner-owner, owner-owner-key, owner-owner-sent); it sets the senders and can name a new delegate (set-delegate; refused from another account).

The bridge mint has no cap, pause or rate limit. The owner contract also mints directly through mint, which is onlyOwner (owner-mint, owner-mint-call; refused from another account).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,449 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x549d893a3b7afbf7798b97f5019da0a8c8843c6e
- Sourcify for 0xd6fd1e42bd989799bdca6bd9bef471d66a05dead: verified, name USDeAD
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Every v2 chain id of LayerZero's metadata read for a peer (routes): 30102, 30110, 30111, 30168, 30184, 30214, 30367, 30390, 30398 and 30420. Each EVM peer is the token itself and burns and mints; none holds USDeAD (peers-held). The Solana and Tron peers were not read: not EVM chains.
- Fewest keys: two, through Arbitrum (or Scroll, Hyperliquid, Monad, MegaETH); the delegate's one key is fewer (delegate, switch).
- Guards: the bridge mint has no cap, pause or rate limit; the owner contract can also mint directly through its owner-only mint (owner-mint, owner-mint-call).

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd (#7565): every open route read; the front gives the fewest forged keys, the Arbitrum route's two or the delegate's one key which can switch the verifiers first (#7194).
