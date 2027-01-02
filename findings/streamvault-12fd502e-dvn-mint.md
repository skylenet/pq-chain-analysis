---
id: streamvault-12fd502e-dvn-mint
format: 2
title: "Forged bridge messages mint xBTC without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  name: "StreamVault"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x12fd502e2052cafb41eccc5b596023d9978057d6#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x14bcd9da052cdc6fe0b9446d5a616d5b7b4d4550"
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
  source: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  file: "src/layerzero/OFT.sol"
  line: 95
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  fn: "symbol()(string)"
  is: "xBTC"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  fn: "totalSupply()(uint256)"
  is: 11769159966
  says: "the supply here is 117 xBTC"
  for: [evidence-3, notes]
- id: "peer"
  call: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  fn: "peers(uint32)(bytes32)"
  args: [30102]
  is: "0x000000000000000000000000a791082be08b890792c558f1292ac4a2dad21920"
  says: "a sender is set for BNB Chain, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0x12fd502e2052cafb41eccc5b596023d9978057d6", 30102]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from BNB Chain counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa900000000000000000000000012fd502e2052cafb41eccc5b596023d9978057d60000000000000000000000000000000000000000000000000000000000007596"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from BNB Chain counts with four required verifiers, no optional one"
  for: [what, evidence-2, justification]
- id: "quorum-38027580"
  call: "0x380275805876ff19055ea900cdb2b46a94ecf20d"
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
  args: ["0x12fd502e2052cafb41eccc5b596023d9978057d6"]
  is: "0x7447b12786116c3e2b92f5aa5476eeef7f35bf8b"
  says: "this account may change the verifiers"
  for: [what, evidence-2, justification, action, notes]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f9000000000000000000000000012fd502e2052cafb41eccc5b596023d9978057d6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x7447b12786116c3e2b92f5aa5476eeef7f35bf8b"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [what, evidence-2, justification, action, notes]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f9000000000000000000000000012fd502e2052cafb41eccc5b596023d9978057d6000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, notes]
- id: "delegate-key"
  code: "0x7447b12786116c3e2b92f5aa5476eeef7f35bf8b"
  is: "empty"
  says: "that account is a plain key"
  for: [what, evidence-2, justification, action, notes]
- id: "delegate-sent"
  nonce: "0x7447b12786116c3e2b92f5aa5476eeef7f35bf8b"
  min: 644
  says: "transactions it has sent"
  for: [what, evidence-2, justification, action, notes]
- id: "owner"
  call: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  fn: "owner()(address)"
  is: "0x14bcd9da052cdc6fe0b9446d5a616d5b7b4d4550"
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
  code: "0x14bcd9da052cdc6fe0b9446d5a616d5b7b4d4550"
  is: "contract"
  says: "the owner is a Safe"
  for: [notes]
- id: "owner-threshold"
  call: "0x14bcd9da052cdc6fe0b9446d5a616d5b7b4d4550"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "it is a Safe that needs 3 of its 5 owners"
  for: [notes]
- id: "owner-owners"
  call: "0x14bcd9da052cdc6fe0b9446d5a616d5b7b4d4550"
  fn: "getOwners()(address[])"
  is: ["0xf57fdac97d50d58d092fca367e710a5c50d65146", "0x8336f299a91a453b970e92a626ef89dd4d627c92", "0x53d10544b04b6860e7f15e806f8d915e4cb92de6", "0x40e6f00b065ac26288870fb24e8a82f3c0ad2c56", "0x2278a9463774fc0b538b7d52087a00405ca9e1ac"]
  says: "the Safe's five owners"
  for: [notes]
- id: "owner-sent-8336"
  nonce: "0x8336f299a91a453b970e92a626ef89dd4d627c92"
  min: 1
  says: "transactions this owner has sent"
  for: [notes]
- id: "owner-sent-53d1"
  nonce: "0x53d10544b04b6860e7f15e806f8d915e4cb92de6"
  min: 122
  says: "transactions this owner has sent"
  for: [notes]
- id: "owner-sent-40e6"
  nonce: "0x40e6f00b065ac26288870fb24e8a82f3c0ad2c56"
  min: 37
  says: "transactions this owner has sent"
  for: [notes]
- id: "owner-sent-2278"
  nonce: "0x2278a9463774fc0b538b7d52087a00405ca9e1ac"
  min: 1144
  says: "transactions this owner has sent"
  for: [notes]
- id: "set-delegate"
  call: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x14bcd9da052cdc6fe0b9446d5a616d5b7b4d4550"
  is: "0x"
  says: "from the owner, naming a new delegate passes"
  for: [notes]
- id: "set-delegate-other"
  call: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it is refused"
  for: [notes]
- id: "set-delegate-source"
  source: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  file: "node_modules/@layerzerolabs/oapp-evm/contracts/oapp/OAppCore.sol"
  line: 80
  has: "function setDelegate(address _delegate) public onlyOwner"
  says: "the owner names the endpoint delegate"
  for: [notes]
- id: "cap"
  source: "0x12fd502e2052cafb41eccc5b596023d9978057d6"
  file: "src/StreamVault.sol"
  line: 285
  has: "if (totalWithStakedAmount > _vaultParams.cap) revert CapExceeded();"
  says: "the vault's cap limits staking, not the bridge mint"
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
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:95; weakest routes need three verifier keys and the delegate (plain key, nonce 644) can switch first; run minted the supply; no lockbox or duplicate."
  claims: "f57356e6b1f7538344333863deed0b387e4d66b1201ab971b7c496a09b126055"
related: []
---

## What happens

This LayerZero bridge mints xBTC when a message from another chain says so. Three forged verifier keys on its Polygon route are enough, or one forged key of its delegate, which can switch the verifiers first. Either way a quantum attacker mints xBTC at will.

## Evidence

- [Its code](https://etherscan.io/address/0x12fd502e2052cafb41eccc5b596023d9978057d6#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x7447b12786116c3e2b92f5aa5476eeef7f35bf8b) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Polygon through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt), test keys in the verifiers' place mint 117 xBTC, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 95.

Peers are set for 14 chains; eight routes ask for two verifiers, three keys (Polygon, Linea, Sei, Sonic, Hyperliquid, Plume Phoenix, Katana and Plasma), and six for four verifiers, six keys (BNB Chain, Avalanche, Arbitrum, Optimism, Base and Berachain) (routes). The run uses BNB Chain. Who can change it: 0x7447b127, the delegate, a plain key that has sent 644 transactions, sets the verifiers (switch; refused from another account). That is one key, fewer than the weakest route's three. The owner 0x14bcd9da is a Safe that needs 3 of its 5 owners (owner-code, owner-threshold, owner-owners); it sets the senders and can name a new delegate with three keys (set-delegate; refused from another account), the same as the weakest route.

The bridge mint has no cap, pause or rate limit; the vault's cap limits staking, not the bridge mint (cap).

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 18,488 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x14bcd9da052cdc6fe0b9446d5a616d5b7b4d4550
- Sourcify for 0x12fd502e2052cafb41eccc5b596023d9978057d6: verified, name StreamVault
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Every v2 chain id of LayerZero's metadata read for a peer (routes): 30102, 30106, 30109, 30110, 30111, 30183, 30184, 30280, 30332, 30362, 30367, 30370, 30375 and 30383. Each peer is an OFT that is its own token and burns and mints; none holds xBTC (peers-held).
- Fewest keys: three, through Polygon (or Linea, Sei, Sonic, Hyperliquid, Plume Phoenix, Katana, Plasma); the delegate's one key is fewer (delegate, switch).
- Guards: the bridge mint has no cap, pause or rate limit; the vault's cap limits staking (cap).

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd (#7565): every open route read; the front gives the fewest forged keys, the weakest route's three or the delegate's one key which can switch the verifiers first (#7194).
