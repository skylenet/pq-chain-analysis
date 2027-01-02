---
id: baseoft-4b3f0123-dvn-mint
format: 2
title: "Forged bridge messages mint SOPHIA without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34"
  name: "BaseOFT"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x56398b89d53e8731bca8c1b06886cfb14bd6b654"
value:
  usd: 0
  whose:
  basis: escrow
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Require a verifier that checks post-quantum signatures on every route, once one exists."
evidence_level: executed
checks:
- id: "mint"
  source: "0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34"
  file: "node_modules/@layerzerolabs/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34"
  fn: "symbol()(string)"
  is: "SOPHIA"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34"
  fn: "totalSupply()(uint256)"
  is: 201000000000000
  says: "the supply here is 0.000201 SOPHIA"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x000000000000000000000000e14849afe32626d45c4ef9379bf14dc4b1166c59"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34", 30184]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from Base counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa90000000000000000000000004b3f01234998bc352fa6da07bdfcb65dedb8ec3400000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000120000000000000000000000000000000000000000000000000000000000000000200000000000000000000000038654142f5e672ae86a1b21523aafc765e6a1e08000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Base counts with two required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-38654142"
  call: "0x38654142f5e672ae86a1b21523aafc765e6a1e08"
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
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34"]
  is: "0x56398b89d53e8731bca8c1b06886cfb14bd6b654"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000004b3f01234998bc352fa6da07bdfcb65dedb8ec34000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000120000000000000000000000000000000000000000000000000000000000000000200000000000000000000000038654142f5e672ae86a1b21523aafc765e6a1e08000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x56398b89d53e8731bca8c1b06886cfb14bd6b654"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000004b3f01234998bc352fa6da07bdfcb65dedb8ec34000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c00000000000000000000000000000000000000000000000000000000000000120000000000000000000000000000000000000000000000000000000000000000200000000000000000000000038654142f5e672ae86a1b21523aafc765e6a1e08000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0x56398b89d53e8731bca8c1b06886cfb14bd6b654"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "delegate-threshold"
  call: "0x56398b89d53e8731bca8c1b06886cfb14bd6b654"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "it is a Safe that needs 3 of its 5 owners"
  for: [notes]
- id: "owner"
  call: "0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34"
  fn: "owner()(address)"
  is: "0x56398b89d53e8731bca8c1b06886cfb14bd6b654"
  says: "the owner, who sets the senders and the delegate"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/MintersBelow42.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: "delegate-owners"
  call: "0x56398b89d53e8731bca8c1b06886cfb14bd6b654"
  fn: "getOwners()(address[])"
  is: ["0x0bfda3970a72557a5c785c90b0d85aad092d5a3a", "0xcbc616d595d38483e6adc45c7e426f44bf230928", "0x17e06ce6914e3969f7bd37d8b2a563890ca1c96e", "0x9feab70f3c4a944b97b7565bac4991df5b7a69ff", "0xc8de9f45601da8c76158b8caf3e56e8a037f2228"]
  says: "the Safe's five owners"
  for: [what, notes]
- id: "owner-sent-1"
  nonce: "0x0bfda3970a72557a5c785c90b0d85aad092d5a3a"
  min: 1
  says: "owner 0x0bfda397 has sent transactions"
  for: [what, notes]
- id: "owner-sent-2"
  nonce: "0xcbc616d595d38483e6adc45c7e426f44bf230928"
  min: 1
  says: "owner 0xcbc616d5 has sent transactions"
  for: [what, notes]
- id: "owner-sent-3"
  nonce: "0x17e06ce6914e3969f7bd37d8b2a563890ca1c96e"
  min: 1
  says: "owner 0x17e06ce6 has sent transactions"
  for: [what, notes]
- id: "owner-sent-4"
  nonce: "0x9feab70f3c4a944b97b7565bac4991df5b7a69ff"
  min: 1
  says: "owner 0x9feab70f has sent transactions"
  for: [what, notes]
- id: "owner-sent-5"
  nonce: "0xc8de9f45601da8c76158b8caf3e56e8a037f2228"
  min: 1
  says: "owner 0xc8de9f45 has sent transactions"
  for: [what, notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "every open route's verifier set and the fewest keys each app needs"
  for: [what, notes]
- id: "peers"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "the Fraxtal lockbox holds 0.004301 SOPHIA and pays it out on a genuine message"
  for: [what, notes]
- id: "home-lock"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "the contract on Fraxtal locks 0.004301 SOPHIA and pays it out on a message from here; the Ethereum send to Fraxtal passes"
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
  note: "tools/verify_card.py, another model, from --prepare: Every check re-read at block 26,740,000: both routes need four keys, the 3-of-5 Safe switches with three, and the Fraxtal lockbox pays 0.004301 SOPHIA on a return message."
  claims: "ac8896c5e87620e2637b8cc0f36659884e7758acf8a6b598071cc1b021c0d07e"
related: []
---


## What happens

This LayerZero bridge mints SOPHIA on a message from Base or Fraxtal. Four forged verifier keys are enough, or three keys of the Safe that can switch the verifiers first. Either way a quantum attacker mints SOPHIA at will.

## Evidence

- [Its code](https://etherscan.io/address/0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34#code) mints whatever amount a delivered message states.
- [Three keys](https://etherscan.io/address/0x56398b89d53e8731bca8c1b06886cfb14bd6b654) of the Safe may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Base through once two verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt), test keys in the verifiers' place mint 0.000201 SOPHIA, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 2 chains, Base and Fraxtal; the run uses Base. Both routes need four keys: two required verifiers (38654142 quorum 2, 589dedbd quorum 2). Who can change it: 0x56398b89, a Safe that needs 3 of its 5 owners, is both the owner and the delegate and sets the verifiers; each of its five owners has sent transactions (delegate-owners, owner-sent-1 to owner-sent-5).

A shorter way in: three keys of the Safe switch the verifiers first, fewer than the four the verifiers need (switch).

Where forged SOPHIA can go: the contract on Fraxtal locks 0.004301 SOPHIA and pays it out on a genuine message from here (home-lock).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,328 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x56398b89d53e8731bca8c1b06886cfb14bd6b654
- Etherscan for 0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34: verified, name BaseOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Routes read at block 26,740,000: Base and Fraxtal, each four keys (peer, library, verifiers, quorum-38654142, quorum-589dedbd, routes); the Safe 0x56398b89 needs three keys of its five owners (delegate-owners, delegate-threshold, owner-sent-1 to owner-sent-5, switch).
- Where forged SOPHIA can go: the contract on Fraxtal locks 0.004301 SOPHIA and pays it out when SOPHIA is sent home (home-lock, run on 2 January 2027); the outbound send passes.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: front corrected: four forged verifier keys on Base or Fraxtal, or three keys of the Safe that can switch the verifiers first; the Fraxtal lockbox holds 0.004301 SOPHIA (#7194, #7302, #7528).
