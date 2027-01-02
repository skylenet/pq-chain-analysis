---
id: qaitoft-2c9a0895-dvn-mint
format: 2
title: Forged bridge messages mint QAIT that redeems the originals locked on Hedera
status: confirmed
severity: MEDIUM
justification: Forged verifier keys mint QAIT that redeems 6.6 billion locked on Hedera; the owner Safe can switch the verifiers first.
category: quantum-exposure
pattern: PQ-5
study: null
as_of: 2026-12-30
block: 26740000
contract:
  address: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  name: QAITOFT
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x2c9a0895a18c6ba7404e86bc5aec0518f859181a#code
  proxy_of: null
  copies: 1
  family: null
  upgradeable: 'no'
  admin: '0x8bd42691cf12d798350f769b58efd8ec090f708f'
value:
  usd: 0
  whose: null
  basis: escrow
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Require a verifier that checks post-quantum signatures on every route; switching the verifiers also closes the Hedera release.
evidence_level: executed
checks:
- id: mint
  source: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  file: '@layerzerolabs/lz-evm-oapp-v2/contracts/oft/OFT.sol'
  line: 85
  has: _mint(_to, _amountLD);
  says: a delivered transfer mints the amount the message states
  for: [what, evidence-1]
- id: symbol
  call: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  fn: symbol()(string)
  is: QAIT
  says: the token's symbol
  for: [what]
- id: supply
  call: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  fn: totalSupply()(uint256)
  is: 1324221998781
  says: the supply the token reports is 13,242.219988 QAIT
  for: [evidence-3, notes]
- id: self-token
  call: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  fn: token()(address)
  is: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  says: the application is the token itself, so it mints rather than paying from an escrow
  for: [what, notes]
- id: peer
  call: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  fn: peers(uint32)(bytes32)
  args: [30102]
  is: '0x0000000000000000000000004d41a5d412f4ef44a35b9f53b06db65ede249493'
  says: a sender is set for BNB Chain, so its messages are accepted
  for: [what, notes]
- id: peer-30184
  call: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  fn: peers(uint32)(bytes32)
  args: [30184]
  is: '0x0000000000000000000000000c9147701ea8b0efddbe6a0e3950d922227dd19b'
  says: a sender is set for Base, so its messages are accepted
  for: [what, notes]
- id: peer-30316
  call: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  fn: peers(uint32)(bytes32)
  args: [30316]
  is: '0x00000000000000000000000000000000000000000000000000000000009c1fcc'
  says: a sender is set for Hedera, so its messages are accepted
  for: [what, notes]
- id: library
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x2c9a0895a18c6ba7404e86bc5aec0518f859181a', 30102]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from BNB Chain counts
  for: [evidence-2, notes]
- id: library-30184
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x2c9a0895a18c6ba7404e86bc5aec0518f859181a', 30184]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Base counts
  for: [evidence-2, notes]
- id: library-30316
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  fn: getReceiveLibrary(address,uint32)(address,bool)
  args: ['0x2c9a0895a18c6ba7404e86bc5aec0518f859181a', 30316]
  is: ['0xc02ab410f0734efa3f14628780e6e695156024c2', false]
  says: the library that decides whether a message from Hedera counts
  for: [evidence-2, notes]
- id: verifiers
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000002c9a0895a18c6ba7404e86bc5aec0518f859181a0000000000000000000000000000000000000000000000000000000000007596'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d8'
  says: a message from BNB Chain counts with 1 required verifier and 1 of 2 optional
  for: [what, evidence-2, justification]
- id: verifiers-30184
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000002c9a0895a18c6ba7404e86bc5aec0518f859181a00000000000000000000000000000000000000000000000000000000000075e8'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d8'
  says: a message from Base counts with 1 required verifier and 1 of 2 optional
  for: [what, evidence-2, notes]
- id: verifiers-30316
  call: '0xc02ab410f0734efa3f14628780e6e695156024c2'
  data: '0x43ea4fa90000000000000000000000002c9a0895a18c6ba7404e86bc5aec0518f859181a000000000000000000000000000000000000000000000000000000000000766c'
  is: '0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d8'
  says: a message from Hedera counts with 1 required verifier and 1 of 2 optional
  for: [what, evidence-2, notes]
- id: quorum-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: quorum()(uint64)
  is: 2
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-a59ba433
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: quorum()(uint64)
  is: 1
  says: signatures this verifier needs of its own ECDSA signers
  for: [what, notes]
- id: quorum-c9ca319f
  call: '0xc9ca319f6da263910fd9b037ec3d817a814ef3d8'
  fn: quorum()(uint64)
  is: 3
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
- id: signer-a59ba433-1
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args: ['0x86f0f839417da25586832187967fb830b9bc1d75']
  is: true
  says: one of the 2 signers of the quorum-1 verifier 0xa59ba433
  for: [what, notes]
- id: signer-a59ba433-2
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signers(address)(bool)
  args: ['0x598ca3934788fdf2e8dc31a749a45609c54e64f7']
  is: true
  says: one of the 2 signers of the quorum-1 verifier 0xa59ba433
  for: [what, notes]
- id: size-a59ba433
  call: '0xa59ba433ac34d2927232918ef5b2eaafcf130ba5'
  fn: signerSize()(uint64)
  is: 2
  says: its signer set is exactly 2
  for: [what, notes]
- id: not-86f0-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x86f0f839417da25586832187967fb830b9bc1d75']
  is: false
  says: a signer of 0xa59ba433 is not a signer of 0x589dedbd
  for: [what, notes]
- id: not-598c-in-589dedbd
  call: '0x589dedbd617e0cbcb916a9223f4d1300c294236b'
  fn: signers(address)(bool)
  args: ['0x598ca3934788fdf2e8dc31a749a45609c54e64f7']
  is: false
  says: a signer of 0xa59ba433 is not a signer of 0x589dedbd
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
  args: ['0x2c9a0895a18c6ba7404e86bc5aec0518f859181a']
  is: '0x8bd42691cf12d798350f769b58efd8ec090f708f'
  says: this account may change the verifiers
  for: [justification, action]
- id: switch
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f900000000000000000000000002c9a0895a18c6ba7404e86bc5aec0518f859181a000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d8'
  from: '0x8bd42691cf12d798350f769b58efd8ec090f708f'
  is: 0x
  says: called by that account, the endpoint takes a list of verifiers for this route
  for: [justification, action]
- id: switch-other
  call: '0x1a44076050125825900e736c501f859c50fe728c'
  data: '0x6dbd9f900000000000000000000000002c9a0895a18c6ba7404e86bc5aec0518f859181a000000000000000000000000c02ab410f0734efa3f14628780e6e695156024c200000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000075960000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000c000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000001000000000000000000000000589dedbd617e0cbcb916a9223f4d1300c294236b0000000000000000000000000000000000000000000000000000000000000002000000000000000000000000a59ba433ac34d2927232918ef5b2eaafcf130ba5000000000000000000000000c9ca319f6da263910fd9b037ec3d817a814ef3d8'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: from another account it refuses
  for: [notes]
- id: delegate-code
  code: '0x8bd42691cf12d798350f769b58efd8ec090f708f'
  is: contract
  says: that account is a contract
  for: [notes]
- id: delegate-threshold
  call: '0x8bd42691cf12d798350f769b58efd8ec090f708f'
  fn: getThreshold()(uint256)
  is: 3
  says: it is a Safe that needs 3 of its 5 owners
  for: [notes]
- id: delegate-owners
  call: '0x8bd42691cf12d798350f769b58efd8ec090f708f'
  fn: getOwners()(address[])
  is: ['0x39ca775a039bcaaed095617ba06e39c4203fb7df', '0xe4c39908dfb30640f5dee6304957b7188cb4e3e9', '0x5a8c2e7bf68d371bb7f62398fb853f872dcb93b6', '0xbec2b7365b59dee19935431a6bfd293d1799eedd', '0x5a395c011596038ea74cd16d43c06ec500a66586']
  says: its 5 owners
  for: [notes]
- id: delegate-nonce
  call: '0x8bd42691cf12d798350f769b58efd8ec090f708f'
  fn: nonce()(uint256)
  is: 13
  says: transactions the Safe has sent
  for: [notes]
- id: owner-sent-1
  nonce: '0x39ca775a039bcaaed095617ba06e39c4203fb7df'
  min: 1
  says: 'transactions 0x39ca775a has sent: one of the Safe keys'
  for: [notes]
- id: owner-sent-2
  nonce: '0x5a8c2e7bf68d371bb7f62398fb853f872dcb93b6'
  min: 1
  says: 'transactions 0x5a8c2e7b has sent: one of the Safe keys'
  for: [notes]
- id: owner
  call: '0x2c9a0895a18c6ba7404e86bc5aec0518f859181a'
  fn: owner()(address)
  is: '0x8bd42691cf12d798350f769b58efd8ec090f708f'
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
  says: 'peers read on their own chains: the Hedera peer locks 6,595,495,719.999734 QAIT; BNB Chain and Base burn and mint'
  for: [notes]
- id: endpoint-auth
  source: '0x1a44076050125825900e736c501f859c50fe728c'
  file: contracts/EndpointV2.sol
  line: 356
  has: if (msg.sender != _oapp && msg.sender != delegates[_oapp]) revert Errors.LZ_Unauthorized();
  says: only the OApp or its delegate can change its libraries or config
  for: [action, notes]
- id: hedera-peer
  ref: https://github.com/skylenet/pq-chain-analysis/blob/f850653da524d7dc3db21f64557ffd3f7a886d5f/minter-peers-7613/hedera.json
  says: the Hedera peer 0x9c1fcc is the QAIT HTS Connector, whose token() is the Hedera QAIT and whose peer for Ethereum is this token
  for: [what, notes, evidence-3]
- id: hedera-lock
  ref: https://github.com/skylenet/pq-chain-analysis/blob/f850653da524d7dc3db21f64557ffd3f7a886d5f/minter-peers-7613/hedera.json
  says: the Hedera connector holds 6,595,495,719.999734 QAIT of the 10,000,000,000 supply and has no rate limiter
  for: [what, notes, evidence-3]
- id: send-home
  ref: https://github.com/skylenet/pq-chain-analysis/blob/f850653da524d7dc3db21f64557ffd3f7a886d5f/minter-peers-7613/send-home.json
  says: an ordinary send from a QAIT holder to Hedera passes at block 26,740,000 (1 QAIT sent and received), releasing the lock
  for: [what, evidence-3, notes]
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
  note: "tools/verify_card.py, another model, from --prepare: All three routes read with three verifier keys, the owner Safe's three keys can switch, and the Hedera peer locks 6.6B QAIT with the send home passing at block 26,740,000."
  claims: "ee934ba2da3447a729a6d5c744544da038e9735065c56e11e08da47c00082c3f"
related: []
---

## What happens

This LayerZero bridge mints QAIT from BNB Chain, Base or Hedera. Three forged verifier keys are enough on any route, or three keys of the owner Safe 0x8bd42691, which can switch the verifiers first. A forged mint sent home redeems the 6.6 billion QAIT locked on Hedera, about $2.9 million.

## Evidence

- [Its code](https://etherscan.io/address/0x2c9a0895a18c6ba7404e86bc5aec0518f859181a#code) mints whatever amount a delivered message states.
- [A Safe](https://etherscan.io/address/0x8bd42691cf12d798350f769b58efd8ec090f708f) of 3 of 5 owners may replace the verifiers. As they stand, [LayerZero's library](https://etherscan.io/address/0xc02ab410f0734efa3f14628780e6e695156024c2#readContract) lets a message from BNB Chain through once two verifiers sign it.
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/c3396732f9450732379a0d5cfcca84ed023ff09b/message-minters-below-40/run-1.txt), test keys mint 13,242 QAIT, the whole supply again; one verifier short, refused. On Hedera, [the QAIT connector](https://github.com/skylenet/pq-chain-analysis/blob/f850653da524d7dc3db21f64557ffd3f7a886d5f/minter-peers-7613/hedera.json) holds 6,595,495,719.999734 QAIT in escrow; [an ordinary send home](https://github.com/skylenet/pq-chain-analysis/blob/f850653da524d7dc3db21f64557ffd3f7a886d5f/minter-peers-7613/send-home.json) passes.

## Reviewer notes

### Mechanism

The LayerZero endpoint delivers a message once the receive library has the approvals the settings ask for. It mints at OFT.sol line 85.

Peers are set for 3 chains: BNB Chain, Base and Hedera. Each route asks for one required verifier (0x589dedbd, quorum 2 of 3) and one of two optional ones (0xa59ba433 quorum 1, or 0xc9ca319f quorum 3); the cheapest is 0xa59ba433: three keys, and they share no signer. Who can change it: 0x8bd42691, a Safe needing 3 of its 5 owners, is the owner and endpoint delegate (switch; refused from another account); two owners have sent transactions (nonces 12 and 2), the other three none.

The Hedera peer for eid 30316 is the QAIT HTS Connector 0x9c1fcc: an OFT adapter that locks QAIT and pays it out on an inbound message from this token (peer 0x2c9a0895), with no rate limiter. It holds 6,595,495,719.999734 QAIT of the 10,000,000,000 on Hedera, about $2.9 million at $0.00044 a token. An ordinary send from the Uniswap v4 PoolManager (a QAIT holder) to Hedera (1 QAIT) passes at block 26,740,000, so a forged mint sent home releases the locked QAIT. Its owner and delegate 0x992f79 can drop the peer or set a rate limit, leaving the lock stuck.

Rating: no verifier checks post-quantum signatures today ("A setting with nothing to switch to"): MEDIUM. The team's Safe can switch the verifiers, so the escrow stays at MEDIUM; `value.basis` is escrow.

### Checks

- eth_getCode at block 26,740,000: 12,259 bytes
- not a proxy: EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty, not an EIP-1167 clone; no DELEGATECALL opcode or upgrade selector
- owner() at block 26,740,000: 0x8bd42691cf12d798350f769b58efd8ec090f708f
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0; `value.usd` $0 (no feed prices QAIT), `value.basis` escrow (what a forged message could release on Hedera)
- Refused in the run: the same message with one verifier missing. Not run: the other routes, and a pause by the team.
- Fewest keys: three, either way: the route's three (0x589dedbd quorum 2 plus 0xa59ba433 quorum 1), or the Safe's 3 of 5 owners (two with nonces 12 and 2, the other three none).
- Peers on other chains (peers-read): on BNB Chain and Base token() is the peer itself and its balance is 0; the Hedera peer 0x9c1fcc is the QAIT HTS Connector, an adapter holding 6,595,495,719.999734 QAIT, peer 0x2c9a0895, no rate limiter, owner and delegate 0x992f79 (no code). Record: hedera.json, send-home.json. At about $0.00044 a token on 2 January 2027 the lock is about $2.9 million; no feed checks that price.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26740000.
- 2027-01-02: found in the list of contracts that minted on a message from another chain (#209, #6611); judgment, checks and run written.
- 2027-01-02: confirmed by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (#7613): every open route read; the front names the three keys; the Hedera peer read and the send home run; `value.basis` escrow.
