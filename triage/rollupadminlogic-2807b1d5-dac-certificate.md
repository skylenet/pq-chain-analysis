---
id: rollupadminlogic-2807b1d5-dac-certificate
format: 2
title: G chain 1625 confirms a false state if its data committee keys are forged
status: candidate
severity: MEDIUM
justification: Forged committee, poster and validator keys confirm a false state; ending the blob path too takes an upgrade.
category: classical-exposure
pattern: PQ-6
study: null
as_of: 2027-01-02
block: 26765000
contract:
  address: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  name: RollupAdminLogic
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f#code
  proxy_of: '0x16ad566aaa05fe6977a033de2472c05c84cab724'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0xa5d23c69894241825daffb570c3c742c0f52df96'
value:
  usd: 408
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
  call: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  fn: outbox()(address)
  is: '0x1153a1e4b1523dff36f77d696bd6ebf2b0e7dabf'
  says: the rollup writes the states it confirms to this outbox
  for:
  - what
  - notes
- id: bridge
  call: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  fn: bridge()(address)
  is: '0x7983403dda368aa7d67145a9b81c5c517f364c42'
  says: the bridge that holds deposits and pays withdrawals
  for:
  - what
  - notes
- id: bridge-native
  call: '0x9c7beba8f6ef6643abd725e45a4e8387ef260649'
  fn: balanceOf(address)(uint256)
  args:
  - '0x7983403dda368aa7d67145a9b81c5c517f364c42'
  is: 3283202322644022974219385
  says: the bridge holds the chain's gas token G, which no price feed here values
  for:
  - notes
- id: gateway-1
  call: '0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2'
  fn: balanceOf(address)(uint256)
  args:
  - '0xb23988d9728ef147eaa02d602d7e067b6131a1bb'
  is: 172750000999999691
  says: the chain's token gateway 0xb23988d9 holds 0 WETH deposited for the chain
  for:
  - notes
- id: gateway-1-router
  call: '0xb23988d9728ef147eaa02d602d7e067b6131a1bb'
  fn: inbox()(address)
  is: '0x7ad2a94beff3294a31894cfb5ba4206957a53c19'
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
  call: '0x8d99372612e8cfe7163b1a453831bc40eaeb3cf3'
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
  logs: '0x8d99372612e8cfe7163b1a453831bc40eaeb3cf3'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0xc2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: 19898366
  to: 19898366
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - what
  - justification
  - notes
- id: module-root
  call: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  fn: wasmModuleRoot()(bytes32)
  is: '0x8a7513bf7bb3e3db04b0d982d0e973bcf57bf8b88aef7c6d03dba3a81a56a499'
  says: the replay the rollup runs, Nitro consensus-v51
  for:
  - what
  - notes
- id: replay-checks-cert
  ref: https://github.com/OffchainLabs/nitro/blob/03949e76071f048c850d721c7a378a2e4b3fbd09/daprovider/das/dasutil/dasutil.go#L237-L256
  says: at consensus-v51, the replay drops a batch with a bad certificate signature, but a valid one makes it fetch the data, with no fallback
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: module-root-tag
  ref: https://github.com/OffchainLabs/nitro/blob/b72783f5a8cccaf59884d78a1b1c1c0a073fa631/Dockerfile
  says: Nitro's Dockerfile pins consensus-v51's module root, 0x8a7513bf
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
  call: '0x8d99372612e8cfe7163b1a453831bc40eaeb3cf3'
  fn: isBatchPoster(address)(bool)
  args:
  - '0x85e70d857f6fad7ad4ffc3fc95fd0fd8c396a09d'
  is: true
  says: the batch poster
  for:
  - what
  - justification
  - notes
- id: poster-key
  code: '0x85e70d857f6fad7ad4ffc3fc95fd0fd8c396a09d'
  is: empty
  says: poster 0x85e70d85 is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-sent
  nonce: '0x85e70d857f6fad7ad4ffc3fc95fd0fd8c396a09d'
  min: 10615
  says: it has sent 10,615 transactions, so its public key is on chain
  for:
  - notes
- id: whitelist
  call: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  fn: validatorWhitelistDisabled()(bool)
  is: false
  says: only listed validators post states and open disputes
  for:
  - what
  - justification
  - notes
- id: validator-1
  call: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  fn: isValidator(address)(bool)
  args:
  - '0x16c1d3b4adb6f0f468fce7b802ce5aa0a2b06d03'
  is: true
  says: 0x16c1d3b4 is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-1-key
  code: '0x16c1d3b4adb6f0f468fce7b802ce5aa0a2b06d03'
  is: empty
  says: validator 0x16c1d3b4 is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-1-sent
  nonce: '0x16c1d3b4adb6f0f468fce7b802ce5aa0a2b06d03'
  min: 1985
  says: it has sent 1,985 transactions, so its public key is on chain
  for:
  - notes
- id: user-impl
  storage: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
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
  call: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  fn: confirmPeriodBlocks()(uint64)
  is: 40320
  says: a posted state waits 40,320 blocks, about 5.6 days
  for:
  - notes
- id: not-paused
  call: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  fn: paused()(bool)
  is: false
  says: the rollup is not paused
  for:
  - notes
- id: fast-confirmer
  call: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  fn: anyTrustFastConfirmer()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: no fast confirmer is set
  for:
  - what
  - notes
- id: owner
  call: '0x2807b1d5d94ca823ca7d8642a5f5ddac120ce48f'
  fn: owner()(address)
  is: '0xa5d23c69894241825daffb570c3c742c0f52df96'
  says: the rollup's owner, an upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1
  call: '0xa5d23c69894241825daffb570c3c742c0f52df96'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63'
  - '0xbd6e434db90fd8ad4e28d85c133ad34ca6fbfb6d'
  is: true
  says: 0xbd6e434d may act through the upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1-threshold
  call: '0xbd6e434db90fd8ad4e28d85c133ad34ca6fbfb6d'
  fn: getThreshold()(uint256)
  is: 3
  says: executor 0xbd6e434d is a Safe needing 3 of its 6 owners
  for:
  - justification
  - notes
- id: executor-1-owner-1
  nonce: '0xc946cdd415339e71005789be7168b7361ff8a636'
  min: 24
  says: owner 0xc946cdd4 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-owner-2
  nonce: '0xbaf322546cd7b6b4aacfb2d0a20fe80b00302508'
  min: 37
  says: owner 0xbaf32254 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-owner-3
  nonce: '0x580c6c1fc68a31f2009f79df7242810764c17a1a'
  min: 19
  says: owner 0x580c6c1f has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-invalidates
  call: '0xa5d23c69894241825daffb570c3c742c0f52df96'
  data: '0xbca8c7b50000000000000000000000008d99372612e8cfe7163b1a453831bc40eaeb3cf30000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0xbd6e434db90fd8ad4e28d85c133ad34ca6fbfb6d'
  is: 0x
  says: through the executor it can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: proxy-admin-owner
  call: '0xbbc3872e30c91ef69336937838c2a283f79f7e68'
  fn: owner()(address)
  is: '0xa5d23c69894241825daffb570c3c742c0f52df96'
  says: the ProxyAdmin of the inbox is owned by the upgrade executor
  for:
  - justification
  - action
  - notes
- id: inbox-admin
  storage: '0x8d99372612e8cfe7163b1a453831bc40eaeb3cf3'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x000000000000000000000000bbc3872e30c91ef69336937838c2a283f79f7e68'
  says: that ProxyAdmin administers the inbox
  for:
  - action
  - notes
- id: bridge-admin
  storage: '0x7983403dda368aa7d67145a9b81c5c517f364c42'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x000000000000000000000000bbc3872e30c91ef69336937838c2a283f79f7e68'
  says: that ProxyAdmin administers the bridge
  for:
  - action
  - notes
- id: outbox-admin
  storage: '0x1153a1e4b1523dff36f77d696bd6ebf2b0e7dabf'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x000000000000000000000000bbc3872e30c91ef69336937838c2a283f79f7e68'
  says: that ProxyAdmin administers the outbox
  for:
  - action
  - notes
- id: executor-other
  call: '0xa5d23c69894241825daffb570c3c742c0f52df96'
  data: '0xbca8c7b50000000000000000000000008d99372612e8cfe7163b1a453831bc40eaeb3cf30000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: another account is refused
  for:
  - notes
- id: invalidate
  call: '0x8d99372612e8cfe7163b1a453831bc40eaeb3cf3'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0xa5d23c69894241825daffb570c3c742c0f52df96'
  is: 0x
  says: the rollup's owner can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: invalidate-other
  call: '0x8d99372612e8cfe7163b1a453831bc40eaeb3cf3'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0x1111111111111111111111111111111111111111'
  reverts_with: '0x23295f0e0000000000000000000000001111111111111111111111111111111111111111000000000000000000000000a5d23c69894241825daffb570c3c742c0f52df96'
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
  tx: '0x1c24da451123663510802dab2747d1aa769bc6a26c9ee7453d22bfc83dff9fe6'
  to: '0x8d99372612e8cfe7163b1a453831bc40eaeb3cf3'
  ok: true
  says: the last committee batch, at block 26,339,972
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
- sequencerinbox-8d993726-da-committee-bls
- onestepproverhostio-ddad5e59-fault-proof-blob-opening
---

## What happens

G chain 1625 takes batches whose data only its committee vouches for, with BLS signatures. With the one committee key, a batch poster's key and one validator's key, an attacker posts a batch nobody else can read and a false state nobody can refute, then takes what the bridge pays out.

## Evidence

- [The inbox](https://sourcify.dev/#/lookup/0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324) admits a batch a registered committee keyset vouches for; [the replay](https://github.com/OffchainLabs/nitro/blob/03949e76071f048c850d721c7a378a2e4b3fbd09/daprovider/das/dasutil/dasutil.go#L237-L256) checks the BLS certificate, then needs the data itself.
- A dispute's last step over that data needs its bytes, [the prover](https://sourcify.dev/#/lookup/0xddad5e59d056078a4e67a9d42e21ce8057f22d60) says, and only the forger has them.
- [The bridge](https://etherscan.io/address/0x7983403dda368aa7d67145a9b81c5c517f364c42) pays withdrawals under the states the rollup confirms: $408 in gateway 0xb23988d9.

## Reviewer notes

### Mechanism

PQ-6: a BLS12-381 aggregate certificate checked with a pairing. The inbox admits a poster's batch with committee data under a registered keyset (634); 1 keyset registered: 1 key, 1 assumed honest, 1 to sign. The rollup runs Nitro consensus-v51, whose replay checks the certificate, then fetches the data by hash with no fallback (03949e76 daprovider/das/dasutil/dasutil.go 237-256). A dispute's last step over the data needs its bytes (OneStepProverHostIo 146). Fewest keys: the one committee key (BLS12-381); one batch poster key (one plain key that has signed); one listed validator (one plain key that has signed). A confirmed state writes its withdrawals' root to the outbox 0x1153a1e4.

Guards: the keyset setters are onlyRollupOwner, and the owner is the upgrade executor 0xa5d23c69; executors: 0xbd6e434d (3 of the 6 owner keys of Safe 0xbd6e434d, unregisters the keyset through it, refused from another account). Confirm period 40,320 blocks; BoLD. The upgrade executor owns the ProxyAdmin of the inbox, bridge and outbox, so an executor's keys (3 of the 6 owner keys of Safe 0xbd6e434d) could also upgrade the bridge itself; that is the executor's own exposure, not this path.

Invalidating the keyset leaves rollup mode: calldata, which the replay reads from L1, and blobs, whose KZG openings the replay and prover trust (onestepproverhostio-ddad5e59-fault-proof-blob-opening). A forged poster key can still post a blob batch, so the fix ends the blob path by an upgrade: MEDIUM.

### Checks

- Block 26,765,000; header facts from the scaffold.
- `value.usd`: $408 in gateway 0xb23988d9, escrow: what a confirmed false state releases. The bridge's gas token is not priced.
- Keysets decoded from SetValidKeyset at their blocks; every listed poster and validator's code and nonce read.
- No minting gateway: no L1 token of this chain's gateways was minted on a withdrawal; the L1 tokens there are escrowed.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26765000.
- 2027-01-02: filed for #7591, AnyTrust chains besides Nova.
