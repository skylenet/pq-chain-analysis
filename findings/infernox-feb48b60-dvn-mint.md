---
id: infernox-feb48b60-dvn-mint
format: 2
title: "Forged bridge messages mint INFX without backing"
status: confirmed
severity: MEDIUM
justification: "Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  name: "INFERNOX"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x9b9e7e3beeade25c623cc0d274d9d700c1c30481"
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
  source: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  file: "lib/devtools/packages/oft-evm/contracts/OFT.sol"
  line: 85
  has: "_mint(_to, _amountLD);"
  says: "a delivered transfer mints the amount the message states"
  for: [what, evidence-1]
- id: "symbol"
  call: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  fn: "symbol()(string)"
  is: "INFX"
  says: "the token's symbol"
  for: [what]
- id: "supply"
  call: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  fn: "totalSupply()(uint256)"
  is: 72701461467578438962309851043
  says: "the supply here is 72,701,461,467 INFX"
  for: [evidence-3, notes]
- id: "peer"
  call: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  fn: "peers(uint32)(bytes32)"
  args: [30184]
  is: "0x0000000000000000000000004e4e53937985a5ce7d0935cf914106ca3b304726"
  says: "a sender is set for Base, so its messages are accepted"
  for: [what, notes]
- id: "library"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  fn: "getReceiveLibrary(address,uint32)(address,bool)"
  args: ["0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd", 30184]
  is: ["0xc02ab410f0734efa3f14628780e6e695156024c2", true]
  says: "the library that decides whether a message from Base counts"
  for: [evidence-2, notes]
- id: "verifiers"
  call: "0xc02ab410f0734efa3f14628780e6e695156024c2"
  data: "0x43ea4fa9000000000000000000000000feb48b600fb9bb991b2fa27ff30e783d88593ebd00000000000000000000000000000000000000000000000000000000000075e8"
  is: "0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  says: "a message from Base counts with four required verifiers, no optional one"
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
  args: ["0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"]
  is: "0x3df4b59440a23773a0b251db66cc4dae8f78902e"
  says: "this account may change the verifiers"
  for: [what, evidence-2, justification, action, notes]
- id: "switch"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000feb48b600fb9bb991b2fa27ff30e783d88593ebd000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x3df4b59440a23773a0b251db66cc4dae8f78902e"
  is: "0x"
  says: "called by that account, the endpoint takes a list of verifiers for this route"
  for: [what, evidence-2, justification, action, notes]
- id: "switch-other"
  call: "0x1a44076050125825900e736c501f859c50fe728c"
  data: "0x6dbd9f90000000000000000000000000feb48b600fb9bb991b2fa27ff30e783d88593ebd000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075e80000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000004000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b000000000000000000000000a4fe5a5b9a846458a70cd0748228aed3bf65c2cd000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba50000000000000000000000000000000000000000000000000000000000000000"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it refuses"
  for: [what, notes]
- id: "delegate-key"
  code: "0x3df4b59440a23773a0b251db66cc4dae8f78902e"
  is: "empty"
  says: "that account is a plain key"
  for: [what, evidence-2, justification, action, notes]
- id: "delegate-sent"
  nonce: "0x3df4b59440a23773a0b251db66cc4dae8f78902e"
  min: 23
  says: "transactions it has sent"
  for: [what, evidence-2, justification, action, notes]
- id: "owner"
  call: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  fn: "owner()(address)"
  is: "0x9b9e7e3beeade25c623cc0d274d9d700c1c30481"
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
  code: "0x9b9e7e3beeade25c623cc0d274d9d700c1c30481"
  is: "contract"
  says: "the owner is a Safe"
  for: [notes]
- id: "owner-threshold"
  call: "0x9b9e7e3beeade25c623cc0d274d9d700c1c30481"
  fn: "getThreshold()(uint256)"
  is: 1
  says: "it is a Safe that needs 1 of its 4 owners"
  for: [notes]
- id: "owner-owners"
  call: "0x9b9e7e3beeade25c623cc0d274d9d700c1c30481"
  fn: "getOwners()(address[])"
  is: ["0xd16eca4e4f6626a2abceebdcea9ebff20d46aeb8", "0x06f49b09915721bf22efed246e49f33c8c076309", "0x2389dabbe2b92ed4e46b9d52a9a1ddbe691d062a", "0xf35388fd619a458cd1530e7575127ed2eee80503"]
  says: "the Safe's four owners"
  for: [notes]
- id: "owner-owner-1"
  code: "0xd16eca4e4f6626a2abceebdcea9ebff20d46aeb8"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [notes]
- id: "owner-owner-2"
  code: "0x06f49b09915721bf22efed246e49f33c8c076309"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [notes]
- id: "owner-owner-3"
  code: "0x2389dabbe2b92ed4e46b9d52a9a1ddbe691d062a"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [notes]
- id: "owner-owner-4"
  code: "0xf35388fd619a458cd1530e7575127ed2eee80503"
  is: "empty"
  says: "this owner is a plain ECDSA key"
  for: [notes]
- id: "owner-sent-d16e"
  nonce: "0xd16eca4e4f6626a2abceebdcea9ebff20d46aeb8"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "owner-sent-06f4"
  nonce: "0x06f49b09915721bf22efed246e49f33c8c076309"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "owner-sent-2389"
  nonce: "0x2389dabbe2b92ed4e46b9d52a9a1ddbe691d062a"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "owner-sent-f353"
  nonce: "0xf35388fd619a458cd1530e7575127ed2eee80503"
  min: 1
  says: "transactions this owner has sent, so its public key is on chain"
  for: [what, notes]
- id: "set-delegate"
  call: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x9b9e7e3beeade25c623cc0d274d9d700c1c30481"
  is: "0x"
  says: "from the owner, naming a new delegate passes"
  for: [notes]
- id: "set-delegate-other"
  call: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  data: "0xca5eb5e10000000000000000000000001111111111111111111111111111111111111111"
  from: "0x1111111111111111111111111111111111111111"
  reverts: true
  says: "from another account it is refused"
  for: [notes]
- id: "set-delegate-source"
  source: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  file: "lib/devtools/packages/oapp-evm/contracts/oapp/OAppCore.sol"
  line: 80
  has: "function setDelegate(address _delegate) public onlyOwner"
  says: "the owner names the endpoint delegate"
  for: [notes]
- id: "burn-mint"
  source: "0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd"
  file: "src/core/InfernoX.sol"
  line: 139
  has: "function mintInfernoXwithInferno(uint256 amount) external nonReentrant"
  says: "the token mints 1:1 for INFERNO burned, a public path"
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
  note: "tools/verify_card.py, another model, from --prepare: Mint at OFT.sol:85; Base route needs six verifier keys and the delegate (plain key, nonce 23) can switch first; run minted the supply; no lockbox or duplicate."
  claims: "03f2bfd29397023ec69c079ff97289b6d8f58512c03983b214ff51c170079f5c"
related: []
---

## What happens

This LayerZero bridge mints INFX when a message from Base says so. Six forged verifier keys are enough, or one forged key of its delegate, which can switch the verifiers first. Either way a quantum attacker mints INFX at will.

## Evidence

- [Its code](https://etherscan.io/address/0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd#code) mints whatever amount a delivered message states.
- [One plain key](https://etherscan.io/address/0x3df4b59440a23773a0b251db66cc4dae8f78902e) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Base through once four verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/2b439e3bcb24a5832811977dcffcbafccd52c809/message-minters-below-33/run-1.txt), test keys in the verifiers' place mint 72,701,461,467 INFX, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

A sender is set for one chain, Base; it asks for four verifiers, six keys (routes). The run uses Base. Who can change it: 0x3df4b594, the delegate, a plain key that has sent 23 transactions, sets the verifiers (switch; refused from another account). That is one key, fewer than the route's six. The owner 0x9b9e7e3b is a Safe that needs 1 of its 4 owners (owner-code, owner-threshold, owner-owners); it sets the senders and can name a new delegate with one key of its owners (set-delegate; refused from another account), and all four owners have sent transactions (owner-sent-d16e, owner-sent-06f4, owner-sent-2389, owner-sent-f353).

The bridge mint has no cap, pause or rate limit. The token also mints 1:1 for burned INFERNO through a public function (burn-mint); that is not a forged message.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 18,621 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x9b9e7e3beeade25c623cc0d274d9d700c1c30481
- Sourcify for 0xfeb48b600fb9bb991b2fa27ff30e783d88593ebd: verified, name INFERNOX
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: a pause by the team.
- Every v2 chain id of LayerZero's metadata read for a peer (routes): 30184 only. Its peer on Base is the token itself and burns and mints; none holds INFX (peers-held).
- Fewest keys: six, on the Base route (routes); the delegate's one key, or one key of the owner Safe's owners, is fewer (delegate, switch, owner-code, owner-threshold).
- Guards: the bridge mint has no cap, pause or rate limit; the token also mints 1:1 for burned INFERNO (burn-mint).

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d650-2443-70b4-8e45-3f32b172b8cd (#7565): every open route read; the front gives the fewest forged keys, the route's six or the delegate's one key which can switch the verifiers first (#7194).
