---
id: vaulttoken-0b804a30-dvn-mint
format: 2
title: "Forged bridge messages mint zvUSDT without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x0b804a3089795bc17a0f327f29531cddd0ea53d6"
  name: "VaultToken"
  project: zircuit
  label:
  code: verified
  code_url: https://etherscan.io/address/0x0b804a3089795bc17a0f327f29531cddd0ea53d6#code
  proxy_of: "0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0xc0a7c631f50abaaab9942839720803e16a24172d"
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
  source: "0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b"
  file: "contracts/common/layer-zero/OFTUpgradeable.sol"
  line: 116
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x0b804a3089795bc17a0f327f29531cddd0ea53d6"
  fn: "symbol()(string)"
  is: "zvUSDT"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x0b804a3089795bc17a0f327f29531cddd0ea53d6"
  fn: "totalSupply()(uint256)"
  is: 956710000000000000
  says: "the supply here is 0.9567 zvUSDT"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x0b804a3089795bc17a0f327f29531cddd0ea53d6"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x000000000000000000000000f4592ce855c4846bf230630aad134ce0e5c5ddc5"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x0b804a3089795bc17a0f327f29531cddd0ea53d6", 30184]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Base counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa90000000000000000000000000b804a3089795bc17a0f327f29531cddd0ea53d600000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000030c00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  says: "a message from Base counts with one required verifier, and one of 2 optional"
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
  args: ["0x0b804a3089795bc17a0f327f29531cddd0ea53d6"]
  is: "0xc0a7c631f50abaaab9942839720803e16a24172d"
  says: "this account may change the verifiers"
  for: [what, evidence-2, justification, action, notes]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000000b804a3089795bc17a0f327f29531cddd0ea53d6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000030c00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  from: "0xc0a7c631f50abaaab9942839720803e16a24172d"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [what, evidence-2, justification, action, notes]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f900000000000000000000000000b804a3089795bc17a0f327f29531cddd0ea53d6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000030c00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, notes]
- id: "delegate-code"
  code: "0xc0a7c631f50abaaab9942839720803e16a24172d"
  is: "contract"
  says: "that account is a contract"
  for: [what, evidence-2, notes]
- id: "delegate-threshold"
  call: "0xc0a7c631f50abaaab9942839720803e16a24172d"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "it is a Safe that needs 3 of its 5 owners"
  for: [what, evidence-2, notes]
- id: "owner"
  call: "0x0b804a3089795bc17a0f327f29531cddd0ea53d6"
  fn: "owner()(address)"
  is: "0xc0a7c631f50abaaab9942839720803e16a24172d"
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
  call: "0xc0a7c631f50abaaab9942839720803e16a24172d"
  fn: "getOwners()(address[])"
  is: ["0x0402dded94d0bea5dc5d5c51d8ff4705bb2149ef", "0x0080e79e5f53f7f0e9c186a849d6bd6f246c635f", "0x5de1f4c72148ff67fc3076b69ceb8251fc553c9f", "0x86c2917e56e32815c194f8bdd5edb9f25bcf4180", "0xd97e4fa145cecb3d642130a4ff0bae8a175e9c88"]
  says: "the owners of that Safe"
  for: [what, notes]
- id: "delegate-owner-1"
  code: "0x0402dded94d0bea5dc5d5c51d8ff4705bb2149ef"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "delegate-owner-2"
  code: "0x0080e79e5f53f7f0e9c186a849d6bd6f246c635f"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "delegate-owner-3"
  code: "0x5de1f4c72148ff67fc3076b69ceb8251fc553c9f"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "delegate-owner-4"
  code: "0x86c2917e56e32815c194f8bdd5edb9f25bcf4180"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "delegate-owner-5"
  code: "0xd97e4fa145cecb3d642130a4ff0bae8a175e9c88"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [what, notes]
- id: "owner-sent-0080"
  nonce: "0x0080e79e5f53f7f0e9c186a849d6bd6f246c635f"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "owner-sent-86c2"
  nonce: "0x86c2917e56e32815c194f8bdd5edb9f25bcf4180"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "owner-sent-d97e"
  nonce: "0xd97e4fa145cecb3d642130a4ff0bae8a175e9c88"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "upgrade-auth"
  source: "0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b"
  file: "contracts/vault/vault/VaultToken.sol"
  lines: [138, 140]
  has: "internal override onlyRole(UPGRADE_MANAGER)"
  says: "upgrades need UPGRADE_MANAGER"
  for: [notes]
- id: "upgrade-role"
  call: "0x0b804a3089795bc17a0f327f29531cddd0ea53d6"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x2529ee4dfbfaf403780dc8818428ad2ffd2d9e20e3305c49da1eab965811505b", "0xc0a7c631f50abaaab9942839720803e16a24172d"]
  is: true
  says: "the owner Safe holds UPGRADE_MANAGER"
  for: [notes]
- id: "project"
  call: "0x0b804a3089795bc17a0f327f29531cddd0ea53d6"
  fn: "name()(string)"
  is: "Zircuit Finance Vault Token: USDT"
  says: "the token names itself a Zircuit Finance vault token"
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
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFTUpgradeable.sol:116; both routes need three verifier keys and the 3-of-5 owner Safe can switch first; implementation verified; run minted the supply."
  claims: "0ad338f7546ffaaaaf3920b53894940e27c9a22dbccb6300d53eb846758401cf"
related: []
---

## What happens

This LayerZero bridge mints zvUSDT when a message from Base or Zircuit says so. Three forged verifier keys are enough, or three keys of its owner Safe, which can switch the verifiers first. Either way a quantum attacker mints zvUSDT at will.

## Evidence

- [Its code](https://etherscan.io/address/0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b#code) mints whatever amount a delivered message states.
- [Three keys of the Safe](https://etherscan.io/address/0xc0a7c631f50abaaab9942839720803e16a24172d) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Base through once a verifier with two keys and one more with one key sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt), test keys in the verifiers' place mint 0.9567 zvUSDT, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFTUpgradeable.sol line 116.

Peers are set for 2 chains, Base and Zircuit; each asks for one required verifier and one of two optional ones, three keys (routes). The run uses Base. Who can change it: 0xc0a7c631, the delegate and owner, a Safe that needs 3 of its 5 owners (delegate-code, delegate-threshold, delegate-owners), sets the verifiers (switch; refused from another account). That is three keys, the same as the route's three; three of its owners have sent transactions (owner-sent-0080, owner-sent-86c2, owner-sent-d97e).

The bridge mint has no cap, pause or rate limit. The Safe also holds UPGRADE_MANAGER and can upgrade the implementation (upgrade-auth, upgrade-role).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 965 bytes
- EIP-1967 implementation slot at block 26,740,000: 0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b
- EIP-1967 admin slot empty; the implementation has an upgrade function; owner() at block 26,740,000: 0xc0a7c631f50abaaab9942839720803e16a24172d
- the verified source of 0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b can upgrade: _authorizeUpgrade in VaultToken does not always revert
- Sourcify and Etherscan (a Similar Match only) for 0x0b804a3089795bc17a0f327f29531cddd0ea53d6: not verified; Etherscan shows only a Similar Match of 0x0080878c02eac855cb7c1f05d31c1c069c24a817, a lead
- Sourcify for 0x05fdb8a7deaade5e9ef0302421ebd8aabbcc961b: verified, name VaultToken
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Every v2 chain id of LayerZero's metadata read for a peer (routes): 30184 and 30303. The Base peer burns and mints; the Zircuit peer has no code, so its token() gave no answer (peers-held).
- Fewest keys: three, on either route, the same as the owner Safe's three keys (delegate, switch; routes).
- Guards: the bridge mint has no cap, pause or rate limit; the owner Safe holds UPGRADE_MANAGER and can upgrade (upgrade-auth, upgrade-role).

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd (#7565): every open route read; the front gives the fewest forged keys, the route's three or the owner Safe's three which can switch the verifiers first (#7194); project Zircuit Finance from the token's name.
