---
id: rollupadminlogic-2d2b4b49-dac-certificate
format: 2
title: GT chain 93565600880 confirms false states if committee keys are forged
status: candidate
severity: MEDIUM
justification: Forged committee, poster and validator keys confirm a false state; ending the blob path too takes an upgrade.
category: classical-exposure
pattern: PQ-6
study: null
as_of: 2027-01-02
block: 26765000
contract:
  address: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  name: RollupAdminLogic
  project: null
  label: null
  code: verified
  code_url: https://etherscan.io/address/0x2d2b4b49f6b0f681576e2896880b2c48713b0deb#code
  proxy_of: '0x16ad566aaa05fe6977a033de2472c05c84cab724'
  copies: 1
  family: null
  upgradeable: 'yes'
  admin: '0x843a93022c0b57a28de7773beee2f9a1e4832a96'
value:
  usd: 0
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
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: outbox()(address)
  is: '0xeffcd2f1e62b934e9c0891377315ee6a9ce76901'
  says: the rollup writes the states it confirms to this outbox
  for:
  - what
  - notes
- id: bridge
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: bridge()(address)
  is: '0x5820f4ec3198fcf5320e9544eb2fa6299a4c9169'
  says: the bridge that holds deposits and pays withdrawals
  for:
  - what
  - notes
- id: bridge-native
  call: '0x47ed9321f26ec61c7ba585e961895c0e7b6b0507'
  fn: balanceOf(address)(uint256)
  args:
  - '0x5820f4ec3198fcf5320e9544eb2fa6299a4c9169'
  is: 100000000127308400000000000
  says: the bridge holds the chain's gas token GT, which no price feed here values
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
  call: '0x06bdd8280365882d1a4da5d24b4eb9a0ba42f096'
  fn: isValidKeysetHash(bytes32)(bool)
  args:
  - '0x1b326f87bba48116635176f8c90de55cec541567e9a2a72f19667af4b37fbd65'
  is: true
  says: this committee keyset is registered
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: keyset-size
  logs: '0x06bdd8280365882d1a4da5d24b4eb9a0ba42f096'
  topic: '0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722'
  topics:
  - '0x1b326f87bba48116635176f8c90de55cec541567e9a2a72f19667af4b37fbd65'
  from: 23052354
  to: 23052354
  has: '00000000000000030000000000000003'
  says: it has 3 members and assumes 3 honest, so a certificate takes 1 signature
  for:
  - what
  - justification
  - notes
- id: module-root
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: wasmModuleRoot()(bytes32)
  is: '0xdb698a2576298f25448bc092e52cf13b1e24141c997135d70f217d674bbeb69a'
  says: the replay the rollup runs, Nitro consensus-v40
  for:
  - what
  - notes
- id: replay-checks-cert
  ref: https://github.com/OffchainLabs/nitro/blob/37ae61f20f8efdbc7e2f6af7f21c309bc09086a1/arbstate/daprovider/util.go#L205-L221
  says: at consensus-v40, the replay drops a batch with a bad certificate signature, but a valid one makes it fetch the data, with no fallback
  for:
  - what
  - evidence-1
  - justification
  - notes
- id: module-root-tag
  ref: https://github.com/OffchainLabs/nitro/blob/b72783f5a8cccaf59884d78a1b1c1c0a073fa631/Dockerfile
  says: Nitro's Dockerfile pins consensus-v40's module root, 0xdb698a25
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
  call: '0x06bdd8280365882d1a4da5d24b4eb9a0ba42f096'
  fn: isBatchPoster(address)(bool)
  args:
  - '0xefe538eb1a2ce33d60e1c61b5b31920b0341a8f2'
  is: true
  says: the batch poster
  for:
  - what
  - justification
  - notes
- id: poster-key
  code: '0xefe538eb1a2ce33d60e1c61b5b31920b0341a8f2'
  is: empty
  says: poster 0xefe538eb is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-sent
  nonce: '0xefe538eb1a2ce33d60e1c61b5b31920b0341a8f2'
  min: 42
  says: it has sent 42 transactions, so its public key is on chain
  for:
  - notes
- id: poster-2
  call: '0x06bdd8280365882d1a4da5d24b4eb9a0ba42f096'
  fn: isBatchPoster(address)(bool)
  args:
  - '0x433365ae061f18d933ba861bcb63d43c2b33c2a3'
  is: true
  says: a batch poster
  for:
  - what
  - justification
  - notes
- id: poster-2-key
  code: '0x433365ae061f18d933ba861bcb63d43c2b33c2a3'
  is: empty
  says: poster 0x433365ae is a plain ECDSA key
  for:
  - what
  - notes
- id: poster-2-sent
  nonce: '0x433365ae061f18d933ba861bcb63d43c2b33c2a3'
  min: 3
  says: it has sent 3 transactions, so its public key is on chain
  for:
  - notes
- id: whitelist
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: validatorWhitelistDisabled()(bool)
  is: false
  says: only listed validators post states and open disputes
  for:
  - what
  - justification
  - notes
- id: validator-1
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: isValidator(address)(bool)
  args:
  - '0x87cfec4ba0c5aeee539f8532273e2740ac9f0c22'
  is: true
  says: 0x87cfec4b is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-1-key
  code: '0x87cfec4ba0c5aeee539f8532273e2740ac9f0c22'
  is: empty
  says: validator 0x87cfec4b is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-1-sent
  nonce: '0x87cfec4ba0c5aeee539f8532273e2740ac9f0c22'
  min: 89
  says: it has sent 89 transactions, so its public key is on chain
  for:
  - notes
- id: validator-2
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: isValidator(address)(bool)
  args:
  - '0x219023e64188691420523c40080321d4b0bb1b05'
  is: true
  says: 0x219023e6 is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-2-key
  code: '0x219023e64188691420523c40080321d4b0bb1b05'
  is: empty
  says: validator 0x219023e6 is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-2-sent
  nonce: '0x219023e64188691420523c40080321d4b0bb1b05'
  min: 4
  says: it has sent 4 transactions, so its public key is on chain
  for:
  - notes
- id: validator-3
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: isValidator(address)(bool)
  args:
  - '0x38683083674e2b993aa5284ef28afdd374232cf7'
  is: true
  says: 0x38683083 is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-3-key
  code: '0x38683083674e2b993aa5284ef28afdd374232cf7'
  is: empty
  says: validator 0x38683083 is a plain ECDSA key
  for:
  - what
  - notes
- id: validator-3-sent
  nonce: '0x38683083674e2b993aa5284ef28afdd374232cf7'
  min: 4
  says: it has sent 4 transactions, so its public key is on chain
  for:
  - notes
- id: validator-4
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: isValidator(address)(bool)
  args:
  - '0x0f66f88feda93ff9f85665bd0dcc20f08bd0dd39'
  is: true
  says: 0x0f66f88f is a listed validator
  for:
  - what
  - justification
  - notes
- id: validator-4-threshold
  call: '0x0f66f88feda93ff9f85665bd0dcc20f08bd0dd39'
  fn: getThreshold()(uint256)
  is: 1
  says: validator 0x0f66f88f is a Safe needing 1 of its 3 owners
  for:
  - what
  - notes
- id: user-impl
  storage: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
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
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: confirmPeriodBlocks()(uint64)
  is: 50400
  says: a posted state waits 50,400 blocks, about 7.0 days
  for:
  - notes
- id: not-paused
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: paused()(bool)
  is: false
  says: the rollup is not paused
  for:
  - notes
- id: fast-confirmer
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: anyTrustFastConfirmer()(address)
  is: '0x0f66f88feda93ff9f85665bd0dcc20f08bd0dd39'
  says: the fast confirmer is 0x0f66f88f
  for:
  - what
  - notes
- id: fast-rule
  source: '0xa4892ffe3deab25337d7d1a5b94b35daba255451'
  file: src/rollup/RollupUserLogic.sol
  line: 293
  has: require(msg.sender == anyTrustFastConfirmer, "NOT_FAST_CONFIRMER");
  says: only the fast confirmer may confirm at once, skipping the wait
  for:
  - what
  - notes
- id: fast-new
  source: '0xa4892ffe3deab25337d7d1a5b94b35daba255451'
  file: src/rollup/RollupUserLogic.sol
  line: 308
  has: function fastConfirmNewAssertion(
  says: the fast confirmer may post and confirm a new state in one call
  for:
  - what
  - notes
- id: fast-threshold
  call: '0x0f66f88feda93ff9f85665bd0dcc20f08bd0dd39'
  fn: getThreshold()(uint256)
  is: 1
  says: the fast confirmer 0x0f66f88f is a Safe needing 1 of its 3 owners
  for:
  - what
  - notes
- id: fast-owner-1
  nonce: '0x87cfec4ba0c5aeee539f8532273e2740ac9f0c22'
  min: 89
  says: owner 0x87cfec4b has signed transactions, so its public key is on chain
  for:
  - notes
- id: owner
  call: '0x2d2b4b49f6b0f681576e2896880b2c48713b0deb'
  fn: owner()(address)
  is: '0x843a93022c0b57a28de7773beee2f9a1e4832a96'
  says: the rollup's owner, an upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1
  call: '0x843a93022c0b57a28de7773beee2f9a1e4832a96'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63'
  - '0xb7062bcd44f5f3bbb519a007f4a1c8e12e3400fb'
  is: true
  says: 0xb7062bcd may act through the upgrade executor
  for:
  - justification
  - action
  - notes
- id: executor-1-key
  code: '0xb7062bcd44f5f3bbb519a007f4a1c8e12e3400fb'
  is: empty
  says: executor 0xb7062bcd is a plain ECDSA key
  for:
  - justification
  - notes
- id: executor-1-sent
  nonce: '0xb7062bcd44f5f3bbb519a007f4a1c8e12e3400fb'
  min: 28
  says: it has sent 28 transactions, so its public key is on chain
  for:
  - notes
- id: executor-1-invalidates
  call: '0x843a93022c0b57a28de7773beee2f9a1e4832a96'
  data: '0xbca8c7b500000000000000000000000006bdd8280365882d1a4da5d24b4eb9a0ba42f09600000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000024844208601b326f87bba48116635176f8c90de55cec541567e9a2a72f19667af4b37fbd6500000000000000000000000000000000000000000000000000000000'
  from: '0xb7062bcd44f5f3bbb519a007f4a1c8e12e3400fb'
  is: 0x
  says: through the executor it can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: proxy-admin-owner
  call: '0x95dd82e679623e82651e956a75de9ca035d97358'
  fn: owner()(address)
  is: '0x843a93022c0b57a28de7773beee2f9a1e4832a96'
  says: the ProxyAdmin of the inbox is owned by the upgrade executor
  for:
  - justification
  - action
  - notes
- id: inbox-admin
  storage: '0x06bdd8280365882d1a4da5d24b4eb9a0ba42f096'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000095dd82e679623e82651e956a75de9ca035d97358'
  says: that ProxyAdmin administers the inbox
  for:
  - action
  - notes
- id: bridge-admin
  storage: '0x5820f4ec3198fcf5320e9544eb2fa6299a4c9169'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000095dd82e679623e82651e956a75de9ca035d97358'
  says: that ProxyAdmin administers the bridge
  for:
  - action
  - notes
- id: outbox-admin
  storage: '0xeffcd2f1e62b934e9c0891377315ee6a9ce76901'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000095dd82e679623e82651e956a75de9ca035d97358'
  says: that ProxyAdmin administers the outbox
  for:
  - action
  - notes
- id: executor-other
  call: '0x843a93022c0b57a28de7773beee2f9a1e4832a96'
  data: '0xbca8c7b500000000000000000000000006bdd8280365882d1a4da5d24b4eb9a0ba42f09600000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000024844208601b326f87bba48116635176f8c90de55cec541567e9a2a72f19667af4b37fbd6500000000000000000000000000000000000000000000000000000000'
  from: '0x1111111111111111111111111111111111111111'
  reverts: true
  says: another account is refused
  for:
  - notes
- id: invalidate
  call: '0x06bdd8280365882d1a4da5d24b4eb9a0ba42f096'
  data: '0x844208601b326f87bba48116635176f8c90de55cec541567e9a2a72f19667af4b37fbd65'
  from: '0x843a93022c0b57a28de7773beee2f9a1e4832a96'
  is: 0x
  says: the rollup's owner can unregister the committee's keyset
  for:
  - justification
  - action
  - notes
- id: invalidate-other
  call: '0x06bdd8280365882d1a4da5d24b4eb9a0ba42f096'
  data: '0x844208601b326f87bba48116635176f8c90de55cec541567e9a2a72f19667af4b37fbd65'
  from: '0x1111111111111111111111111111111111111111'
  reverts_with: '0x23295f0e0000000000000000000000001111111111111111111111111111111111111111000000000000000000000000843a93022c0b57a28de7773beee2f9a1e4832a96'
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
  tx: '0xf34ccd46214b0d02623021170db2c851f086582f14dba8c347825c84b5ec3169'
  to: '0x06bdd8280365882d1a4da5d24b4eb9a0ba42f096'
  ok: true
  says: the last committee batch, at block 24,024,386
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
- onestepproverhostio-ddad5e59-fault-proof-blob-opening
---

## What happens

GT chain 93565600880 takes batches only its committee vouches for, with BLS signatures. With 1 of the 3 committee keys, a poster's key and one owner key of the fast confirmer's Safe, an attacker posts unreadable data and a false state nobody can refute, then drains the bridge.

## Evidence

- [The inbox](https://sourcify.dev/#/lookup/0x6f2e7f9b5db5e4e9b5b1181d2eb0e4972500c324) admits a batch a registered committee keyset vouches for; [the replay](https://github.com/OffchainLabs/nitro/blob/37ae61f20f8efdbc7e2f6af7f21c309bc09086a1/arbstate/daprovider/util.go#L205-L221) checks the BLS certificate, then needs the data itself.
- A dispute's last step over that data needs its bytes, [the prover](https://sourcify.dev/#/lookup/0xddad5e59d056078a4e67a9d42e21ce8057f22d60) says, and only the forger has them.
- [The bridge](https://etherscan.io/address/0x5820f4ec3198fcf5320e9544eb2fa6299a4c9169) pays withdrawals under the states the rollup confirms.

## Reviewer notes

### Mechanism

PQ-6: a BLS12-381 aggregate certificate checked with a pairing. The inbox admits a poster's batch with committee data under a registered keyset (634); 1 keyset registered: 3 keys, 3 assumed honest, 1 to sign. The rollup runs Nitro consensus-v40, whose replay checks the certificate, then fetches the data by hash with no fallback (37ae61f2 arbstate/daprovider/util.go 205-221). A dispute's last step over the data needs its bytes (OneStepProverHostIo 146). Fewest keys: 1 of the 3 committee keys (BLS12-381); one batch poster key (one plain key that has signed); one listed validator (one plain key that has signed). Or the fast confirmer 0x0f66f88f (1 of the 3 owner keys of Safe 0x0f66f88f) posts and confirms a state in one call, with no validator and no wait. A confirmed state writes its withdrawals' root to the outbox 0xeffcd2f1.

Guards: the keyset setters are onlyRollupOwner, and the owner is the upgrade executor 0x843a9302; executors: 0xb7062bcd (one plain key that has signed, unregisters the keyset through it, refused from another account). Confirm period 50,400 blocks; BoLD. Fewer keys than the committee path: the upgrade executor owns the ProxyAdmin of the inbox, bridge and outbox, so an executor's keys (one plain key that has signed) could also upgrade the bridge itself; that is the executor's own exposure, not this path.

Invalidating the keyset leaves rollup mode: calldata, which the replay reads from L1, and blobs, whose KZG openings the replay and prover trust (onestepproverhostio-ddad5e59-fault-proof-blob-opening). A forged poster key can still post a blob batch, so the fix ends the blob path by an upgrade: MEDIUM.

### Checks

- Block 26,765,000; header facts from the scaffold.
- `value.usd`: nothing priced, escrow: what a confirmed false state releases. The bridge's gas token is not priced.
- Keysets decoded from SetValidKeyset at their blocks; every listed poster and validator's code and nonce read.
- No minting gateway: no L1 token of this chain's gateways was minted on a withdrawal; the L1 tokens there are escrowed.

### History

- 2027-01-02: scaffolded by tools/new_finding.py at block 26765000.
- 2027-01-02: filed for #7591, AnyTrust chains besides Nova.
