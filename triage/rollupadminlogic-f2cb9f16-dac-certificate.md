---
id: rollupadminlogic-f2cb9f16-dac-certificate
format: 2
title: G chain 71 confirms a false state if its data committee keys are forged
status: candidate
severity: LOW
justification: Forged committee, poster and validator keys confirm a false state; invalidating the keyset leaves only calldata.
category: classical-exposure
pattern: PQ-6
study: null
as_of: 2027-01-02
block: 26765000
contract:
  address: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  name: RollupAdminLogic
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e#code
  proxy_of: '0x0ae4dd666748bf0f6db5c149eab1d8ad27820a6a'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0x0e243bd76e2e65c451f65a4560cb721021e079bf'
value:
  usd: 0
  whose: users
  basis: escrow
activity:
  txs_90d: null
  last: null
impact: funds-loss
action: Invalidate the committee keyset with invalidateKeysetHash and post batches as calldata until the committee signs with post-quantum keys.
evidence_level: source
primitive: bls12381
checks:
- id: outbox
  call: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  fn: outbox()(address)
  is: '0xc3010836c5e6204658e5ea925c9722682a15773a'
  says: the rollup writes the states it confirms to this outbox
  for:
  - what
  - notes
- id: bridge
  call: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  fn: bridge()(address)
  is: '0x7792088f88b68163433f548c014a70a120aa9e4d'
  says: the bridge that holds deposits and pays withdrawals
  for:
  - what
  - notes
- id: bridge-native
  call: '0x9c7beba8f6ef6643abd725e45a4e8387ef260649'
  fn: balanceOf(address)(uint256)
  args:
  - '0x7792088f88b68163433f548c014a70a120aa9e4d'
  is: 53690346200000000
  says: the bridge holds the chain's gas token G, which no price feed here values
  for:
  - notes
- id: das-rule
  source: '0x383f16fb2809a56fc639c1ee2c93ad2aa7ee130a'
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
  source: '0x383f16fb2809a56fc639c1ee2c93ad2aa7ee130a'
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
  call: '0x3ba79e52ae4d71b22f46a2fd533f362cbadd0d08'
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
  logs: '0x3ba79e52ae4d71b22f46a2fd533f362cbadd0d08'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0xc2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: 19865542
  to: 19865542
  has: '00000000000000010000000000000001'
  says: it has 1 member and assumes 1 honest, so a certificate takes 1 signature
  for:
  - what
  - justification
  - notes
- id: module-root
  call: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  fn: wasmModuleRoot()(bytes32)
  is: '0x0754e09320c381566cc0449904c377a52bd34a6b9404432e80afd573b67f7b17'
  says: the replay the rollup runs, Nitro consensus-v10.2
  for:
  - what
  - notes
- id: replay-checks-cert
  ref: https://github.com/OffchainLabs/nitro/blob/47f76bb9ca99f46e6671d200ee7560ced74f462e/arbstate/inbox.go#L195-L211
  says: at consensus-v10.2, the replay drops a batch with a bad certificate signature, but a valid one makes it fetch the data, with no fallback
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: module-root-tag
  ref: https://github.com/OffchainLabs/nitro/blob/b72783f5a8cccaf59884d78a1b1c1c0a073fa631/Dockerfile
  says: Nitro's Dockerfile pins consensus-v10.2's module root, 0x0754e093
  for:
  - notes
- id: preimage
  source: '0x17e7f68ce50a77e55c7834ddf31aef86403b8010'
  file: src/osp/OneStepProverHostIo.sol
  line: 157
  has: require(keccak256(preimage) == leafContents, "BAD_PREIMAGE");
  says: a dispute's last step over a data read needs the data's bytes
  for:
  - what
  - evidence-2
  - justification
  - notes
- id: poster
  call: '0x3ba79e52ae4d71b22f46a2fd533f362cbadd0d08'
  fn: isBatchPoster(address)(bool)
  args:
  - '0x38da812cc21ce2d71ba3b756ee944e288de09fce'
  is: true
  says: the batch poster
  for:
  - what
  - justification
  - notes
- id: poster-key
  code: '0x38da812cc21ce2d71ba3b756ee944e288de09fce'
  is: empty
  says: poster 0x38da812c is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-sent
  nonce: '0x38da812cc21ce2d71ba3b756ee944e288de09fce'
  min: 2
  says: it has sent 2 transactions, so its public key is on chain
  for:
  - notes
- id: whitelist
  call: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  fn: validatorWhitelistDisabled()(bool)
  is: false
  says: only listed validators post states and open disputes
  for:
  - what
  - justification
  - notes
- id: validator-1
  call: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  fn: isValidator(address)(bool)
  args:
  - '0xa9d776b84d517eba55fed33d46ee04a9aa9159c9'
  is: true
  says: 0xa9d776b8 is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-1-key
  code: '0xa9d776b84d517eba55fed33d46ee04a9aa9159c9'
  is: empty
  says: validator 0xa9d776b8 is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-1-sent
  nonce: '0xa9d776b84d517eba55fed33d46ee04a9aa9159c9'
  min: 2
  says: it has sent 2 transactions, so its public key is on chain
  for:
  - notes
- id: user-impl
  storage: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  slot: '0x2b1dbce74324248c222f0ec2d5ed7bd323cfc425b336f0253c5ccfda7265546d'
  is: '0x000000000000000000000000660ea1675f7323dc3ba0c8ddfb593225eb01e3c1'
  says: non-admin calls run the user logic 0x660ea167
  for:
  - notes
- id: confirm
  source: '0x660ea1675f7323dc3ba0c8ddfb593225eb01e3c1'
  file: src/rollup/RollupUserLogic.sol
  lines:
  - 124
  - 126
  has: onlyValidator
  says: a listed validator confirms a state; no other approval is asked
  for:
  - what
  - justification
  - notes
- id: send-root
  source: '0x660ea1675f7323dc3ba0c8ddfb593225eb01e3c1'
  file: src/rollup/RollupCore.sol
  line: 316
  has: outbox.updateSendRoot(sendRoot, blockHash);
  says: confirming a state writes its withdrawals' root to the outbox
  for:
  - what
  - notes
- id: confirm-period
  call: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  fn: confirmPeriodBlocks()(uint64)
  is: 40320
  says: a posted state waits 40,320 blocks, about 5.6 days
  for:
  - notes
- id: not-paused
  call: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  fn: paused()(bool)
  is: false
  says: the rollup is not paused
  for:
  - notes
- id: fast-confirmer
  call: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  fn: anyTrustFastConfirmer()(address)
  reverts: true
  says: this rollup's logic has no fast confirmer
  for:
  - what
  - notes
- id: owner
  call: '0xf2cb9f1641350bcab6fafc2a5f546e669e6e262e'
  fn: owner()(address)
  is: '0x0e243bd76e2e65c451f65a4560cb721021e079bf'
  says: the rollup's owner, an upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1
  call: '0x0e243bd76e2e65c451f65a4560cb721021e079bf'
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
  call: '0x0e243bd76e2e65c451f65a4560cb721021e079bf'
  data: '0xbca8c7b50000000000000000000000003ba79e52ae4d71b22f46a2fd533f362cbadd0d080000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0x4a4962275df8c60a80d3a25faec5aa7de116a746'
  is: 0x
  says: through the executor it can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: proxy-admin-owner
  call: '0x94191fe833131dd0fe2b2297a78ee55767b03ee6'
  fn: owner()(address)
  is: '0x0e243bd76e2e65c451f65a4560cb721021e079bf'
  says: the ProxyAdmin of the inbox is owned by the upgrade executor
  for:
  - justification
  - action
  - notes
- id: inbox-admin
  storage: '0x3ba79e52ae4d71b22f46a2fd533f362cbadd0d08'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000094191fe833131dd0fe2b2297a78ee55767b03ee6'
  says: that ProxyAdmin administers the inbox
  for:
  - action
  - notes
- id: bridge-admin
  storage: '0x7792088f88b68163433f548c014a70a120aa9e4d'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000094191fe833131dd0fe2b2297a78ee55767b03ee6'
  says: that ProxyAdmin administers the bridge
  for:
  - action
  - notes
- id: outbox-admin
  storage: '0xc3010836c5e6204658e5ea925c9722682a15773a'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000094191fe833131dd0fe2b2297a78ee55767b03ee6'
  says: that ProxyAdmin administers the outbox
  for:
  - action
  - notes
- id: executor-other
  call: '0x0e243bd76e2e65c451f65a4560cb721021e079bf'
  data: '0xbca8c7b50000000000000000000000003ba79e52ae4d71b22f46a2fd533f362cbadd0d080000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000002484420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf00000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: another account is refused
  for:
  - notes
- id: invalidate
  call: '0x3ba79e52ae4d71b22f46a2fd533f362cbadd0d08'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0x0e243bd76e2e65c451f65a4560cb721021e079bf'
  is: 0x
  says: the rollup's owner can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: invalidate-other
  call: '0x3ba79e52ae4d71b22f46a2fd533f362cbadd0d08'
  data: '0x84420860c2c008db9d0d25ca30d60080f5ebd3d114dbccd95f2bd2df05446eae6b1acadf'
  from: '0x1111111111111111111111111111111111111111'
  reverts_with: '0x23295f0e00000000000000000000000011111111111111111111111111111111111111110000000000000000000000000e243bd76e2e65c451f65a4560cb721021e079bf'
  says: another account is refused
  for:
  - notes
- id: keyset-owner
  source: '0x383f16fb2809a56fc639c1ee2c93ad2aa7ee130a'
  file: src/bridge/SequencerInbox.sol
  line: 97
  has: if (msg.sender != rollup.owner()) revert NotOwner(msg.sender, rollup.owner());
  says: the keyset setters check the caller against rollup.owner()
  for:
  - justification
  - notes
- id: set-keyset
  source: '0x383f16fb2809a56fc639c1ee2c93ad2aa7ee130a'
  file: src/bridge/SequencerInbox.sol
  line: 751
  has: function setValidKeyset(bytes calldata keysetBytes) external onlyRollupOwner {
  says: setValidKeyset, which registers a committee, is onlyRollupOwner
  for:
  - notes
- id: invalidate-keyset
  source: '0x383f16fb2809a56fc639c1ee2c93ad2aa7ee130a'
  file: src/bridge/SequencerInbox.sol
  line: 770
  has: function invalidateKeysetHash(bytes32 ksHash) external onlyRollupOwner {
  says: invalidateKeysetHash, which unregisters one, is onlyRollupOwner
  for:
  - justification
  - action
  - notes
- id: das-batch
  tx: '0x22d783a13f233d2b5797892c35a94e71dae57fb8ecb93fa33a40b6027fa78ea2'
  to: '0x3ba79e52ae4d71b22f46a2fd533f362cbadd0d08'
  ok: true
  says: the last committee batch, at block 19,869,127
  for:
  - notes
- id: blob-path
  source: '0x383f16fb2809a56fc639c1ee2c93ad2aa7ee130a'
  file: src/bridge/SequencerInbox.sol
  line: 407
  has: function addSequencerL2BatchFromBlobs(
  says: the inbox also takes a batch poster's batch as blobs
  for:
  - notes
- id: replay-no-blobs
  ref: https://github.com/OffchainLabs/nitro/blob/47f76bb9ca99f46e6671d200ee7560ced74f462e/arbstate/inbox.go#L90-L121
  says: at consensus-v10.2, a batch that is neither committee data nor brotli, a blob batch included, is read as an unknown format and left empty
  for:
  - justification
  - action
  - notes
sources:
- who: skylenet:T-01a2d5ba-dc5c-7390-a76c-4dba9746ddbb, Claude
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
reviews: []
related:
- onestepproverhostio-17e7f68c-fault-proof-blob-opening
---

## What happens

G chain 71 takes batches whose data only its committee vouches for, with BLS signatures. With the one committee key, a batch poster's key and one validator's key, an attacker posts a batch nobody else can read and a false state nobody can refute, then takes what the bridge pays out.

## Evidence

- [The inbox](https://sourcify.dev/#/lookup/0x383f16fb2809a56fc639c1ee2c93ad2aa7ee130a) admits a batch a registered committee keyset vouches for; [the replay](https://github.com/OffchainLabs/nitro/blob/47f76bb9ca99f46e6671d200ee7560ced74f462e/arbstate/inbox.go#L195-L211) checks the BLS certificate, then needs the data itself.
- A dispute's last step over that data needs its bytes, [the prover](https://sourcify.dev/#/lookup/0x17e7f68ce50a77e55c7834ddf31aef86403b8010) says, and only the forger has them.
- [The bridge](https://etherscan.io/address/0x7792088f88b68163433f548c014a70a120aa9e4d) pays withdrawals under the states the rollup confirms.

## Reviewer notes

### Mechanism

PQ-6: a BLS12-381 aggregate certificate checked with a pairing. The inbox admits a poster's batch with committee data under a registered keyset (598); 1 keyset registered: 1 key, 1 assumed honest, 1 to sign. The rollup runs Nitro consensus-v10.2, whose replay checks the certificate, then fetches the data by hash with no fallback (47f76bb9 arbstate/inbox.go 195-211). A dispute's last step over the data needs its bytes (OneStepProverHostIo 157). Fewest keys: the one committee key (BLS12-381); one batch poster key (one plain key that has signed); one listed validator (one plain key that has signed). A confirmed state writes its withdrawals' root to the outbox 0xc3010836.

Guards: the keyset setters are onlyRollupOwner, and the owner is the upgrade executor 0x0e243bd7; executors: 0x4a496227 (4 of the 11 owner keys of Safe 0x4a496227, unregisters the keyset through it, refused from another account). Confirm period 40,320 blocks; legacy staking. The upgrade executor owns the ProxyAdmin of the inbox, bridge and outbox, so an executor's keys (4 of the 11 owner keys of Safe 0x4a496227) could also upgrade the bridge itself; that is the executor's own exposure, not this path.

Invalidating the keyset leaves rollup mode: batches in calldata, which the replay reads from L1 itself. The inbox still takes blob batches, but Nitro consensus-v10.2's replay has no blob reader and reads them as an unknown format, so no blob opening is trusted. One executor's setting ends the forgery: LOW.

### Checks

- Block 26,765,000; header facts from the scaffold.
- `value.usd`: nothing priced, escrow: what a confirmed false state releases. The bridge's gas token is not priced.
- Keysets decoded from SetValidKeyset at their blocks; every listed poster and validator's code and nonce read.
- No minting gateway: no L1 token of this chain's gateways was minted on a withdrawal; the L1 tokens there are escrowed.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26765000.
- 2027-01-02: filed for #7591, AnyTrust chains besides Nova.
