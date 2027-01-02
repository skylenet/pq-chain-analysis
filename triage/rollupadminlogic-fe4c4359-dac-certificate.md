---
id: rollupadminlogic-fe4c4359-dac-certificate
format: 2
title: MarsC chain 704851 confirms a false state if its data committee keys are forged
status: candidate
severity: MEDIUM
justification: Forged committee, poster and validator keys confirm a false state; ending the blob path too takes an upgrade.
category: classical-exposure
pattern: PQ-6
study: null
as_of: 2027-01-02
block: 26765000
contract:
  address: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  name: RollupAdminLogic
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xfe4c435944aa9530e3a2f8a0b7561838ba89e249#code
  proxy_of: '0x16ad566aaa05fe6977a033de2472c05c84cab724'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0x4f731ee18887ad3ebd57483217a0f085b8de1985'
value:
  usd: 135
  whose: users
  basis: escrow
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Invalidate the committee keyset and upgrade the inbox to end the blob path, until both use post-quantum verification.
evidence_level: source
primitive: bls12381
checks:
- id: outbox
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: outbox()(address)
  is: '0x505fd31bfb3f60028870ef3d5ca76b2fdf8a0c9f'
  says: the rollup writes the states it confirms to this outbox
  for:
  - what
  - notes
- id: bridge
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: bridge()(address)
  is: '0x8b4fea8c461178b88764bdd1ed55511ade8ed2d0'
  says: the bridge that holds deposits and pays withdrawals
  for:
  - what
  - notes
- id: bridge-native
  call: '0xffda496f1e9338836f4516c1c09423580d62d5ce'
  fn: balanceOf(address)(uint256)
  args:
  - '0x8b4fea8c461178b88764bdd1ed55511ade8ed2d0'
  is: 20998184885500241171600000
  says: the bridge holds the chain's gas token MarsC, which no price feed here values
  for:
  - notes
- id: gateway-1
  call: '0xdac17f958d2ee523a2206206994597c13d831ec7'
  fn: balanceOf(address)(uint256)
  args:
  - '0x01d8b8994d694f14ba844f26e3c32c593dae276f'
  is: 125612894
  says: the chain's token gateway 0x01d8b899 holds 126 USDT deposited for the chain
  for:
  - notes
- id: gateway-1-router
  call: '0x01d8b8994d694f14ba844f26e3c32c593dae276f'
  fn: inbox()(address)
  is: '0x049ae563fdf978dbb6db013613f28b4bffb3593f'
  says: that gateway sends to this chain's inbox
  for:
  - notes
- id: das-rule
  source: '0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324'
  file: src/bridge/SequencerInbox.sol
  line: 634
  has: if (!dasKeySetInfo[dasKeysetHash].isValidKeyset) revert NoSuchKeyset(dasKeysetHash);
  says: a batch that points to committee data is admitted if its keyset is registered
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: poster-rule
  source: '0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324'
  file: src/bridge/SequencerInbox.sol
  line: 349
  has: if (!isBatchPoster[msg.sender]) revert NotBatchPoster();
  says: only a batch poster may post a batch
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: keyset
  call: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  fn: isValidKeysetHash(bytes32)(bool)
  args:
  - '0xc2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  is: true
  says: this committee keyset is registered
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: keyset-size
  logs: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0xc2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: 22183637
  to: 22183637
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - what
  - justification
  - notes
- id: keyset-2
  call: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  fn: isValidKeysetHash(bytes32)(bool)
  args:
  - '0x62d4fbc8acebcbffc6d8a546feaa13d944f6e11fa6e236b45196d145fd1b8402'
  is: true
  says: another keyset is registered too
  for:
  - notes
- id: keyset-2-size
  logs: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0x62d4fbc8acebcbffc6d8a546feaa13d944f6e11fa6e236b45196d145fd1b8402'
  from: 25140784
  to: 25140784
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - notes
- id: keyset-3
  call: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  fn: isValidKeysetHash(bytes32)(bool)
  args:
  - '0x1f987b4094990e70c21d444079596803f209d9180a1fbd0753af58ced5981873'
  is: true
  says: another keyset is registered too
  for:
  - notes
- id: keyset-3-size
  logs: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0x1f987b4094990e70c21d444079596803f209d9180a1fbd0753af58ced5981873'
  from: 26073509
  to: 26073509
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - notes
- id: module-root
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: wasmModuleRoot()(bytes32)
  is: '0xc10cd7ec6acaf1c441a3f6bd0900ad20f15855ba775a96f1939118cbc629dc97'
  says: the replay the rollup runs, Nitro consensus-v61
  for:
  - what
  - notes
- id: replay-checks-cert
  ref: https://github.com/OffchainLabs/nitro/blob/dfab1dea5c8d2c5089eb26d22ad6239bb78cfa5d/daprovider/anytrust/util/util.go#L259-L278
  says: at consensus-v61, the replay drops a batch with a bad certificate signature, but a valid one makes it fetch the data, with no fallback
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: module-root-tag
  ref: https://github.com/OffchainLabs/nitro/blob/b72783f5a8cccaf59884d78a1b1c1c0a073fa631/Dockerfile
  says: Nitro's Dockerfile pins consensus-v61's module root, 0xc10cd7ec
  for:
  - notes
- id: preimage
  source: '0xddad5e59d056078a4e67a9d42e21ce8057f22d60'
  file: src/osp/OneStepProverHostIo.sol
  line: 146
  has: require(keccak256(preimage) == leafContents, "BAD_PREIMAGE");
  says: a dispute's last step over a data read needs the data's bytes
  for:
  - what
  - evidence-2
  - justification
  - notes
- id: poster
  call: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  fn: isBatchPoster(address)(bool)
  args:
  - '0x52a0eb6b33a489125358b303ce9ab2adda857e12'
  is: true
  says: the batch poster
  for:
  - what
  - justification
  - notes
- id: poster-key
  code: '0x52a0eb6b33a489125358b303ce9ab2adda857e12'
  is: empty
  says: poster 0x52a0eb6b is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-sent
  nonce: '0x52a0eb6b33a489125358b303ce9ab2adda857e12'
  min: 179
  says: it has sent 179 transactions, so its public key is on chain
  for:
  - notes
- id: poster-2
  call: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  fn: isBatchPoster(address)(bool)
  args:
  - '0x6c2824c5be1c8bcfdf82abc41df5f0a734b44268'
  is: true
  says: a batch poster
  for:
  - what
  - justification
  - notes
- id: poster-2-key
  code: '0x6c2824c5be1c8bcfdf82abc41df5f0a734b44268'
  is: empty
  says: poster 0x6c2824c5 is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-2-sent
  nonce: '0x6c2824c5be1c8bcfdf82abc41df5f0a734b44268'
  min: 197
  says: it has sent 197 transactions, so its public key is on chain
  for:
  - notes
- id: whitelist
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: validatorWhitelistDisabled()(bool)
  is: false
  says: only listed validators post states and open disputes
  for:
  - what
  - justification
  - notes
- id: validator-1
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: isValidator(address)(bool)
  args:
  - '0x851734b4d3ab83cab64793c7e8578ea44e684764'
  is: true
  says: 0x851734b4 is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-1-key
  code: '0x851734b4d3ab83cab64793c7e8578ea44e684764'
  is: empty
  says: validator 0x851734b4 is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-1-sent
  nonce: '0x851734b4d3ab83cab64793c7e8578ea44e684764'
  min: 77
  says: it has sent 77 transactions, so its public key is on chain
  for:
  - notes
- id: validator-2
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: isValidator(address)(bool)
  args:
  - '0x9682902487b39fa95027033108ce0aab3cc3becd'
  is: true
  says: 0x96829024 is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-2-key
  code: '0x9682902487b39fa95027033108ce0aab3cc3becd'
  is: empty
  says: validator 0x96829024 is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-2-sent
  nonce: '0x9682902487b39fa95027033108ce0aab3cc3becd'
  min: 399
  says: it has sent 399 transactions, so its public key is on chain
  for:
  - notes
- id: validator-3
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: isValidator(address)(bool)
  args:
  - '0xde3e3117723d505274d9344675e22b36c01ce8e9'
  is: true
  says: 0xde3e3117 is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-3-key
  code: '0xde3e3117723d505274d9344675e22b36c01ce8e9'
  is: empty
  says: validator 0xde3e3117 is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-3-sent
  nonce: '0xde3e3117723d505274d9344675e22b36c01ce8e9'
  min: 357
  says: it has sent 357 transactions, so its public key is on chain
  for:
  - notes
- id: user-impl
  storage: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  slot: '0x2b1dbce74324248c222f0ec2d5ed7bd323cfc425b336f0253c5ccfda7265546d'
  is: '0x000000000000000000000000a4892ffe3deab25337d7d1a5b94b35daba255451'
  says: non-admin calls run the user logic 0xa4892ffe
  for:
  - notes
- id: confirm
  source: '0xa4892ffe3deab25337d7d1a5b94b35daba255451'
  file: src/rollup/RollupUserLogic.sol
  lines:
  - 75
  - 82
  has: ) external onlyValidator(msg.sender) whenNotPaused {
  says: a listed validator confirms a state; no other approval is asked
  for:
  - what
  - justification
  - notes
- id: send-root
  source: '0xa4892ffe3deab25337d7d1a5b94b35daba255451'
  file: src/rollup/RollupCore.sol
  line: 297
  has: outbox.updateSendRoot(sendRoot, blockHash);
  says: confirming a state writes its withdrawals' root to the outbox
  for:
  - what
  - notes
- id: confirm-period
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: confirmPeriodBlocks()(uint64)
  is: 7200
  says: a posted state waits 7,200 blocks, about 1.0 days
  for:
  - notes
- id: not-paused
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: paused()(bool)
  is: false
  says: the rollup is not paused
  for:
  - notes
- id: fast-confirmer
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: anyTrustFastConfirmer()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: no fast confirmer is set
  for:
  - what
  - notes
- id: owner
  call: '0xfe4c435944aa9530e3a2f8a0b7561838ba89e249'
  fn: owner()(address)
  is: '0x4f731ee18887ad3ebd57483217a0f085b8de1985'
  says: the rollup's owner, an upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1
  call: '0x4f731ee18887ad3ebd57483217a0f085b8de1985'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63'
  - '0xdfddf6a0bd02a965ad35c8572c3ade7bfebec4f6'
  is: true
  says: 0xdfddf6a0 may act through the upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1-threshold
  call: '0xdfddf6a0bd02a965ad35c8572c3ade7bfebec4f6'
  fn: getThreshold()(uint256)
  is: 3
  says: executor 0xdfddf6a0 is a Safe needing 3 of its 7 owners
  for:
  - justification
  - notes
- id: executor-1-owner-1
  nonce: '0x61ef43a10d4bc127c961d89e122595d85e87e2c8'
  min: 168
  says: owner 0x61ef43a1 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-owner-2
  nonce: '0x74575b754dd98859995d3a082fb3db68b614a523'
  min: 6
  says: owner 0x74575b75 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-owner-3
  nonce: '0xa8ac7d03beb92fa3e6030aeb21629d00ffb66dd7'
  min: 59
  says: owner 0xa8ac7d03 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-invalidates
  call: '0x4f731ee18887ad3ebd57483217a0f085b8de1985'
  data: '0xbca8c7b5000000000000000000000000357b846f75c0aaf643f94c9b26f050eae843cb280000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0xdfddf6a0bd02a965ad35c8572c3ade7bfebec4f6'
  is: 0x
  says: through the executor it can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: proxy-admin-owner
  call: '0x78ce4c7a2643e5644482af50b616c1d1f26e14b2'
  fn: owner()(address)
  is: '0x4f731ee18887ad3ebd57483217a0f085b8de1985'
  says: the ProxyAdmin of the inbox is owned by the upgrade executor
  for:
  - justification
  - action
  - notes
- id: inbox-admin
  storage: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000078ce4c7a2643e5644482af50b616c1d1f26e14b2'
  says: that ProxyAdmin administers the inbox
  for:
  - action
  - notes
- id: bridge-admin
  storage: '0x8b4fea8c461178b88764bdd1ed55511ade8ed2d0'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000078ce4c7a2643e5644482af50b616c1d1f26e14b2'
  says: that ProxyAdmin administers the bridge
  for:
  - action
  - notes
- id: outbox-admin
  storage: '0x505fd31bfb3f60028870ef3d5ca76b2fdf8a0c9f'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000078ce4c7a2643e5644482af50b616c1d1f26e14b2'
  says: that ProxyAdmin administers the outbox
  for:
  - action
  - notes
- id: executor-other
  call: '0x4f731ee18887ad3ebd57483217a0f085b8de1985'
  data: '0xbca8c7b5000000000000000000000000357b846f75c0aaf643f94c9b26f050eae843cb280000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: another account is refused
  for:
  - notes
- id: invalidate
  call: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0x4f731ee18887ad3ebd57483217a0f085b8de1985'
  is: 0x
  says: the rollup's owner can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: invalidate-other
  call: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0x1111111111111111111111111111111111111111'
  reverts_with: '0x23295f0e00000000000000000000000011111111111111111111111111111111111111110000000000000000000000004f731ee18887ad3ebd57483217a0f085b8de1985'
  says: another account is refused
  for:
  - notes
- id: keyset-owner
  source: '0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324'
  file: src/bridge/SequencerInbox.sol
  line: 106
  has: if (msg.sender != rollup.owner()) revert NotOwner(msg.sender, rollup.owner());
  says: the keyset setters check the caller against rollup.owner()
  for:
  - justification
  - notes
- id: set-keyset
  source: '0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324'
  file: src/bridge/SequencerInbox.sol
  lines:
  - 824
  - 826
  has: ) external onlyRollupOwner {
  says: setValidKeyset, which registers a committee, is onlyRollupOwner
  for:
  - notes
- id: invalidate-keyset
  source: '0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324'
  file: src/bridge/SequencerInbox.sol
  lines:
  - 843
  - 845
  has: ) external onlyRollupOwner {
  says: invalidateKeysetHash, which unregisters one, is onlyRollupOwner
  for:
  - justification
  - action
  - notes
- id: das-batch
  tx: '0x985dc372631db286591526c300c5c523574a00e4e175b5e0bda659660d2f7e77'
  to: '0x357b846f75c0aaf643f94c9b26f050eae843cb28'
  ok: true
  says: the last committee batch, at block 26,764,311
  for:
  - notes
- id: blob-path
  source: '0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324'
  file: src/bridge/SequencerInbox.sol
  line: 358
  has: function addSequencerL2BatchFromBlobs(
  says: the inbox also takes a batch poster's batch as blobs
  for:
  - notes
sources:
- who: skylenet:T-01a2d5ba-dc5c-7390-a76c-4dba9746ddbb, Claude
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews: []
related:
- sequencerinbox-357b846f-da-committee-bls
- onestepproverhostio-ddad5e59-fault-proof-blob-opening
---

## What happens

MarsC chain 704851 takes batches whose data only its committee vouches for, with BLS signatures. With the one committee key, a batch poster's key and one validator's key, an attacker posts a batch nobody else can read and a false state nobody can refute, then takes what the bridge pays out.

## Evidence

- [The inbox](https://sourcify.dev/#/lookup/0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324) admits a batch a registered committee keyset vouches for; [the replay](https://github.com/OffchainLabs/nitro/blob/dfab1dea5c8d2c5089eb26d22ad6239bb78cfa5d/daprovider/anytrust/util/util.go#L259-L278) checks the BLS certificate, then needs the data itself.
- A dispute's last step over that data needs its bytes, [the prover](https://sourcify.dev/#/lookup/0xddad5e59d056078a4e67a9d42e21ce8057f22d60) says, and only the forger has them.
- [The bridge](https://etherscan.io/address/0x8b4fea8c461178b88764bdd1ed55511ade8ed2d0) pays withdrawals under the states the rollup confirms: $135 in gateway 0x01d8b899.

## Reviewer notes

### Mechanism

PQ-6: a BLS12-381 aggregate certificate checked with a pairing. The inbox admits a poster's batch with committee data under a registered keyset (634); 3 keysets registered: 1 key, 1 assumed honest, 1 to sign, 1 key, 1 assumed honest, 1 to sign, 1 key, 1 assumed honest, 1 to sign. The rollup runs Nitro consensus-v61, whose replay checks the certificate, then fetches the data by hash with no fallback (dfab1dea daprovider/anytrust/util/util.go 259-278). A dispute's last step over the data needs its bytes (OneStepProverHostIo 146). Fewest keys: the one committee key (BLS12-381); one batch poster key (one plain key that has signed); one listed validator (one plain key that has signed). A confirmed state writes its withdrawals' root to the outbox 0x505fd31b.

Guards: the keyset setters are onlyRollupOwner, and the owner is the upgrade executor 0x4f731ee1; executors: 0xdfddf6a0 (3 of the 7 owner keys of Safe 0xdfddf6a0, unregisters the keyset through it, refused from another account). Confirm period 7,200 blocks; BoLD. The upgrade executor owns the ProxyAdmin of the inbox, bridge and outbox, so an executor's keys (3 of the 7 owner keys of Safe 0xdfddf6a0) could also upgrade the bridge itself; that is the executor's own exposure, not this path.

Invalidating the keyset leaves rollup mode: calldata, which the replay reads from L1, and blobs, whose KZG openings the replay and prover trust (onestepproverhostio-ddad5e59-fault-proof-blob-opening). A forged poster key can still post a blob batch, so the fix ends the blob path by an upgrade: MEDIUM.

### Checks

- Block 26,765,000; header facts from the scaffold.
- `value.usd`: $135 in gateway 0x01d8b899, escrow: what a confirmed false state releases. The bridge's gas token is not priced.
- Keysets decoded from SetValidKeyset at their blocks; every listed poster and validator's code and nonce read.
- No minting gateway: no L1 token of this chain's gateways was minted on a withdrawal; the L1 tokens there are escrowed.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26765000.
- 2027-01-02: filed for #7591, AnyTrust chains besides Nova.
