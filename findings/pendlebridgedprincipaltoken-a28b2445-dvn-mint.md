---
id: pendlebridgedprincipaltoken-a28b2445-dvn-mint
format: 2
title: Forged bridge messages mint PT-thBILL-27NOV2025-(ARB) without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0xa28b2445c8e1751733e75e6794971aeea4806f45'
  name: PendleBridgedPrincipalToken
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xa28b2445c8e1751733e75e6794971aeea4806f45#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e'
value:
  usd: 0
  whose: null
  basis: held
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Require a verifier that checks post-quantum signatures on every route, once one exists.
evidence_level: executed
checks:
- id: mint
  source: '0xa28b2445c8e1751733e75e6794971aeea4806f45'
  file: node_modules/@layerzerolabs/oft-evm/contracts/OFT.sol
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0xa28b2445c8e1751733e75e6794971aeea4806f45'
  fn: symbol()(string)
  is: PT-thBILL-27NOV2025-(ARB)
  says: the token's symbol
  for: [what]
- id: supply
  call: '0xa28b2445c8e1751733e75e6794971aeea4806f45'
  fn: totalSupply()(uint256)
  is: 4000000
  says: the supply the token reports is 4.000000 PT-thBILL-27NOV2025-(ARB)
  for: [evidence-3, notes]
- id: self-token
  call: '0xa28b2445c8e1751733e75e6794971aeea4806f45'
  fn: token()(address)
  is: '0xa28b2445c8e1751733e75e6794971aeea4806f45'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0xa28b2445c8e1751733e75e6794971aeea4806f45'
  fn: peers(uint32)(bytes32)
  args: [30110]
  is: '0x000000000000000000000000052babfeee62911d053804b0d5497344cffd4882'
  says: a sender is set for Arbitrum, so its messages are accepted
  for: [what, notes]
- id: peer-30367
  call: '0xa28b2445c8e1751733e75e6794971aeea4806f45'
  fn: peers(uint32)(bytes32)
  args: [30367]
  is: '0x000000000000000000000000c678d381bcda9e13b509b3548ece839cddbd5863'
  says: a sender is set for HyperEVM, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xa28b2445c8e1751733e75e6794971aeea4806f45', 30110]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Arbitrum counts
  for: [evidence-2, notes]
- id: library-30367
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xa28b2445c8e1751733e75e6794971aeea4806f45', 30367]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from HyperEVM counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000a28b2445c8e1751733e75e6794971aeea4806f45000000000000000000000000000000000000000000000000000000000000759e'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Arbitrum counts with 2 required verifiers, no optional one
  for: [what, evidence-2, justification]
- id: verifiers-30367
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000a28b2445c8e1751733e75e6794971aeea4806f45000000000000000000000000000000000000000000000000000000000000769f'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from HyperEVM counts with 2 required verifiers, no optional one
  for: [what, evidence-2, notes]
- id: quorum-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: signer-38027580-1
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0x0f1c93bd0615ff0c495d0eed0c57cc7cb37a0647']
  is: true
  says: one of the 2 signers of the quorum-2 verifier 0x38027580
  for: [what, notes]
- id: signer-38027580-2
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signers(address)(bool)
  args: ['0xa456953c79c10d853d5e2f44395dae363e267206']
  is: true
  says: one of the 2 signers of the quorum-2 verifier 0x38027580
  for: [what, notes]
- id: size-38027580
  call: '0x380275805876ff19055ea900cdb2b46a94ecf20d'
  fn: signerSize()(uint64)
  is: 2
  says: its signer set is exactly 2
  for: [what, notes]
- id: signer-589dedbd-1
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x03429038953855beec609022284894049746c164']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: signer-589dedbd-2
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x238fc6e3ffa0615925c96b23633f446881978ab5']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: signer-589dedbd-3
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x9b16cf4574c8e1084a3b38c9d8da3631bb200190']
  is: true
  says: one of the 3 signers of the quorum-2 verifier 0x589dedbd
  for: [what, notes]
- id: size-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signerSize()(uint64)
  is: 3
  says: its signer set is exactly 3
  for: [what, notes]
- id: not-0f1c-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x0f1c93bd0615ff0c495d0eed0c57cc7cb37a0647']
  is: false
  says: a signer of 0x38027580 is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-a456-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0xa456953c79c10d853d5e2f44395dae363e267206']
  is: false
  says: a signer of 0x38027580 is not a signer of 0x589dedbd
  for: [what, notes]
- id: dvn-ecdsa-589dedbd
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 91
  has: ECDSA.tryRecover(messageDigest, signature);
  says: each verifier recovers its signers with ECDSA
  for: [what, notes]
- id: dvn-duplicates-589dedbd
  source: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  file: contracts/uln/dvn/MultiSig.sol
  line: 94
  has: if (currentSigner <= lastSigner) return (false, Errors.DuplicatedSigner);
  says: 'a verifier quorum counts distinct signers: the same key cannot sign twice'
  for: [what, notes]
- id: delegate
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: delegates(address)(address)
  args: ['0xa28b2445c8e1751733e75e6794971aeea4806f45']
  is: '0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000a28b2445c8e1751733e75e6794971aeea4806f45000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759e0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000a28b2445c8e1751733e75e6794971aeea4806f45000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c2000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000759e0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000f00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001200000000000000000000000000000000000000000000000000000000000000002000000000000000000000000380275805876ff19055ea900cdb2b46a94ecf20d000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-code
  code: '0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e'
  is: contract
  says: that account is a contract
  for: [notes]
- id: proxy-implementation
  storage: '0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x938f5b36b6f81220378cf1b442a58d08f854d018'
  says: it is a proxy whose implementation is the PendleGovernanceProxy
  for: [notes]
- id: proxy-aggregate
  source: '0x938f5b36b6f81220378cf1b442a58d08f854d018'
  file: lib/pendle-core-v2/contracts/offchain-helpers/PendleGovernanceProxy.sol
  line: 52
  has: function aggregate(Call[] calldata calls) external payable onlyAdmin returns (bytes[] memory) {
  says: the proxy lets its admin make arbitrary calls through aggregate
  for: [justification, notes]
- id: proxy-admin-gate
  source: '0x938f5b36b6f81220378cf1b442a58d08f854d018'
  file: lib/pendle-core-v2/contracts/offchain-helpers/PendleGovernanceProxy.sol
  line: 44
  has: 'require(hasRole(DEFAULT_ADMIN_ROLE, msg.sender), "PGP: n/a");'
  says: only an account with the default admin role may call aggregate
  for: [justification, notes]
- id: proxy-admin-safe
  call: '0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e'
  fn: hasRole(bytes32,address)(bool)
  args: ['0x0000000000000000000000000000000000000000000000000000000000000000', '0x8119ec16f0573b7dac7c0cb94eb504fb32456ee1']
  is: true
  says: the default admin role is held by the Safe 0x8119ec16
  for: [justification, action, notes]
- id: safe-threshold
  call: '0x8119ec16f0573b7dac7c0cb94eb504fb32456ee1'
  fn: getThreshold()(uint256)
  is: 3
  says: the admin Safe needs 3 of its 5 owners
  for: [notes]
- id: safe-owners
  call: '0x8119ec16f0573b7dac7c0cb94eb504fb32456ee1'
  fn: getOwners()(address[])
  is: ['0x231fc5b039d66ba234cb90357082bf16be79b17c', '0x7bd456937104ca5efffbd895ccbba52421021c29', '0x9ce6de7ec862e25a515aa0d8ecfbbbb2daa8e0fb', '0x38ab4a7dea2753757f29fe6d10280df2c42abe27', '0xf517364727fcc764d58ddf4e53280874a4d0c476']
  says: its five owners
  for: [notes]
- id: safe-nonce
  call: '0x8119ec16f0573b7dac7c0cb94eb504fb32456ee1'
  fn: nonce()(uint256)
  is: 819
  says: transactions the Safe has sent
  for: [notes]
- id: owner-sent-1
  nonce: '0x231fc5b039d66ba234cb90357082bf16be79b17c'
  min: 1
  says: 'transactions 0x231fc5b0 has sent: one of the admin Safe keys'
  for: [notes]
- id: owner-sent-2
  nonce: '0x7bd456937104ca5efffbd895ccbba52421021c29'
  min: 1
  says: 'transactions 0x7bd45693 has sent: one of the admin Safe keys'
  for: [notes]
- id: owner-sent-3
  nonce: '0x9ce6de7ec862e25a515aa0d8ecfbbbb2daa8e0fb'
  min: 1
  says: 'transactions 0x9ce6de7e has sent: one of the admin Safe keys'
  for: [notes]
- id: owner-sent-4
  nonce: '0x38ab4a7dea2753757f29fe6d10280df2c42abe27'
  min: 1
  says: 'transactions 0x38ab4a7d has sent: one of the admin Safe keys'
  for: [notes]
- id: owner-sent-5
  nonce: '0xf517364727fcc764d58ddf4e53280874a4d0c476'
  min: 1
  says: 'transactions 0xf5173647 has sent: one of the admin Safe keys'
  for: [notes]
- id: owner
  call: '0xa28b2445c8e1751733e75e6794971aeea4806f45'
  fn: owner()(address)
  is: '0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e'
  says: the owner, who sets the senders and the delegate
  for: [notes]
- id: run
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt
  says: 'the run on a fork: minted with test keys, and refused with one verifier missing'
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/MintersBelow40.t.sol
  says: the test that made it
  for: [evidence-3, notes]
- id: peers-read
  ref: https://github.com/skylenet/pq-chain-analysis/blob/f850653da524d7dc3db21f64557ffd3f7a886d5f/minter-peers-7613/README.md
  says: 'peers read on their own chains: the Arbitrum peer locks 8.3 PT-thBILL, far under $1M; the HyperEVM peer holds none'
  for: [notes]
sources:
- who: CPerezz:helper-01a2b9b9, Claude
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews:
- who: "skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Both routes read with four verifier keys, the admin Safe's three keys can switch first, and every check re-ran ok at block 26,740,000."
  claims: "83b738e2381d7011d0c4686e71c8b7bbf0131c005df2d5bf15d0e80c70dc2032"
related: []
---

## What happens

This LayerZero bridge mints PT-thBILL-27NOV2025-(ARB) from Arbitrum or HyperEVM. Four forged verifier keys are enough on either route, or three keys of the owner Safe 0x8119ec16, which administers the PendleGovernanceProxy that owns the token and can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0xa28b2445c8e1751733e75e6794971aeea4806f45#code) mints whatever amount a delivered message states.
- [Its owner](https://etherscan.io/address/0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e) is a PendleGovernanceProxy whose admin is the [Safe 0x8119ec16](https://etherscan.io/address/0x8119ec16f0573b7dac7c0cb94eb504fb32456ee1) (3 of 5); the proxy can call the endpoint as delegate. [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 4 PT-thBILL-27NOV2025-(ARB), the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

Peers are set for 2 chains, Arbitrum and HyperEVM; each asks for two required verifiers (0x38027580 quorum 2 of its 2 signers and 0x589dedbd quorum 2 of its 3: four keys), and they share no signer. The run uses Arbitrum. Who can change it: the owner and endpoint delegate is the contract 0x2ad631f7, a proxy to PendleGovernanceProxy 0x938f5b36. Its admin role is held by the Safe 0x8119ec16 (3 of 5 owners, nonce 819); through aggregate the proxy makes arbitrary calls, including the endpoint's setConfig (switch from the proxy; refused from another account). Three keys of the Safe are fewer than the routes' four.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 16,366 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e
- Sourcify for 0xa28b2445c8e1751733e75e6794971aeea4806f45: verified, name PendleBridgedPrincipalToken
- Sourcify for 0x2ad631f72fb16d91c4953a7f4260a97c2fe2f31e: verified, name Proxy; implementation slot 0x938f5b36b6f81220378cf1b442a58d08f854d018 (PendleGovernanceProxy)
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: three, through the team's own admin Safe. The owner and delegate 0x2ad631f7 is a PendleGovernanceProxy; its default admin role is the Safe 0x8119ec16 (3 of 5 owners, nonce 819), whose five owners have all sent transactions. The routes need four (0x38027580 quorum 2 plus 0x589dedbd quorum 2).
- Peers on other chains (peers-read): the Arbitrum peer 0x052babfe is an adapter whose token() is 0x5a791652 (PT-thBILL-27NOV2025) and it holds 8.3 PT in a lockbox, far under $1M; the HyperEVM peer 0xc678d381 is the token itself and holds none. `value.basis` stays held.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the three keys of the admin Safe; peers scanned.
