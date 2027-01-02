---
id: b88-0b8b8f19-dvn-mint
format: 2
title: "Forged bridge messages mint B88 without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  name: "B88"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x9b3ba6b585188d5b0510ddbb26681cf7233c96b0"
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
  source: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  file: "@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  fn: "symbol()(string)"
  is: "B88"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  fn: "totalSupply()(uint256)"
  is: 3320925172504290509538142970
  says: "the supply here is 3,320,925,172 B88"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x0000000000000000000000000b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa90000000000000000000000000b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b0000000000000000000000000000000000000000000000000000000000007596"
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
  args: ["0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"]
  is: "0x039d08bc43aaec8b6f1baa00a7ddb870f58a3fc8"
  says: "this account may change the verifiers"
  for: [what, evidence-2, justification, action, notes]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000000b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x039d08bc43aaec8b6f1baa00a7ddb870f58a3fc8"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [what, evidence-2, justification, action, notes]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000000b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000d56e4eab23cb81f43168f9f45211eb027b9ac7cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, notes]
- id: "delegate-key"
  code: "0x039d08bc43aaec8b6f1baa00a7ddb870f58a3fc8"
  is: "empty"
  says: "that account is a plain key"
  for: [what, evidence-2, justification, action, notes]
- id: "delegate-sent"
  nonce: "0x039d08bc43aaec8b6f1baa00a7ddb870f58a3fc8"
  min: 104
  says: "transactions it has sent"
  for: [what, evidence-2, justification, action, notes]
- id: "owner"
  call: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  fn: "owner()(address)"
  is: "0x9b3ba6b585188d5b0510ddbb26681cf7233c96b0"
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
  code: "0x9b3ba6b585188d5b0510ddbb26681cf7233c96b0"
  is: "empty"
  says: "the owner is a plain key"
  for: [notes]
- id: "owner-sent"
  nonce: "0x9b3ba6b585188d5b0510ddbb26681cf7233c96b0"
  min: 276
  says: "transactions it has sent"
  for: [notes]
- id: "set-delegate"
  call: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x9b3ba6b585188d5b0510ddbb26681cf7233c96b0"
  is: "0x"
  says: "from the owner, naming a new delegate passes"
  for: [notes]
- id: "set-delegate-other"
  call: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it is refused"
  for: [notes]
- id: "set-delegate-source"
  source: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  file: "@layerzerolabs/oapp-evm/contracts/oapp/OAppCore.sol"
  line: 80
  has: "function setDelegate(address _delegate) public onlyOwner"
  says: "the owner names the endpoint delegate"
  for: [notes]
- id: "mint-with-bdx"
  source: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  file: "contracts/ethereum/B88.sol"
  line: 68
  has: "function mintWithBdx(uint256 amount) external"
  says: "the token mints B88 1:1 for BDX when minting is enabled"
  for: [notes]
- id: "start-mint"
  source: "0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b"
  file: "contracts/ethereum/B88.sol"
  line: 155
  has: "function startMint() external onlyOwner"
  says: "the owner enables that public mint"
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
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; Robinhood route needs three verifier keys and the delegate (plain key, nonce 104) can switch first; run minted the supply; no lockbox or duplicate."
  claims: "a2b068b12a41072ef7244d9e16daaafafc3fee02d164d8d42845dab9ddac45df"
related: []
---

## What happens

This LayerZero bridge mints B88 when a message from Robinhood, BNB Chain, Arbitrum or Base says so. Three forged verifier keys on its Robinhood route are enough, or one forged key of its delegate, which can switch the verifiers first. Either way a quantum attacker mints B88 at will.

## Evidence

- [Its code](https://etherscan.io/address/0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x039d08bc43aaec8b6f1baa00a7ddb870f58a3fc8) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Robinhood through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt), test keys in the verifiers' place mint 3,320,925,172 B88, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 4 chains, Robinhood (30416), BNB Chain, Arbitrum and Base; Robinhood asks for two verifiers, three keys, and the other three for two verifiers, four keys (routes). The run uses BNB Chain. Who can change it: 0x039d08bc, the delegate, a plain key that has sent 104 transactions, sets the verifiers (switch; refused from another account). That is one key, fewer than the weakest route's three. The owner 0x9b3ba6b5, another plain key that has sent 276 transactions (owner-key, owner-sent), sets the senders and can name a new delegate (set-delegate; refused from another account).

The bridge mint has no cap, pause or rate limit. The token also mints B88 1:1 for BDX through a public function the owner enables (mint-with-bdx, start-mint); that is a purchase, not a forged message.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 13,879 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x9b3ba6b585188d5b0510ddbb26681cf7233c96b0
- Sourcify for 0x0b8b8f19e1ae9bb36dad0ce13de3e40e81b4621b: verified, name B88
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Every v2 chain id of LayerZero's metadata read for a peer (routes): 30102, 30110, 30184 and 30416. Each peer is the token itself and burns and mints; none holds B88 (peers-held).
- Fewest keys: three, through Robinhood (routes); the delegate's one key is fewer (delegate, switch).
- Guards: the bridge mint has no cap, pause or rate limit; the owner can enable the public BDX-to-B88 mint (mint-with-bdx, start-mint).

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd (#7565): every open route read; the front gives the fewest forged keys, the Robinhood route's three or the delegate's one key which can switch the verifiers first (#7194).
