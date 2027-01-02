---
id: rollupadminlogic-b55002d2-dac-certificate
format: 2
title: Reya confirms a false state if its data committee keys are forged
status: candidate
severity: MEDIUM
justification: Forged committee, poster and validator keys confirm a false state; ending the blob path too takes an upgrade.
category: classical-exposure
pattern: PQ-6
study: null
as_of: 2027-01-02
block: 26765000
contract:
  address: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
  name: RollupAdminLogic
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xb55002d2795217fd3b91ecbb3385ba9a231e5327#code
  proxy_of: '0x16ad566aaa05fe6977a033de2472c05c84cab724'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0x07390626b8bc2c04b1d93c7d246a0629198d7868'
value:
  usd: 64235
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
  call: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
  fn: outbox()(address)
  is: '0x3f373b0a7dcee7b7bcfc16df85cfae18388542c9'
  says: the rollup writes the states it confirms to this outbox
  for:
  - what
  - notes
- id: bridge
  call: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
  fn: bridge()(address)
  is: '0x383c03c4eff819e73409dbc690755a9992393814'
  says: the bridge that holds deposits and pays withdrawals
  for:
  - what
  - notes
- id: bridge-eth
  call: '0x0000000000000000000000000000000000000abc'
  data: '0x00000000'
  override:
    '0x0000000000000000000000000000000000000abc':
      code: '0x73383c03c4eff819e73409dbc690755a99923938143160005260206000f3'
  is: '0x000000000000000000000000000000000000000000000002473f146b9f365cdb'
  says: 'a probe reading the bridge''s balance: 42.03 ETH'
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
  source: '0xe4be5495054fe4fa4ea5972219484984927681e3'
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
  source: '0xe4be5495054fe4fa4ea5972219484984927681e3'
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
  call: '0x6ca2a628fb690bd431f4aa608655ce37c66aff9d'
  fn: isValidKeysetHash(bytes32)(bool)
  args:
  - '0x327553d670221748afdebbd9f69c2155af3a7d250cde02114be771aa303dafdd'
  is: true
  says: this committee keyset is registered
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: keyset-size
  logs: '0x6ca2a628fb690bd431f4aa608655ce37c66aff9d'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0x327553d670221748afdebbd9f69c2155af3a7d250cde02114be771aa303dafdd'
  from: 19347428
  to: 19347428
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - what
  - justification
  - notes
- id: keyset-2
  call: '0x6ca2a628fb690bd431f4aa608655ce37c66aff9d'
  fn: isValidKeysetHash(bytes32)(bool)
  args:
  - '0xc2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  is: true
  says: another keyset is registered too
  for:
  - notes
- id: keyset-2-size
  logs: '0x6ca2a628fb690bd431f4aa608655ce37c66aff9d'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0xc2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: 25688162
  to: 25688162
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - notes
- id: module-root
  call: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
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
  call: '0x6ca2a628fb690bd431f4aa608655ce37c66aff9d'
  fn: isBatchPoster(address)(bool)
  args:
  - '0x312f51c032ea949b824381acb7b3f2c712593802'
  is: true
  says: the batch poster
  for:
  - what
  - justification
  - notes
- id: poster-key
  code: '0x312f51c032ea949b824381acb7b3f2c712593802'
  is: empty
  says: poster 0x312f51c0 is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-sent
  nonce: '0x312f51c032ea949b824381acb7b3f2c712593802'
  min: 35334
  says: it has sent 35,334 transactions, so its public key is on chain
  for:
  - notes
- id: whitelist
  call: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
  fn: validatorWhitelistDisabled()(bool)
  is: false
  says: only listed validators post states and open disputes
  for:
  - what
  - justification
  - notes
- id: validator-1
  call: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
  fn: isValidator(address)(bool)
  args:
  - '0x3ec947f2a6690a4a82e0ac59ff0837474572cee5'
  is: true
  says: 0x3ec947f2 is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-1-key
  code: '0x3ec947f2a6690a4a82e0ac59ff0837474572cee5'
  is: empty
  says: validator 0x3ec947f2 is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-1-sent
  nonce: '0x3ec947f2a6690a4a82e0ac59ff0837474572cee5'
  min: 13828
  says: it has sent 13,828 transactions, so its public key is on chain
  for:
  - notes
- id: user-impl
  storage: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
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
  call: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
  fn: confirmPeriodBlocks()(uint64)
  is: 45818
  says: a posted state waits 45,818 blocks, about 6.4 days
  for:
  - notes
- id: not-paused
  call: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
  fn: paused()(bool)
  is: false
  says: the rollup is not paused
  for:
  - notes
- id: fast-confirmer
  call: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
  fn: anyTrustFastConfirmer()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: no fast confirmer is set
  for:
  - what
  - notes
- id: owner
  call: '0xb55002d2795217fd3b91ecbb3385ba9a231e5327'
  fn: owner()(address)
  is: '0x07390626b8bc2c04b1d93c7d246a0629198d7868'
  says: the rollup's owner, an upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1
  call: '0x07390626b8bc2c04b1d93c7d246a0629198d7868'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63'
  - '0x4a4962275df8c60a80d3a25faec5aa7de116a746'
  is: true
  says: 0x4a496227 may act through the upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1-threshold
  call: '0x4a4962275df8c60a80d3a25faec5aa7de116a746'
  fn: getThreshold()(uint256)
  is: 4
  says: executor 0x4a496227 is a Safe needing 4 of its 11 owners
  for:
  - justification
  - notes
- id: executor-1-owner-1
  nonce: '0xcdc931935768c0562afe989a366a3dc4d52f4853'
  min: 1
  says: owner 0xcdc93193 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-owner-2
  nonce: '0xa9fccc53f1c9095da867bd648683f8bdccc78d09'
  min: 56
  says: owner 0xa9fccc53 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-owner-3
  nonce: '0x6bb4249858ee19b6abc071ad26bee690baa783a6'
  min: 81
  says: owner 0x6bb42498 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-owner-4
  nonce: '0x2103c69696cb2d3779f5445393808239034e911c'
  min: 16
  says: owner 0x2103c696 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-invalidates
  call: '0x07390626b8bc2c04b1d93c7d246a0629198d7868'
  data: '0xbca8c7b50000000000000000000000006ca2a628fb690bd431f4aa608655ce37c66aff9d0000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860327553d670221748afdebbd9f69c2155af3a7d250cde02114be771aa303dafdd00000000000000000000000000000000000000000000000000000000'
  from: '0x4a4962275df8c60a80d3a25faec5aa7de116a746'
  is: 0x
  says: through the executor it can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: proxy-admin-owner
  call: '0x74627dd54fa6e94c87f12dbadaec275758f51df9'
  fn: owner()(address)
  is: '0x07390626b8bc2c04b1d93c7d246a0629198d7868'
  says: the ProxyAdmin of the inbox is owned by the upgrade executor
  for:
  - justification
  - action
  - notes
- id: inbox-admin
  storage: '0x6ca2a628fb690bd431f4aa608655ce37c66aff9d'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000074627dd54fa6e94c87f12dbadaec275758f51df9'
  says: that ProxyAdmin administers the inbox
  for:
  - action
  - notes
- id: bridge-admin
  storage: '0x383c03c4eff819e73409dbc690755a9992393814'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000074627dd54fa6e94c87f12dbadaec275758f51df9'
  says: that ProxyAdmin administers the bridge
  for:
  - action
  - notes
- id: outbox-admin
  storage: '0x3f373b0a7dcee7b7bcfc16df85cfae18388542c9'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000074627dd54fa6e94c87f12dbadaec275758f51df9'
  says: that ProxyAdmin administers the outbox
  for:
  - action
  - notes
- id: executor-other
  call: '0x07390626b8bc2c04b1d93c7d246a0629198d7868'
  data: '0xbca8c7b50000000000000000000000006ca2a628fb690bd431f4aa608655ce37c66aff9d0000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860327553d670221748afdebbd9f69c2155af3a7d250cde02114be771aa303dafdd00000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: another account is refused
  for:
  - notes
- id: invalidate
  call: '0x6ca2a628fb690bd431f4aa608655ce37c66aff9d'
  data: '0x84420860327553d670221748afdebbd9f69c2155af3a7d250cde02114be771aa303dafdd'
  from: '0x07390626b8bc2c04b1d93c7d246a0629198d7868'
  is: 0x
  says: the rollup's owner can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: invalidate-other
  call: '0x6ca2a628fb690bd431f4aa608655ce37c66aff9d'
  data: '0x84420860327553d670221748afdebbd9f69c2155af3a7d250cde02114be771aa303dafdd'
  from: '0x1111111111111111111111111111111111111111'
  reverts_with: '0x23295f0e000000000000000000000000111111111111111111111111111111111111111100000000000000000000000007390626b8bc2c04b1d93c7d246a0629198d7868'
  says: another account is refused
  for:
  - notes
- id: keyset-owner
  source: '0xe4be5495054fe4fa4ea5972219484984927681e3'
  file: src/bridge/SequencerInbox.sol
  line: 106
  has: if (msg.sender != rollup.owner()) revert NotOwner(msg.sender, rollup.owner());
  says: the keyset setters check the caller against rollup.owner()
  for:
  - justification
  - notes
- id: set-keyset
  source: '0xe4be5495054fe4fa4ea5972219484984927681e3'
  file: src/bridge/SequencerInbox.sol
  lines:
  - 824
  - 826
  has: ) external onlyRollupOwner {
  says: setValidKeyset, which registers a committee, is onlyRollupOwner
  for:
  - notes
- id: invalidate-keyset
  source: '0xe4be5495054fe4fa4ea5972219484984927681e3'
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
  tx: '0xae1f1875f81ce7be10c761c4b1c8c677eca68504cdc418c78899fd3b736055b7'
  to: '0x6ca2a628fb690bd431f4aa608655ce37c66aff9d'
  ok: true
  says: the last committee batch, at block 26,764,096
  for:
  - notes
- id: blob-path
  source: '0xe4be5495054fe4fa4ea5972219484984927681e3'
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
- sequencerinbox-6ca2a628-da-committee-bls
- onestepproverhostio-ddad5e59-fault-proof-blob-opening
---

## What happens

Reya takes batches whose data only its committee vouches for, with BLS signatures. With the one committee key, a batch poster's key and one validator's key, an attacker posts a batch nobody else can read and a false state nobody can refute, then takes what the bridge pays out.

## Evidence

- [The inbox](https://routescan.io/address/0xe4be5495054fe4fa4ea5972219484984927681e3/contract/1/code) admits a batch a registered committee keyset vouches for; [the replay](https://github.com/OffchainLabs/nitro/blob/dfab1dea5c8d2c5089eb26d22ad6239bb78cfa5d/daprovider/anytrust/util/util.go#L259-L278) checks the BLS certificate, then needs the data itself.
- A dispute's last step over that data needs its bytes, [the prover](https://sourcify.dev/#/lookup/0xddad5e59d056078a4e67a9d42e21ce8057f22d60) says, and only the forger has them.
- [The bridge](https://etherscan.io/address/0x383c03c4eff819e73409dbc690755a9992393814) pays withdrawals under the states the rollup confirms: 42.03 ETH in the bridge.

## Reviewer notes

### Mechanism

PQ-6: a BLS12-381 aggregate certificate checked with a pairing. The inbox admits a poster's batch with committee data under a registered keyset (634); 2 keysets registered: 1 key, 1 assumed honest, 1 to sign, 1 key, 1 assumed honest, 1 to sign. The rollup runs Nitro consensus-v61, whose replay checks the certificate, then fetches the data by hash with no fallback (dfab1dea daprovider/anytrust/util/util.go 259-278). A dispute's last step over the data needs its bytes (OneStepProverHostIo 146). Fewest keys: the one committee key (BLS12-381); one batch poster key (one plain key that has signed); one listed validator (one plain key that has signed). A confirmed state writes its withdrawals' root to the outbox 0x3f373b0a.

Guards: the keyset setters are onlyRollupOwner, and the owner is the upgrade executor 0x07390626; executors: 0x4a496227 (4 of the 11 owner keys of Safe 0x4a496227, unregisters the keyset through it, refused from another account). Confirm period 45,818 blocks; BoLD. The upgrade executor owns the ProxyAdmin of the inbox, bridge and outbox, so an executor's keys (4 of the 11 owner keys of Safe 0x4a496227) could also upgrade the bridge itself; that is the executor's own exposure, not this path.

Invalidating the keyset leaves rollup mode: calldata, which the replay reads from L1, and blobs, whose KZG openings the replay and prover trust (onestepproverhostio-ddad5e59-fault-proof-blob-opening). A forged poster key can still post a blob batch, so the fix ends the blob path by an upgrade: MEDIUM.

### Checks

- Block 26,765,000; header facts from the scaffold.
- `value.usd`: 42.03 ETH in the bridge, escrow: what a confirmed false state releases.
- Keysets decoded from SetValidKeyset at their blocks; every listed poster and validator's code and nonce read.
- No minting gateway: no L1 token of this chain's gateways was minted on a withdrawal; the L1 tokens there are escrowed.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26765000.
- 2027-01-02: filed for #7591, AnyTrust chains besides Nova.
