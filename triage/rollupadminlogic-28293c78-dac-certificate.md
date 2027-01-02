---
id: rollupadminlogic-28293c78-dac-certificate
format: 2
title: Chain 466 confirms a false state if its data committee keys are forged
status: candidate
severity: MEDIUM
justification: Forged committee, poster and validator keys confirm a false state; ending the blob path too takes an upgrade.
category: classical-exposure
pattern: PQ-6
study: null
as_of: 2027-01-02
block: 26765000
contract:
  address: '0x28293c7855797b0441000ef144119727f3cbca9b'
  name: RollupAdminLogic
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x28293c7855797b0441000ef144119727f3cbca9b#code
  proxy_of: '0xd6dc5196b9e1c3fca62ccda876ebffb3eda384ea'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0x7c4e8195fb560d1557c52f051dcda4724a2894b3'
value:
  usd: 27149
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
  call: '0x28293c7855797b0441000ef144119727f3cbca9b'
  fn: outbox()(address)
  is: '0x190c720892d0786bf75b77b4acd21c726ea8fded'
  says: the rollup writes the states it confirms to this outbox
  for:
  - what
  - notes
- id: bridge
  call: '0x28293c7855797b0441000ef144119727f3cbca9b'
  fn: bridge()(address)
  is: '0x19df42e085e2c3fc4497172e412057f54d9f013e'
  says: the bridge that holds deposits and pays withdrawals
  for:
  - what
  - notes
- id: bridge-eth
  call: '0x0000000000000000000000000000000000000abc'
  data: '0x00000000'
  override:
    '0x0000000000000000000000000000000000000abc':
      code: '0x7319df42e085e2c3fc4497172e412057f54d9f013e3160005260206000f3'
  is: '0x000000000000000000000000000000000000000000000000f6825265f3375ee4'
  says: 'a probe reading the bridge''s balance: 17.76 ETH'
  for:
  - what
  - notes
- id: eth-price
  call: '0x5f4ec3df9cbd43714fe2740f5e3616155c5b8419'
  fn: latestAnswer()(int256)
  is: 152841945342
  says: the ETH price the value is counted at
  for:
  - notes
- id: das-rule
  source: '0x346aa678208f56e4c126462a0b722653b1ae44a4'
  file: src/bridge/SequencerInbox.sol
  line: 961
  has: if (!dasKeySetInfo[dasKeysetHash].isValidKeyset) revert NoSuchKeyset(dasKeysetHash);
  says: a batch that points to committee data is admitted if its keyset is registered
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: poster-rule
  source: '0x346aa678208f56e4c126462a0b722653b1ae44a4'
  file: src/bridge/SequencerInbox.sol
  line: 365
  has: if (!isBatchPoster[msg.sender]) revert NotBatchPoster();
  says: only a batch poster may post a batch
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: keyset
  call: '0x8045b2aa6b823cba8f99ef3d3404f711619d3473'
  fn: isValidKeysetHash(bytes32)(bool)
  args:
  - '0xe05ac4c6b90b0924d5537bea5a22b3d08cd5a27c8c56caf5759360da7acfda24'
  is: true
  says: this committee keyset is registered
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: keyset-size
  logs: '0x8045b2aa6b823cba8f99ef3d3404f711619d3473'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0xe05ac4c6b90b0924d5537bea5a22b3d08cd5a27c8c56caf5759360da7acfda24'
  from: 21145521
  to: 21145521
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - what
  - justification
  - notes
- id: module-root
  call: '0x28293c7855797b0441000ef144119727f3cbca9b'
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
  source: '0xd79fd59b73c814d9607ab93c4a1adcea06f91692'
  file: src/osp/OneStepProverHostIo.sol
  line: 162
  has: require(keccak256(preimage) == leafContents, "BAD_PREIMAGE");
  says: a dispute's last step over a data read needs the data's bytes
  for:
  - what
  - evidence-2
  - justification
  - notes
- id: poster
  call: '0x8045b2aa6b823cba8f99ef3d3404f711619d3473'
  fn: isBatchPoster(address)(bool)
  args:
  - '0xba7f4cd9f6ad55d1e2452cdeb356cf778e242dd1'
  is: true
  says: the batch poster
  for:
  - what
  - justification
  - notes
- id: poster-key
  code: '0xba7f4cd9f6ad55d1e2452cdeb356cf778e242dd1'
  is: empty
  says: poster 0xba7f4cd9 is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-sent
  nonce: '0xba7f4cd9f6ad55d1e2452cdeb356cf778e242dd1'
  min: 48
  says: it has sent 48 transactions, so its public key is on chain
  for:
  - notes
- id: whitelist
  call: '0x28293c7855797b0441000ef144119727f3cbca9b'
  fn: validatorWhitelistDisabled()(bool)
  is: false
  says: only listed validators post states and open disputes
  for:
  - what
  - justification
  - notes
- id: validator-1
  call: '0x28293c7855797b0441000ef144119727f3cbca9b'
  fn: isValidator(address)(bool)
  args:
  - '0xef6ef32bcc96b9d94f50a51a42db4825d6337780'
  is: true
  says: 0xef6ef32b is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-1-key
  code: '0xef6ef32bcc96b9d94f50a51a42db4825d6337780'
  is: empty
  says: validator 0xef6ef32b is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-1-sent
  nonce: '0xef6ef32bcc96b9d94f50a51a42db4825d6337780'
  min: 1687
  says: it has sent 1,687 transactions, so its public key is on chain
  for:
  - notes
- id: user-impl
  storage: '0x28293c7855797b0441000ef144119727f3cbca9b'
  slot: '0x2b1dbce74324248c222f0ec2d5ed7bd323cfc425b336f0253c5ccfda7265546d'
  is: '0x000000000000000000000000a8ae2ed62a978e2108a1c7cbfdb43a5cbfdd2ad0'
  says: non-admin calls run the user logic 0xa8ae2ed6
  for:
  - notes
- id: confirm
  source: '0xa8ae2ed62a978e2108a1c7cbfdb43a5cbfdd2ad0'
  file: src/rollup/RollupUserLogic.sol
  line: 162
  has: function confirmNextNode(bytes32 blockHash, bytes32 sendRoot) external onlyValidator {
  says: a listed validator confirms a state; no other approval is asked
  for:
  - what
  - justification
  - notes
- id: send-root
  source: '0xa8ae2ed62a978e2108a1c7cbfdb43a5cbfdd2ad0'
  file: src/rollup/RollupCore.sol
  line: 317
  has: outbox.updateSendRoot(sendRoot, blockHash);
  says: confirming a state writes its withdrawals' root to the outbox
  for:
  - what
  - notes
- id: confirm-period
  call: '0x28293c7855797b0441000ef144119727f3cbca9b'
  fn: confirmPeriodBlocks()(uint64)
  is: 45818
  says: a posted state waits 45,818 blocks, about 6.4 days
  for:
  - notes
- id: not-paused
  call: '0x28293c7855797b0441000ef144119727f3cbca9b'
  fn: paused()(bool)
  is: false
  says: the rollup is not paused
  for:
  - notes
- id: fast-confirmer
  call: '0x28293c7855797b0441000ef144119727f3cbca9b'
  fn: anyTrustFastConfirmer()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: no fast confirmer is set
  for:
  - what
  - notes
- id: owner
  call: '0x28293c7855797b0441000ef144119727f3cbca9b'
  fn: owner()(address)
  is: '0x7c4e8195fb560d1557c52f051dcda4724a2894b3'
  says: the rollup's owner, an upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1
  call: '0x7c4e8195fb560d1557c52f051dcda4724a2894b3'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63'
  - '0x2bf43034b9559643e986a2fe3ce015a18247b904'
  is: true
  says: 0x2bf43034 may act through the upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1-threshold
  call: '0x2bf43034b9559643e986a2fe3ce015a18247b904'
  fn: getThreshold()(uint256)
  is: 3
  says: executor 0x2bf43034 is a Safe needing 3 of its 5 owners
  for:
  - justification
  - notes
- id: executor-1-owner-1
  nonce: '0x9ed35515aaf24a6d236ff2c95c67e29a335be291'
  min: 7
  says: owner 0x9ed35515 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-owner-2
  nonce: '0x62ea938a30826c8794c8b8bba775b91cae3b849a'
  min: 9
  says: owner 0x62ea938a has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-owner-3
  nonce: '0xe5219fe14e2fd520ff80be036790913053d1575d'
  min: 1
  says: owner 0xe5219fe1 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-invalidates
  call: '0x7c4e8195fb560d1557c52f051dcda4724a2894b3'
  data: '0xbca8c7b50000000000000000000000008045b2aa6b823cba8f99ef3d3404f711619d34730000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860e05ac4c6b90b0924d5537bea5a22b3d08cd5a27c8c56caf5759360da7acfda2400000000000000000000000000000000000000000000000000000000'
  from: '0x2bf43034b9559643e986a2fe3ce015a18247b904'
  is: 0x
  says: through the executor it can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: proxy-admin-owner
  call: '0xf025d25ae360d0d33a275df74863ccc6600e6f8e'
  fn: owner()(address)
  is: '0x7c4e8195fb560d1557c52f051dcda4724a2894b3'
  says: the ProxyAdmin of the inbox is owned by the upgrade executor
  for:
  - justification
  - action
  - notes
- id: inbox-admin
  storage: '0x8045b2aa6b823cba8f99ef3d3404f711619d3473'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x000000000000000000000000f025d25ae360d0d33a275df74863ccc6600e6f8e'
  says: that ProxyAdmin administers the inbox
  for:
  - action
  - notes
- id: bridge-admin
  storage: '0x19df42e085e2c3fc4497172e412057f54d9f013e'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x000000000000000000000000f025d25ae360d0d33a275df74863ccc6600e6f8e'
  says: that ProxyAdmin administers the bridge
  for:
  - action
  - notes
- id: outbox-admin
  storage: '0x190c720892d0786bf75b77b4acd21c726ea8fded'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x000000000000000000000000f025d25ae360d0d33a275df74863ccc6600e6f8e'
  says: that ProxyAdmin administers the outbox
  for:
  - action
  - notes
- id: executor-other
  call: '0x7c4e8195fb560d1557c52f051dcda4724a2894b3'
  data: '0xbca8c7b50000000000000000000000008045b2aa6b823cba8f99ef3d3404f711619d34730000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860e05ac4c6b90b0924d5537bea5a22b3d08cd5a27c8c56caf5759360da7acfda2400000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: another account is refused
  for:
  - notes
- id: invalidate
  call: '0x8045b2aa6b823cba8f99ef3d3404f711619d3473'
  data: '0x84420860e05ac4c6b90b0924d5537bea5a22b3d08cd5a27c8c56caf5759360da7acfda24'
  from: '0x7c4e8195fb560d1557c52f051dcda4724a2894b3'
  is: 0x
  says: the rollup's owner can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: invalidate-other
  call: '0x8045b2aa6b823cba8f99ef3d3404f711619d3473'
  data: '0x84420860e05ac4c6b90b0924d5537bea5a22b3d08cd5a27c8c56caf5759360da7acfda24'
  from: '0x1111111111111111111111111111111111111111'
  reverts_with: '0x23295f0e00000000000000000000000011111111111111111111111111111111111111110000000000000000000000007c4e8195fb560d1557c52f051dcda4724a2894b3'
  says: another account is refused
  for:
  - notes
- id: keyset-owner
  source: '0x346aa678208f56e4c126462a0b722653b1ae44a4'
  file: src/bridge/SequencerInbox.sol
  line: 105
  has: if (msg.sender != rollup.owner()) revert NotOwner(msg.sender, rollup.owner());
  says: the keyset setters check the caller against rollup.owner()
  for:
  - justification
  - notes
- id: set-keyset
  source: '0x346aa678208f56e4c126462a0b722653b1ae44a4'
  file: src/bridge/SequencerInbox.sol
  line: 1102
  has: function setValidKeyset(bytes calldata keysetBytes) external onlyRollupOwner {
  says: setValidKeyset, which registers a committee, is onlyRollupOwner
  for:
  - notes
- id: invalidate-keyset
  source: '0x346aa678208f56e4c126462a0b722653b1ae44a4'
  file: src/bridge/SequencerInbox.sol
  line: 1121
  has: function invalidateKeysetHash(bytes32 ksHash) external onlyRollupOwner {
  says: invalidateKeysetHash, which unregisters one, is onlyRollupOwner
  for:
  - justification
  - action
  - notes
- id: das-batch
  tx: '0x1e9b66ab18239c6307edda85979ca0fb9368590ccd5eae83359571cb5ab4392d'
  to: '0x8045b2aa6b823cba8f99ef3d3404f711619d3473'
  ok: true
  says: the last committee batch, at block 22,589,757
  for:
  - notes
- id: blob-path
  source: '0x346aa678208f56e4c126462a0b722653b1ae44a4'
  file: src/bridge/SequencerInbox.sol
  line: 591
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
- onestepproverhostio-d79fd59b-fault-proof-blob-opening
---

## What happens

Chain 466 takes batches whose data only its committee vouches for, with BLS signatures. With the one committee key, a batch poster's key and one validator's key, an attacker posts a batch nobody else can read and a false state nobody can refute, then takes what the bridge pays out.

## Evidence

- [The inbox](https://sourcify.dev/#/lookup/0x346aa678208f56e4c126462a0b722653b1ae44a4) admits a batch a registered committee keyset vouches for; [the replay](https://github.com/OffchainLabs/nitro/blob/dfab1dea5c8d2c5089eb26d22ad6239bb78cfa5d/daprovider/anytrust/util/util.go#L259-L278) checks the BLS certificate, then needs the data itself.
- A dispute's last step over that data needs its bytes, [the prover](https://sourcify.dev/#/lookup/0xd79fd59b73c814d9607ab93c4a1adcea06f91692) says, and only the forger has them.
- [The bridge](https://etherscan.io/address/0x19df42e085e2c3fc4497172e412057f54d9f013e) pays withdrawals under the states the rollup confirms: 17.76 ETH in the bridge.

## Reviewer notes

### Mechanism

PQ-6: a BLS12-381 aggregate certificate checked with a pairing. The inbox admits a poster's batch with committee data under a registered keyset (961); 1 keyset registered: 1 key, 1 assumed honest, 1 to sign. The rollup runs Nitro consensus-v61, whose replay checks the certificate, then fetches the data by hash with no fallback (dfab1dea daprovider/anytrust/util/util.go 259-278). A dispute's last step over the data needs its bytes (OneStepProverHostIo 162). Fewest keys: the one committee key (BLS12-381); one batch poster key (one plain key that has signed); one listed validator (one plain key that has signed). A confirmed state writes its withdrawals' root to the outbox 0x190c7208.

Guards: the keyset setters are onlyRollupOwner, and the owner is the upgrade executor 0x7c4e8195; executors: 0x2bf43034 (3 of the 5 owner keys of Safe 0x2bf43034, unregisters the keyset through it, refused from another account). Confirm period 45,818 blocks; legacy staking. The upgrade executor owns the ProxyAdmin of the inbox, bridge and outbox, so an executor's keys (3 of the 5 owner keys of Safe 0x2bf43034) could also upgrade the bridge itself; that is the executor's own exposure, not this path.

Invalidating the keyset leaves rollup mode: calldata, which the replay reads from L1, and blobs, whose KZG openings the replay and prover trust (onestepproverhostio-d79fd59b-fault-proof-blob-opening). A forged poster key can still post a blob batch, so the fix ends the blob path by an upgrade: MEDIUM.

### Checks

- Block 26,765,000; header facts from the scaffold.
- `value.usd`: 17.76 ETH in the bridge, escrow: what a confirmed false state releases.
- Keysets decoded from SetValidKeyset at their blocks; every listed poster and validator's code and nonce read.
- No minting gateway: no L1 token of this chain's gateways was minted on a withdrawal; the L1 tokens there are escrowed.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26765000.
- 2027-01-02: filed for #7591, AnyTrust chains besides Nova.
