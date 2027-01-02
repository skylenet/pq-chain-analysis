---
id: rollupadminlogic-aa1f312f-dac-certificate
format: 2
title: RENTA chain 73682 confirms a false state if its data committee keys are forged
status: candidate
severity: MEDIUM
justification: Forged committee, poster and validator keys confirm a false state; ending the blob path too takes an upgrade.
category: classical-exposure
pattern: PQ-6
study: null
as_of: 2027-01-02
block: 26765000
contract:
  address: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
  name: RollupAdminLogic
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xaa1f312ffebdc9477291f75140dd1b10147985e7#code
  proxy_of: '0x16ad566aaa05fe6977a033de2472c05c84cab724'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0x4df3c1945260d035e3165f22f2a2e531fee82b70'
value:
  usd: 10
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
  call: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
  fn: outbox()(address)
  is: '0xcbb2604e8ac9a060b826f205614528d0cd011092'
  says: the rollup writes the states it confirms to this outbox
  for:
  - what
  - notes
- id: bridge
  call: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
  fn: bridge()(address)
  is: '0xb900fac6622503b73e0e022ec482b488aa38ea64'
  says: the bridge that holds deposits and pays withdrawals
  for:
  - what
  - notes
- id: bridge-native
  call: '0x792905a8b7c0a22d56e78e849f95c162018a4e2d'
  fn: balanceOf(address)(uint256)
  args:
  - '0xb900fac6622503b73e0e022ec482b488aa38ea64'
  is: 767138516919773417858475884
  says: the bridge holds the chain's gas token RENTA, which no price feed here values
  for:
  - notes
- id: gateway-1
  call: '0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48'
  fn: balanceOf(address)(uint256)
  args:
  - '0x9412053caa90591461cfe5231cb81647073f360a'
  is: 10000000
  says: the chain's token gateway 0x9412053c holds 10 USDC deposited for the chain
  for:
  - notes
- id: gateway-1-router
  call: '0x9412053caa90591461cfe5231cb81647073f360a'
  fn: inbox()(address)
  is: '0x455d6d241b382b721139520a9b4799a655cd8edd'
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
  call: '0x702a220581cf53344b76d75dfbb257044cf818b7'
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
  logs: '0x702a220581cf53344b76d75dfbb257044cf818b7'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0xc2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: 22597772
  to: 22597772
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - what
  - justification
  - notes
- id: module-root
  call: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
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
  call: '0x702a220581cf53344b76d75dfbb257044cf818b7'
  fn: isBatchPoster(address)(bool)
  args:
  - '0xb9b2aeae8d160a5bf9cb7fe7b2c8b58c0293fd5e'
  is: true
  says: the batch poster
  for:
  - what
  - justification
  - notes
- id: poster-key
  code: '0xb9b2aeae8d160a5bf9cb7fe7b2c8b58c0293fd5e'
  is: empty
  says: poster 0xb9b2aeae is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-sent
  nonce: '0xb9b2aeae8d160a5bf9cb7fe7b2c8b58c0293fd5e'
  min: 7304
  says: it has sent 7,304 transactions, so its public key is on chain
  for:
  - notes
- id: whitelist
  call: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
  fn: validatorWhitelistDisabled()(bool)
  is: false
  says: only listed validators post states and open disputes
  for:
  - what
  - justification
  - notes
- id: validator-1
  call: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
  fn: isValidator(address)(bool)
  args:
  - '0x006f5b7e2d58fb4e53dedab8802fcdf2a5441dc7'
  is: true
  says: 0x006f5b7e is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-1-key
  code: '0x006f5b7e2d58fb4e53dedab8802fcdf2a5441dc7'
  is: empty
  says: validator 0x006f5b7e is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-1-sent
  nonce: '0x006f5b7e2d58fb4e53dedab8802fcdf2a5441dc7'
  min: 1256
  says: it has sent 1,256 transactions, so its public key is on chain
  for:
  - notes
- id: user-impl
  storage: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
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
  call: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
  fn: confirmPeriodBlocks()(uint64)
  is: 40320
  says: a posted state waits 40,320 blocks, about 5.6 days
  for:
  - notes
- id: not-paused
  call: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
  fn: paused()(bool)
  is: false
  says: the rollup is not paused
  for:
  - notes
- id: fast-confirmer
  call: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
  fn: anyTrustFastConfirmer()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: no fast confirmer is set
  for:
  - what
  - notes
- id: owner
  call: '0xaa1f312ffebdc9477291f75140dd1b10147985e7'
  fn: owner()(address)
  is: '0x4df3c1945260d035e3165f22f2a2e531fee82b70'
  says: the rollup's owner, an upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1
  call: '0x4df3c1945260d035e3165f22f2a2e531fee82b70'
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
  call: '0x4df3c1945260d035e3165f22f2a2e531fee82b70'
  data: '0xbca8c7b5000000000000000000000000702a220581cf53344b76d75dfbb257044cf818b70000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0x4a4962275df8c60a80d3a25faec5aa7de116a746'
  is: 0x
  says: through the executor it can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: proxy-admin-owner
  call: '0xbef0731deb5e858507e31fa4a5e4463c9c3487d7'
  fn: owner()(address)
  is: '0x4df3c1945260d035e3165f22f2a2e531fee82b70'
  says: the ProxyAdmin of the inbox is owned by the upgrade executor
  for:
  - justification
  - action
  - notes
- id: inbox-admin
  storage: '0x702a220581cf53344b76d75dfbb257044cf818b7'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x000000000000000000000000bef0731deb5e858507e31fa4a5e4463c9c3487d7'
  says: that ProxyAdmin administers the inbox
  for:
  - action
  - notes
- id: bridge-admin
  storage: '0xb900fac6622503b73e0e022ec482b488aa38ea64'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x000000000000000000000000bef0731deb5e858507e31fa4a5e4463c9c3487d7'
  says: that ProxyAdmin administers the bridge
  for:
  - action
  - notes
- id: outbox-admin
  storage: '0xcbb2604e8ac9a060b826f205614528d0cd011092'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x000000000000000000000000bef0731deb5e858507e31fa4a5e4463c9c3487d7'
  says: that ProxyAdmin administers the outbox
  for:
  - action
  - notes
- id: executor-other
  call: '0x4df3c1945260d035e3165f22f2a2e531fee82b70'
  data: '0xbca8c7b5000000000000000000000000702a220581cf53344b76d75dfbb257044cf818b70000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: another account is refused
  for:
  - notes
- id: invalidate
  call: '0x702a220581cf53344b76d75dfbb257044cf818b7'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0x4df3c1945260d035e3165f22f2a2e531fee82b70'
  is: 0x
  says: the rollup's owner can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: invalidate-other
  call: '0x702a220581cf53344b76d75dfbb257044cf818b7'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0x1111111111111111111111111111111111111111'
  reverts_with: '0x23295f0e00000000000000000000000011111111111111111111111111111111111111110000000000000000000000004df3c1945260d035e3165f22f2a2e531fee82b70'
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
  tx: '0x9b693fdb01c1f2c95932a8b45a25fcf30cefb070f50b181618c8feea327404df'
  to: '0x702a220581cf53344b76d75dfbb257044cf818b7'
  ok: true
  says: the last committee batch, at block 26,102,517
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
- sequencerinbox-702a2205-da-committee-bls
- onestepproverhostio-ddad5e59-fault-proof-blob-opening
---

## What happens

RENTA chain 73682 takes batches whose data only its committee vouches for, with BLS signatures. With the one committee key, a batch poster's key and one validator's key, an attacker posts a batch nobody else can read and a false state nobody can refute, then takes what the bridge pays out.

## Evidence

- [The inbox](https://sourcify.dev/#/lookup/0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324) admits a batch a registered committee keyset vouches for; [the replay](https://github.com/OffchainLabs/nitro/blob/03949e76071f048c850d721c7a378a2e4b3fbd09/daprovider/das/dasutil/dasutil.go#L237-L256) checks the BLS certificate, then needs the data itself.
- A dispute's last step over that data needs its bytes, [the prover](https://sourcify.dev/#/lookup/0xddad5e59d056078a4e67a9d42e21ce8057f22d60) says, and only the forger has them.
- [The bridge](https://etherscan.io/address/0xb900fac6622503b73e0e022ec482b488aa38ea64) pays withdrawals under the states the rollup confirms: $10 in gateway 0x9412053c.

## Reviewer notes

### Mechanism

PQ-6: a BLS12-381 aggregate certificate checked with a pairing. The inbox admits a poster's batch with committee data under a registered keyset (634); 1 keyset registered: 1 key, 1 assumed honest, 1 to sign. The rollup runs Nitro consensus-v51, whose replay checks the certificate, then fetches the data by hash with no fallback (03949e76 daprovider/das/dasutil/dasutil.go 237-256). A dispute's last step over the data needs its bytes (OneStepProverHostIo 146). Fewest keys: the one committee key (BLS12-381); one batch poster key (one plain key that has signed); one listed validator (one plain key that has signed). A confirmed state writes its withdrawals' root to the outbox 0xcbb2604e.

Guards: the keyset setters are onlyRollupOwner, and the owner is the upgrade executor 0x4df3c194; executors: 0x4a496227 (4 of the 11 owner keys of Safe 0x4a496227, unregisters the keyset through it, refused from another account). Confirm period 40,320 blocks; BoLD. The upgrade executor owns the ProxyAdmin of the inbox, bridge and outbox, so an executor's keys (4 of the 11 owner keys of Safe 0x4a496227) could also upgrade the bridge itself; that is the executor's own exposure, not this path.

Invalidating the keyset leaves rollup mode: calldata, which the replay reads from L1, and blobs, whose KZG openings the replay and prover trust (onestepproverhostio-ddad5e59-fault-proof-blob-opening). A forged poster key can still post a blob batch, so the fix ends the blob path by an upgrade: MEDIUM.

### Checks

- Block 26,765,000; header facts from the scaffold.
- `value.usd`: $10 in gateway 0x9412053c, escrow: what a confirmed false state releases. The bridge's gas token is not priced.
- Keysets decoded from SetValidKeyset at their blocks; every listed poster and validator's code and nonce read.
- No minting gateway: no L1 token of this chain's gateways was minted on a withdrawal; the L1 tokens there are escrowed.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26765000.
- 2027-01-02: filed for #7591, AnyTrust chains besides Nova.
