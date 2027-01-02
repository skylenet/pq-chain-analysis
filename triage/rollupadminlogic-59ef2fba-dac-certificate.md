---
id: rollupadminlogic-59ef2fba-dac-certificate
format: 2
title: Chain 98865 confirms a false state if its data committee keys are forged
status: candidate
severity: MEDIUM
justification: Forged committee, poster and validator keys confirm a false state; ending the blob path too takes an upgrade.
category: classical-exposure
pattern: PQ-6
study: null
as_of: 2027-01-02
block: 26765000
contract:
  address: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  name: RollupAdminLogic
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9#code
  proxy_of: '0x431ceb4ec80752304e7f19e72eb599074cf5a202'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0x37de3606f1f035fa1e3ad0c974634b3c75f83f33'
value:
  usd: 36394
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
  call: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  fn: outbox()(address)
  is: '0x4e3c79bf30fc3d4cf975de1596e7fb9bfd0bf192'
  says: the rollup writes the states it confirms to this outbox
  for:
  - what
  - notes
- id: bridge
  call: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  fn: bridge()(address)
  is: '0xd53645c6b5e19b3ce2d00ba27d734dcc928fcc54'
  says: the bridge that holds deposits and pays withdrawals
  for:
  - what
  - notes
- id: bridge-eth
  call: '0x0000000000000000000000000000000000000abc'
  data: '0x00000000'
  override:
    '0x0000000000000000000000000000000000000abc':
      code: '0x73d53645c6b5e19b3ce2d00ba27d734dcc928fcc543160005260206000f3'
  is: '0x0000000000000000000000000000000000000000000000014777dafa3659b31a'
  says: 'a probe reading the bridge''s balance: 23.60 ETH'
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
- id: gateway-1
  call: '0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48'
  fn: balanceOf(address)(uint256)
  args:
  - '0x809c22358bedf8fc8b51333bd2375af2b2d22a89'
  is: 329000000
  says: the chain's token gateway 0x809c2235 holds 329 USDC deposited for the chain
  for:
  - notes
- id: gateway-1-router
  call: '0x809c22358bedf8fc8b51333bd2375af2b2d22a89'
  fn: inbox()(address)
  is: '0xc45276467bdb1a9d083010c7ca7fe2d593a10d01'
  says: that gateway sends to this chain's inbox
  for:
  - notes
- id: das-rule
  source: '0x734b78823c4d979045ec23f38b54a070df7769ff'
  file: src/bridge/SequencerInbox.sol
  line: 598
  has: if (!dasKeySetInfo[dasKeysetHash].isValidKeyset) revert NoSuchKeyset(dasKeysetHash);
  says: a batch that points to committee data is admitted if its keyset is registered
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: poster-rule
  source: '0x734b78823c4d979045ec23f38b54a070df7769ff'
  file: src/bridge/SequencerInbox.sol
  line: 366
  has: if (!isBatchPoster[msg.sender]) revert NotBatchPoster();
  says: only a batch poster may post a batch
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: keyset
  call: '0x3fd761a6efc2137f03f03da3d46933dd2e6ff0bb'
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
  logs: '0x3fd761a6efc2137f03f03da3d46933dd2e6ff0bb'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0xc2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: 20895112
  to: 20895112
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - what
  - justification
  - notes
- id: module-root
  call: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  fn: wasmModuleRoot()(bytes32)
  is: '0x184884e1eb9fefdc158f6c8ac912bb183bf3cf83f0090317e0bc4ac5860baa39'
  says: the replay the rollup runs, Nitro consensus-v32
  for:
  - what
  - notes
- id: replay-checks-cert
  ref: https://github.com/OffchainLabs/nitro/blob/ce7d035d21a74c080c31eeb35f6e8c1089332f85/arbstate/inbox.go#L249-L265
  says: at consensus-v32, the replay drops a batch with a bad certificate signature, but a valid one makes it fetch the data, with no fallback
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: module-root-tag
  ref: https://github.com/OffchainLabs/nitro/blob/b72783f5a8cccaf59884d78a1b1c1c0a073fa631/Dockerfile
  says: Nitro's Dockerfile pins consensus-v32's module root, 0x184884e1
  for:
  - notes
- id: preimage
  source: '0x231173cc90cb8486a7dbd1733b5105254316d50a'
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
  call: '0x3fd761a6efc2137f03f03da3d46933dd2e6ff0bb'
  fn: isBatchPoster(address)(bool)
  args:
  - '0x17f187d978664c96ffd655996a45e085c403ad8b'
  is: true
  says: the batch poster
  for:
  - what
  - justification
  - notes
- id: poster-key
  code: '0x17f187d978664c96ffd655996a45e085c403ad8b'
  is: empty
  says: poster 0x17f187d9 is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-sent
  nonce: '0x17f187d978664c96ffd655996a45e085c403ad8b'
  min: 619
  says: it has sent 619 transactions, so its public key is on chain
  for:
  - notes
- id: whitelist
  call: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  fn: validatorWhitelistDisabled()(bool)
  is: false
  says: only listed validators post states and open disputes
  for:
  - what
  - justification
  - notes
- id: validator-1
  call: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  fn: isValidator(address)(bool)
  args:
  - '0x9dfaa1770bce35eab6a163d3cde6ca1f3ff7ea66'
  is: true
  says: 0x9dfaa177 is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-1-key
  code: '0x9dfaa1770bce35eab6a163d3cde6ca1f3ff7ea66'
  is: empty
  says: validator 0x9dfaa177 is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-1-sent
  nonce: '0x9dfaa1770bce35eab6a163d3cde6ca1f3ff7ea66'
  min: 493
  says: it has sent 493 transactions, so its public key is on chain
  for:
  - notes
- id: user-impl
  storage: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  slot: '0x2b1dbce74324248c222f0ec2d5ed7bd323cfc425b336f0253c5ccfda7265546d'
  is: '0x000000000000000000000000973eb5a5993717a6b1c28aa6d7b1dbf97a538e54'
  says: non-admin calls run the user logic 0x973eb5a5
  for:
  - notes
- id: confirm
  source: '0x973eb5a5993717a6b1c28aa6d7b1dbf97a538e54'
  file: src/rollup/RollupUserLogic.sol
  line: 162
  has: function confirmNextNode(bytes32 blockHash, bytes32 sendRoot) external onlyValidator {
  says: a listed validator confirms a state; no other approval is asked
  for:
  - what
  - justification
  - notes
- id: send-root
  source: '0x973eb5a5993717a6b1c28aa6d7b1dbf97a538e54'
  file: src/rollup/RollupCore.sol
  line: 317
  has: outbox.updateSendRoot(sendRoot, blockHash);
  says: confirming a state writes its withdrawals' root to the outbox
  for:
  - what
  - notes
- id: confirm-period
  call: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  fn: confirmPeriodBlocks()(uint64)
  is: 40320
  says: a posted state waits 40,320 blocks, about 5.6 days
  for:
  - notes
- id: not-paused
  call: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  fn: paused()(bool)
  is: true
  says: the rollup is paused
  for:
  - notes
- id: fast-confirmer
  call: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  fn: anyTrustFastConfirmer()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: no fast confirmer is set
  for:
  - what
  - notes
- id: owner
  call: '0x59ef2fba6ed4366cb1c3f67f232aaf824b536ab9'
  fn: owner()(address)
  is: '0x37de3606f1f035fa1e3ad0c974634b3c75f83f33'
  says: the rollup's owner, an upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1
  call: '0x37de3606f1f035fa1e3ad0c974634b3c75f83f33'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63'
  - '0xb6a64cc86dfd439a5298f8fd8c01eaed8e27d312'
  is: true
  says: 0xb6a64cc8 may act through the upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1-key
  code: '0xb6a64cc86dfd439a5298f8fd8c01eaed8e27d312'
  is: empty
  says: executor 0xb6a64cc8 is a plain ECDSA key
  for:
  - justification
  - notes
- id: executor-1-sent
  nonce: '0xb6a64cc86dfd439a5298f8fd8c01eaed8e27d312'
  min: 9
  says: it has sent 9 transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-invalidates
  call: '0x37de3606f1f035fa1e3ad0c974634b3c75f83f33'
  data: '0xbca8c7b50000000000000000000000003fd761a6efc2137f03f03da3d46933dd2e6ff0bb0000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0xb6a64cc86dfd439a5298f8fd8c01eaed8e27d312'
  is: 0x
  says: through the executor it can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: executor-2
  call: '0x37de3606f1f035fa1e3ad0c974634b3c75f83f33'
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
- id: executor-2-threshold
  call: '0x4a4962275df8c60a80d3a25faec5aa7de116a746'
  fn: getThreshold()(uint256)
  is: 4
  says: executor 0x4a496227 is a Safe needing 4 of its 11 owners
  for:
  - justification
  - notes
- id: executor-2-owner-1
  nonce: '0xcdc931935768c0562afe989a366a3dc4d52f4853'
  min: 1
  says: owner 0xcdc93193 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-2-owner-2
  nonce: '0xa9fccc53f1c9095da867bd648683f8bdccc78d09'
  min: 56
  says: owner 0xa9fccc53 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-2-owner-3
  nonce: '0x6bb4249858ee19b6abc071ad26bee690baa783a6'
  min: 81
  says: owner 0x6bb42498 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-2-owner-4
  nonce: '0x2103c69696cb2d3779f5445393808239034e911c'
  min: 16
  says: owner 0x2103c696 has signed transactions, so its public key is on chain
  for:
  - notes
- id: executor-2-invalidates
  call: '0x37de3606f1f035fa1e3ad0c974634b3c75f83f33'
  data: '0xbca8c7b50000000000000000000000003fd761a6efc2137f03f03da3d46933dd2e6ff0bb0000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0x4a4962275df8c60a80d3a25faec5aa7de116a746'
  is: 0x
  says: through the executor it can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: proxy-admin-owner
  call: '0x5510c05bfc3125f12b7c6c7ea36d6100a2947f62'
  fn: owner()(address)
  is: '0x37de3606f1f035fa1e3ad0c974634b3c75f83f33'
  says: the ProxyAdmin of the inbox is owned by the upgrade executor
  for:
  - justification
  - action
  - notes
- id: inbox-admin
  storage: '0x3fd761a6efc2137f03f03da3d46933dd2e6ff0bb'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x0000000000000000000000005510c05bfc3125f12b7c6c7ea36d6100a2947f62'
  says: that ProxyAdmin administers the inbox
  for:
  - action
  - notes
- id: bridge-admin
  storage: '0xd53645c6b5e19b3ce2d00ba27d734dcc928fcc54'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x0000000000000000000000005510c05bfc3125f12b7c6c7ea36d6100a2947f62'
  says: that ProxyAdmin administers the bridge
  for:
  - action
  - notes
- id: outbox-admin
  storage: '0x4e3c79bf30fc3d4cf975de1596e7fb9bfd0bf192'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x0000000000000000000000005510c05bfc3125f12b7c6c7ea36d6100a2947f62'
  says: that ProxyAdmin administers the outbox
  for:
  - action
  - notes
- id: executor-other
  call: '0x37de3606f1f035fa1e3ad0c974634b3c75f83f33'
  data: '0xbca8c7b50000000000000000000000003fd761a6efc2137f03f03da3d46933dd2e6ff0bb0000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: another account is refused
  for:
  - notes
- id: invalidate
  call: '0x3fd761a6efc2137f03f03da3d46933dd2e6ff0bb'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0x37de3606f1f035fa1e3ad0c974634b3c75f83f33'
  is: 0x
  says: the rollup's owner can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: invalidate-other
  call: '0x3fd761a6efc2137f03f03da3d46933dd2e6ff0bb'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0x1111111111111111111111111111111111111111'
  reverts_with: '0x23295f0e000000000000000000000000111111111111111111111111111111111111111100000000000000000000000037de3606f1f035fa1e3ad0c974634b3c75f83f33'
  says: another account is refused
  for:
  - notes
- id: keyset-owner
  source: '0x734b78823c4d979045ec23f38b54a070df7769ff'
  file: src/bridge/SequencerInbox.sol
  line: 99
  has: if (msg.sender != rollup.owner()) revert NotOwner(msg.sender, rollup.owner());
  says: the keyset setters check the caller against rollup.owner()
  for:
  - justification
  - notes
- id: set-keyset
  source: '0x734b78823c4d979045ec23f38b54a070df7769ff'
  file: src/bridge/SequencerInbox.sol
  line: 751
  has: function setValidKeyset(bytes calldata keysetBytes) external onlyRollupOwner {
  says: setValidKeyset, which registers a committee, is onlyRollupOwner
  for:
  - notes
- id: invalidate-keyset
  source: '0x734b78823c4d979045ec23f38b54a070df7769ff'
  file: src/bridge/SequencerInbox.sol
  line: 770
  has: function invalidateKeysetHash(bytes32 ksHash) external onlyRollupOwner {
  says: invalidateKeysetHash, which unregisters one, is onlyRollupOwner
  for:
  - justification
  - action
  - notes
- id: das-batch
  tx: '0x40e287d4a6fed6e46330dc27a5e755f67bee74d295e3081989916a3d8da6e2e5'
  to: '0x3fd761a6efc2137f03f03da3d46933dd2e6ff0bb'
  ok: true
  says: the last committee batch, at block 23,834,285
  for:
  - notes
- id: blob-path
  source: '0x734b78823c4d979045ec23f38b54a070df7769ff'
  file: src/bridge/SequencerInbox.sol
  line: 408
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
- onestepproverhostio-231173cc-fault-proof-blob-opening
---

## What happens

Chain 98865 takes batches whose data only its committee vouches for, with BLS signatures. With the one committee key, a batch poster's key and one validator's key, an attacker posts a batch nobody else can read and a false state nobody can refute, then takes what the bridge pays out.

## Evidence

- [The inbox](https://routescan.io/address/0x734b78823c4d979045ec23f38b54a070df7769ff/contract/1/code) admits a batch a registered committee keyset vouches for; [the replay](https://github.com/OffchainLabs/nitro/blob/ce7d035d21a74c080c31eeb35f6e8c1089332f85/arbstate/inbox.go#L249-L265) checks the BLS certificate, then needs the data itself.
- A dispute's last step over that data needs its bytes, [the prover](https://sourcify.dev/#/lookup/0x231173cc90cb8486a7dbd1733b5105254316d50a) says, and only the forger has them.
- [The bridge](https://etherscan.io/address/0xd53645c6b5e19b3ce2d00ba27d734dcc928fcc54) pays withdrawals under the states the rollup confirms: 23.60 ETH in the bridge and $329 in gateway 0x809c2235.

## Reviewer notes

### Mechanism

PQ-6: a BLS12-381 aggregate certificate checked with a pairing. The inbox admits a poster's batch with committee data under a registered keyset (598); 1 keyset registered: 1 key, 1 assumed honest, 1 to sign. The rollup runs Nitro consensus-v32, whose replay checks the certificate, then fetches the data by hash with no fallback (ce7d035d arbstate/inbox.go 249-265). A dispute's last step over the data needs its bytes (OneStepProverHostIo 162). Fewest keys: the one committee key (BLS12-381); one batch poster key (one plain key that has signed); one listed validator (one plain key that has signed). A confirmed state writes its withdrawals' root to the outbox 0x4e3c79bf.

Guards: the keyset setters are onlyRollupOwner, and the owner is the upgrade executor 0x37de3606; executors: 0xb6a64cc8 (one plain key that has signed, unregisters the keyset through it, refused from another account); 0x4a496227 (4 of the 11 owner keys of Safe 0x4a496227, unregisters the keyset through it, refused from another account). Confirm period 40,320 blocks; legacy staking. Fewer keys than the committee path: the upgrade executor owns the ProxyAdmin of the inbox, bridge and outbox, so an executor's keys (one plain key that has signed, 4 of the 11 owner keys of Safe 0x4a496227) could also upgrade the bridge itself; that is the executor's own exposure, not this path.

Invalidating the keyset leaves rollup mode: calldata, which the replay reads from L1, and blobs, whose KZG openings the replay and prover trust (onestepproverhostio-231173cc-fault-proof-blob-opening). A forged poster key can still post a blob batch, so the fix ends the blob path by an upgrade: MEDIUM.

### Checks

- Block 26,765,000; header facts from the scaffold.
- `value.usd`: 23.60 ETH in the bridge, $329 in gateway 0x809c2235, escrow: what a confirmed false state releases.
- Keysets decoded from SetValidKeyset at their blocks; every listed poster and validator's code and nonce read.
- No minting gateway: no L1 token of this chain's gateways was minted on a withdrawal; the L1 tokens there are escrowed.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26765000.
- 2027-01-02: filed for #7591, AnyTrust chains besides Nova.
