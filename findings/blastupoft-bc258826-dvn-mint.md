---
id: blastupoft-bc258826-dvn-mint
format: 2
title: Forged bridge messages mint TBLASTUP without backing
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint tokens at will; a setting switches verifiers, but none resists a quantum computer.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80'
  name: BlastUPOFT
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x0141a079703d3c4b8f89a0268c1e4901492f14c2'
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
  source: '0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80'
  file: node_modules/@layerzerolabs/lz-evm-oapp-v2/contracts/oft/OFT.sol
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80'
  fn: symbol()(string)
  is: TBLASTUP
  says: the token's symbol
  for: [what]
- id: supply
  call: '0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80'
  fn: totalSupply()(uint256)
  is: 999860000000000000000
  says: the supply the token reports is 999.860000 TBLASTUP
  for: [evidence-3, notes]
- id: self-token
  call: '0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80'
  fn: token()(address)
  is: '0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80'
  fn: peers(uint32)(bytes32)
  args: [30243]
  is: '0x0000000000000000000000007f7d415b9850cb4962ab08353703afbb5d2d7ca4'
  says: a sender is set for Blast, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80', 30243]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', true]
  says: the library that decides whether a message from Blast counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa9000000000000000000000000bc25882610c8ab4e05fbf5c593ddfefe6e373c800000000000000000000000000000000000000000000000000000000000007623'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  says: a message from Blast counts with 1 required verifiers, no optional one
  for: [what, evidence-2, justification]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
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
  args: ['0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80']
  is: '0x0141a079703d3c4b8f89a0268c1e4901492f14c2'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000bc25882610c8ab4e05fbf5c593ddfefe6e373c80000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076230000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x0141a079703d3c4b8f89a0268c1e4901492f14c2'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f90000000000000000000000000bc25882610c8ab4e05fbf5c593ddfefe6e373c80000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000076230000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001400000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-code
  code: '0x0141a079703d3c4b8f89a0268c1e4901492f14c2'
  is: delegation
  target: '0x63c0c19a282a1b52b07dd5a65b58948a07dae32b'
  says: that account is a key with an EIP-7702 delegation
  for: [notes]
- id: delegate-sent
  nonce: '0x0141a079703d3c4b8f89a0268c1e4901492f14c2'
  min: 108
  says: transactions it has sent
  for: [notes]
- id: owner
  call: '0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80'
  fn: owner()(address)
  is: '0x0141a079703d3c4b8f89a0268c1e4901492f14c2'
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
  says: 'every peer set on Ethereum at the block, read on its own chain: the Blast peer locks 999.86 TBLASTUP, far under $1M'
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
  note: "tools/verify_card.py, another model, from --prepare: One Blast route read with two keys, the owner's one key switches first, and every check re-ran ok at block 26,740,000."
  claims: "2f03d882f53ecb7ea1db528f7a5800a75355c561c2d5505780866e33be0e4d81"
related: []
---

## What happens

This LayerZero bridge mints TBLASTUP when a message from Blast says so. Two forged verifier keys of its one verifier are enough, or one key of the owner 0x0141a079, which is also the delegate and can switch the verifiers first.

## Evidence

- [Its code](https://etherscan.io/address/0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80#code) mints whatever amount a delivered message states.
- [One key with an EIP-7702 delegation](https://etherscan.io/address/0x0141a079703d3c4b8f89a0268c1e4901492f14c2) may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from Blast through once two keys of one verifier sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys in the verifiers' place mint 999 TBLASTUP, the whole supply here again; one verifier short, the message is refused.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. The token then checks the sender it has on file for that chain and mints at OFT.sol line 85.

A sender is set for one chain, Blast; the route asks for one required verifier (0x589dedbd, quorum 2 of its 3 signers: two keys). Who can change it: 0x0141a079, a key with an EIP-7702 delegation that has sent 108 transactions, is the owner and the endpoint delegate (switch; refused from another account), and one key of it is fewer than the route's two.

Rating: that is one setting, but no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 12,525 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,740,000: 0x0141a079703d3c4b8f89a0268c1e4901492f14c2
- Sourcify for 0xbc25882610c8ab4e05fbf5c593ddfefe6e373c80: verified, name BlastUPOFT
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the contract itself holds. The run minted the supply again; what the tokens would sell for was not measured.
- Refused in the run: the same message with one verifier missing.
- Not run: the other routes, and a pause by the team.
- Fewest keys: one. 0x0141a079, the owner and delegate (a key with an EIP-7702 delegation, 108 transactions sent), can set the verifiers at once (switch); the route needs two, so one key is fewer.
- Peers on other chains (peers-read): the Blast peer 0x7f7d415b is an adapter whose token() is 0xa4b044b8 (TBLASTUP) and it holds 999.86 TBLASTUP of it in a lockbox; TBLASTUP is a test token and the box is far under $1M, so `value.basis` stays held.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the owner's one key; peers scanned.
