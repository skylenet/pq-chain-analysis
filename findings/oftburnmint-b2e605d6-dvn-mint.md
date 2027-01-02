---
id: oftburnmint-b2e605d6-dvn-mint
format: 2
title: "Forged bridge messages mint USDX without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xb2e605d64d3a5c7aca48d98c9da7965b98172837"
  name: "OFTBurnMint"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xb2e605d64d3a5c7aca48d98c9da7965b98172837#code
  proxy_of: "0x2a0412fe533b3917a4d68c98e9a9e1d3a86cc52c"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0xeec6f7554a673e7a85712d2c387e61ac659c599d"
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
  source: "0x2a0412fe533b3917a4d68c98e9a9e1d3a86cc52c"
  file: "@layerzerolabs/oft-upgradeable-evm-contracts/contracts/extended/OFTBurnMintExtendedRBACUpgradeable.sol"
  line: 131
  has: "_mint(creditTo, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "token"
  call: "0xb2e605d64d3a5c7aca48d98c9da7965b98172837"
  fn: "token()(address)"
  is: "0xaa0ccf4b735c7802a35fe9ea0b6acb16c7f58ef2"
  says: "the token this adapter mints"
  for: [what]
- id: "symbol"
  call: "0xaa0ccf4b735c7802a35fe9ea0b6acb16c7f58ef2"
  fn: "symbol()(string)"
  is: "USDX"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xaa0ccf4b735c7802a35fe9ea0b6acb16c7f58ef2"
  fn: "totalSupply()(uint256)"
  is: 1375000
  says: "the supply here is 1.375 USDX"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xb2e605d64d3a5c7aca48d98c9da7965b98172837"
  fn: "peers(uint32)(bytes32)"
  args: [30168]
  is: "0x0249cdb19feb9ac184516bbd3b9b7c5daca76514deaadc51733ad858334f6253"
  says: "a sender is set for Solana, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xb2e605d64d3a5c7aca48d98c9da7965b98172837", 30168]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", false]
  says: "the library that decides whether a message from Solana counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000b2e605d64d3a5c7aca48d98c9da7965b9817283700000000000000000000000000000000000000000000000000000000000075d8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b00000000000000000000000090569665ec326a6f45b4002cca6a2669960066cc0000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Solana counts with two required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-589dedbd"
  call: "0x589dedbd617e0cbcb916a9223f4d1300c294236b"
  fn: "quorum()(uint64)"
  is: 2
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "quorum-90569665"
  call: "0x90569665ec326a6f45b4002cca6a2669960066cc"
  fn: "quorum()(uint64)"
  is: 1
  says: "signatures this verifier needs of its own ECDSA signers"
  for: [what, notes]
- id: "delegate"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "delegates(address)(address)"
  args: ["0xb2e605d64d3a5c7aca48d98c9da7965b98172837"]
  is: "0xefcc67e01cac823907e78d0b1e8d755d60dfff34"
  says: "this account may change the verifiers"
  for: [justification, action]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000b2e605d64d3a5c7aca48d98c9da7965b98172837000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b00000000000000000000000090569665ec326a6f45b4002cca6a2669960066cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0xefcc67e01cac823907e78d0b1e8d755d60dfff34"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [justification, action]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000b2e605d64d3a5c7aca48d98c9da7965b98172837000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075d80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b00000000000000000000000090569665ec326a6f45b4002cca6a2669960066cc0000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [notes]
- id: "delegate-key"
  code: "0xefcc67e01cac823907e78d0b1e8d755d60dfff34"
  is: "empty"
  says: "that account is a plain key"
  for: [notes]
- id: "delegate-sent"
  nonce: "0xefcc67e01cac823907e78d0b1e8d755d60dfff34"
  min: 41
  says: "transactions it has sent"
  for: [notes]
- id: "run"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt"
  says: "the run on a fork: minted with test keys, and refused with one verifier missing"
  for: [what, evidence-3, justification, notes]
- id: "run-test"
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/MintersBelow42.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: "proxy-admin"
  code: "0xeec6f7554a673e7a85712d2c387e61ac659c599d"
  is: "contract"
  says: "the proxy admin is a contract"
  for: [notes]
- id: "proxy-admin-owner"
  call: "0xeec6f7554a673e7a85712d2c387e61ac659c599d"
  fn: "owner()(address)"
  is: "0xefcc67e01cac823907e78d0b1e8d755d60dfff34"
  says: "the proxy admin is owned by the delegate"
  for: [notes]
- id: "routes"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "every open route's verifier set and the fewest keys each app needs"
  for: [what, notes]
- id: "peers"
  ref: "https://github.com/skylenet/pq-chain-analysis/blob/ed46811d6f1c90cd7a3381de83a8a6a357df7758/minter-routes-7622/README.md"
  says: "the Solana store is Native with tvl 0.000253 USDX of fees; the Morph peer holds 0 USDX"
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
  note: "tools/verify_card.py, another model, from --prepare: All checks re-read at block 26,740,000: both routes need three keys, the delegate 0xefcc67e0 is one plain key that also owns the proxy admin, and nothing is locked."
  claims: "d649c45ac4749f6be11ffc389a6c453d176a68a67de6fdc082e90fc5f6be0581"
related: []
---


## What happens

This LayerZero bridge mints USDX on a message from Solana or Morph. Three forged verifier keys are enough, or one forged key of the delegate 0xefcc67e0, a plain key that also owns the proxy admin, which can switch the verifiers first. Either way a quantum attacker mints USDX at will.

## Evidence

- [Its code](https://etherscan.io/address/0x2a0412fe533b3917a4d68c98e9a9e1d3a86cc52c#code) mints whatever amount a delivered message states.
- [One key](https://etherscan.io/address/0xefcc67e01cac823907e78d0b1e8d755d60dfff34) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Solana through once two verifiers have signed it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c0489e78684c364830b8bd9df3352384f7368fdd/message-minters-below-42/run-1.txt), test keys in the verifiers' place mint 1.375 USDX, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The adapter then checks the sender it has on file for that chain and mints at OFTBurnMintExtendedRBACUpgradeable.sol line 131.

Peers are set for 2 chains, Solana and Morph; the run uses Solana. Both routes need three keys: two required verifiers (589dedbd quorum 2, 90569665 quorum 1). Who can change it: 0xefcc67e0, a plain account that has sent 41 transactions, is the delegate and sets the verifiers; it also owns the proxy admin 0xeec6f755 (proxy-admin, proxy-admin-owner).

A shorter way in: one forged key of the delegate switches the verifiers at once, fewer than the three the verifiers need (switch).

Where forged USDX could go: the Solana OFT Store is a Native store that burns and mints, its escrow does not exist and tvl is 0.000253 USDX of fees; the Morph peer holds 0 USDX. Nothing is locked.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 834 bytes
- EIP-1967 implementation slot at block 26,740,000: 0x2a0412fe533b3917a4d68c98e9a9e1d3a86cc52c
- EIP-1967 admin slot at block 26,740,000: 0xeec6f7554a673e7a85712d2c387e61ac659c599d
- Etherscan for 0xb2e605d64d3a5c7aca48d98c9da7965b98172837: verified, name TransparentUpgradeableProxy
- Sourcify for 0x2a0412fe533b3917a4d68c98e9a9e1d3a86cc52c: verified, name OFTBurnMint
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Routes read at block 26,740,000: Solana and Morph, each three keys (peer, library, verifiers, quorum-589dedbd, quorum-90569665, routes); the delegate 0xefcc67e0 needs one key and owns the proxy admin (delegate, switch, proxy-admin-owner).
- Peers on other chains (peers): the Solana OFT Store is a Native store whose escrow account does not exist (tvl 0.000253 USDX); the Morph peer holds 0 USDX.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: front corrected: three forged verifier keys on Solana or Morph, or one forged key of the delegate 0xefcc67e0, which can switch the verifiers first (#7194, #7528).
