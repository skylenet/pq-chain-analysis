---
id: midaslzmintburnoftadapter-b97e7987-dvn-mint
format: 2
title: "Forged bridge messages mint mROX without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xb97e7987b38c360ea5613c26d999304ddfc8d417"
  name: "MidasLzMintBurnOFTAdapter"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xb97e7987b38c360ea5613c26d999304ddfc8d417#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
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
  source: "0xb97e7987b38c360ea5613c26d999304ddfc8d417"
  file: "@layerzerolabs/oft-evm/contracts/MintBurnOFTAdapter.sol"
  line: 111
  has: "minterBurner.mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "token"
  call: "0xb97e7987b38c360ea5613c26d999304ddfc8d417"
  fn: "token()(address)"
  is: "0x67e1f506b148d0fc95a4e3ffb49068ceb6855c05"
  says: "the token this adapter mints"
  for: [what]
- id: "symbol"
  call: "0x67e1f506b148d0fc95a4e3ffb49068ceb6855c05"
  fn: "symbol()(string)"
  is: "mROX"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x67e1f506b148d0fc95a4e3ffb49068ceb6855c05"
  fn: "totalSupply()(uint256)"
  is: 457045416908690356077485
  says: "the supply here is 457,045 mROX"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xb97e7987b38c360ea5613c26d999304ddfc8d417"
  fn: "peers(uint32)(bytes32)"
  args: [30390]
  is: "0x00000000000000000000000001859189cf84b01efc545bbf2ca1e130cee134ad"
  says: "a sender is set for Monad, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xb97e7987b38c360ea5613c26d999304ddfc8d417", 30390]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Monad counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000b97e7987b38c360ea5613c26d999304ddfc8d41700000000000000000000000000000000000000000000000000000000000076b6"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000038400000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Monad counts with four required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-373a6e5c"
  call: "0x373a6e5c0c4e89e24819f00aa37ea370917aaff4"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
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
  args: ["0xb97e7987b38c360ea5613c26d999304ddfc8d417"]
  is: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000b97e7987b38c360ea5613c26d999304ddfc8d417000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076b60000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000038400000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000b97e7987b38c360ea5613c26d999304ddfc8d417000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076b60000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000038400000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000373a6e5c0c4e89e24819f00aa37ea370917aaff4000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-code"
  code: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  is: "contract"
  says: "that account is a contract"
  for: [notes]
- id: "delegate-threshold"
  call: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "it is a Safe that needs 2 of its 3 owners"
  for: [notes]
- id: "owner"
  call: "0xb97e7987b38c360ea5613c26d999304ddfc8d417"
  fn: "owner()(address)"
  is: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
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
  call: "0xb60842e9dabcd1c52e354ac30e82a97661cb7e89"
  fn: "getOwners()(address[])"
  is: ["0x8003544d32ee074aa8a1fb72129fa8ef7fe02e5f", "0x82b30194beae06d991bc71850f949ec8cb7e0cb7", "0x6799a3173b65b5accaf28c24606185b25af6a17b"]
  says: "the Safe's three owners"
  for: [what, notes]
- id: "nested-safe"
  code: "0x82b30194beae06d991bc71850f949ec8cb7e0cb7"
  is: "contract"
  says: "the second owner is a Safe"
  for: [notes]
- id: "nested-threshold"
  call: "0x82b30194beae06d991bc71850f949ec8cb7e0cb7"
  fn: "getThreshold()(uint256)"
  is: 4
  says: "it needs 4 of its 8 owners"
  for: [notes]
- id: "nested-owners"
  call: "0x82b30194beae06d991bc71850f949ec8cb7e0cb7"
  fn: "getOwners()(address[])"
  is: ["0xc58c9f3061ef2705a8b5355a623e1c7b9d1c570a", "0x8003544d32ee074aa8a1fb72129fa8ef7fe02e5f", "0x19c1eb6dd1ed16706a35f36b2cc80ece744a721d", "0x1d824a6654e643b6cd4a87b9b06ae765c23005d6", "0xf651032419e3a19a3f8b1a350427b94356c86bf4", "0x64559a12dcd3754d1e04b1f78bbcc0365f6a3066", "0x1c13a564376e06bbb2b8ed8748f2e843a4d74bdc", "0x2f28daf8e8d4b0192ff7afd9f6a31a77e186f6a2"]
  says: "the nested Safe's eight owners"
  for: [notes]
- id: "owner-sent-1"
  nonce: "0x8003544d32ee074aa8a1fb72129fa8ef7fe02e5f"
  min: 1
  says: "outer owner 0x8003544d has sent transactions"
  for: [notes]
- id: "owner-sent-2"
  nonce: "0x19c1eb6dd1ed16706a35f36b2cc80ece744a721d"
  min: 1
  says: "nested owner 0x19c1eb6d has sent transactions"
  for: [notes]
- id: "owner-sent-3"
  nonce: "0x1d824a6654e643b6cd4a87b9b06ae765c23005d6"
  min: 1
  says: "nested owner 0x1d824a66 has sent transactions"
  for: [notes]
- id: "owner-sent-4"
  nonce: "0xf651032419e3a19a3f8b1a350427b94356c86bf4"
  min: 1
  says: "nested owner 0xf6510324 has sent transactions"
  for: [notes]
- id: "owner-sent-5"
  nonce: "0x64559a12dcd3754d1e04b1f78bbcc0365f6a3066"
  min: 1
  says: "nested owner 0x64559a12 has sent transactions"
  for: [notes]
- id: "owner-sent-6"
  nonce: "0x1c13a564376e06bbb2b8ed8748f2e843a4d74bdc"
  min: 1
  says: "nested owner 0x1c13a564 has sent transactions"
  for: [notes]
- id: "owner-sent-7"
  nonce: "0x2f28daf8e8d4b0192ff7afd9f6a31a77e186f6a2"
  min: 1
  says: "nested owner 0x2f28daf8 has sent transactions"
  for: [notes]
- id: "owner-unsent-1"
  nonce: "0x6799a3173b65b5accaf28c24606185b25af6a17b"
  is: 0
  says: "outer owner 0x6799a317 has sent no transaction"
  for: [notes]
- id: "owner-unsent-2"
  nonce: "0xc58c9f3061ef2705a8b5355a623e1c7b9d1c570a"
  is: 0
  says: "nested owner 0xc58c9f30 has sent no transaction"
  for: [notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "every open route's verifier set and the fewest keys each app needs"
  for: [what, notes]
- id: "peers"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "the Monad peer holds 0 mROX and mints on receive; nothing is locked"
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-read at block 26,740,000: the Monad route needs five keys, and the 2-of-3 Safe reaches five through one plain owner and a 4-of-8 Safe."
  claims: "e69bd6038fae91229cd9ed01ab4e13e938be5608081f73b952e70ca326c2631d"
related: []
---


## What happens

This LayerZero bridge mints mROX on a message from Monad. Five forged verifier keys are enough. The Safe that can change the verifiers needs five keys too. Either way a quantum attacker mints mROX at will.

## Evidence

- [Its code](https://etherscan.io/address/0xb97e7987b38c360ea5613c26d999304ddfc8d417#code) mints whatever amount a delivered message states.
- [Five keys](https://etherscan.io/address/0xb60842e9dabcd1c52e354ac30e82a97661cb7e89) of the Safe may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Monad through once four verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt), test keys in the verifiers' place mint 457,045 mROX, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The adapter then checks the sender it has on file for that chain and mints at MintBurnOFTAdapter.sol line 111.

A sender is set for one chain, Monad. The route needs five keys: four required verifiers (373a6e5c quorum 1, 589dedbd quorum 2, a4fe5a5b quorum 1, a59ba433 quorum 1). Who can change it: 0xb60842e9, a Safe that needs 2 of its 3 owners, is both the owner and the delegate and sets the verifiers. One owner is a plain key that has sent 1,269 transactions; one is a Safe that needs 4 of its 8 owners, seven of whom have sent transactions; the third has sent none, so its key is not counted. Five keys either way (delegate-threshold, delegate-owners, nested-safe, owner-sent-1 to owner-sent-7).

Where forged mROX could go: the Monad peer holds 0 mROX and mints on receive; nothing is locked.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 13,682 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0xb60842e9dabcd1c52e354ac30e82a97661cb7e89
- Sourcify for 0xb97e7987b38c360ea5613c26d999304ddfc8d417: verified, name MidasLzMintBurnOFTAdapter
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Routes read at block 26,740,000: Monad needs five keys (peer, library, verifiers, quorum-373a6e5c, quorum-589dedbd, quorum-a4fe5a5b, quorum-a59ba433, routes); the Safe 0xb60842e9 needs two of three owners, one plain (owner-sent-1) and one a Safe needing four of its eight (nested-safe, nested-threshold, nested-owners, owner-sent-2 to owner-sent-7): five keys either way.
- Peers on other chains (peers): on Monad, token() is mROX and the peer holds 0; its lzReceive with one unit pays, so it mints on receive and nothing is locked.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: front corrected: five forged verifier keys on Monad, the same five the Safe needs to switch them; the Monad peer holds no mROX (#7194, #7528).
