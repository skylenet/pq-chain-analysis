---
id: bridge-110fd9a4-validator-signatures
format: 2
title: Root Network bridge delivers messages on its validators' ECDSA signatures
status: candidate
severity:
justification:
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x110fd9a44a056cb418d07f7d9957d0303f0020e4"
  name: "Bridge"
  project: root-network
  label:
  code: verified
  code_url: https://etherscan.io/address/0x110fd9a44a056cb418d07f7d9957d0303f0020e4#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x0e17c1a78d2a77298df58e5956b33376a1b9f4c2"
value:
  usd: 8891
  whose: operator
  basis: held
activity:
  txs_90d:
  last:
impact:
action:
evidence_level: source
checks:
- id: recover
  source: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  file: contracts/Bridge.sol
  lines:
  - 175
  - 178
  has: digest.recover(proof.v[i], proof.r[i], proof.s[i])
  says: each supplied signature is recovered with ECDSA and must equal the validator at its index
  for:
  - what
  - evidence-1
- id: threshold
  source: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  file: contracts/Bridge.sol
  line: 167
  has: uint acceptanceTreshold = ((_validators.length * thresholdPercent) /
  says: the signatures needed are a share of the validator set, set by thresholdPercent
  for:
  - what
  - evidence-1
- id: pct
  call: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  fn: thresholdPercent()(uint256)
  is: '60'
  says: the share is 60 percent
  for:
  - what
  - evidence-1
- id: update
  source: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  file: contracts/Bridge.sol
  lines:
  - 193
  - 203
  has: function onMessageReceived(address source, bytes calldata message)
  says: a verified message from the pallet installs a new validator set
  for:
  - evidence-3
  - notes
- id: force
  source: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  file: contracts/Bridge.sol
  lines:
  - 244
  - 247
  has: function forceActiveValidatorSet(
  says: the owner can install a new active validator set
  for:
  - evidence-3
  - notes
- id: owner
  call: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  fn: owner()(address)
  is: '0x0e17c1a78d2a77298df58e5956b33376a1b9f4c2'
  says: the owner of the contract
  for:
  - evidence-3
  - notes
- id: fees
  call: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  fn: accumulatedMessageFees()(uint256)
  is: '5994400000000000481'
  says: all of it is accumulated message fees
  for:
  - whose
  - notes
- id: team
  source: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  file: contracts/Bridge.sol
  line: 12
  has: /// @author Root Network
  says: the source names Root Network as its author
  for:
  - project
  - what
- id: deliver
  source: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  file: contracts/Bridge.sol
  line: 125
  has: IBridgeReceiver(destination).onMessageReceived(source, appMessage);
  says: a verified message is delivered to the destination it names
  for:
  - what
  - evidence-2
- id: no-proxy
  storage: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: 0
  says: the EIP-1967 implementation slot is empty, so the address is not a proxy
  for:
  - evidence-3
- id: active
  call: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  fn: active()(bool)
  is: true
  says: the bridge is active, so receiveMessage delivers verified messages
  for:
  - notes
- id: active-gate
  source: '0x110fd9a44a056cb418d07f7d9957d0303f0020e4'
  file: contracts/Bridge.sol
  line: 148
  has: 'require(active, "Bridge: bridge inactive");'
  says: message verification runs only while the owner keeps the bridge active
  for:
  - notes
sources:
- who: "skylenet:T-01a261e8-8d20-7160-bd8c-beb54c5406ad"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

Root Network's bridge delivers a message from the Root chain to an Ethereum contract once 60 percent of its validators sign it, each signature recovered with ECDSA. A quantum attacker who derives enough validator keys can deliver forged messages to every contract that trusts this bridge.

## Evidence

- [_verifyMessage](https://etherscan.io/address/0x110fd9a44a056cb418d07f7d9957d0303f0020e4#code) recovers each signature with ECDSA against the validator at its index and needs 60 percent of the set.
- [receiveMessage](https://etherscan.io/address/0x110fd9a44a056cb418d07f7d9957d0303f0020e4#code) then calls onMessageReceived on the destination named in the message.
- The [bridge](https://etherscan.io/address/0x110fd9a44a056cb418d07f7d9957d0303f0020e4) has no upgrade; the owner or a verified message can only install another ECDSA validator set.

## Reviewer notes

### Mechanism

receiveMessage (Bridge.sol 101-126) checks the fee, calls _verifyMessage (140-189), which requires the supplied validator list to hash to the stored digest of the claimed set and each non-omitted signature to recover to the validator at its index, floor(len x 60 / 100) at least, then calls onMessageReceived on the destination. The validator set changes by a verified message from the pallet (onMessageReceived, 193-204) or by the owner (forceActiveValidatorSet, 244-254), always to ECDSA keys. Verification requires the owner-set active flag, which is on at the block (setActive, 310-313). What a forged message can take depends on the receivers, which are not yet identified.

### Checks

- eth_getCode at block 26,600,000: 16,256 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x0e17c1a78d2a77298df58e5956b33376a1b9f4c2
- Sourcify/Blockscout for 0x110fd9a44a056cb418d07f7d9957d0303f0020e4: verified, name Bridge
- value at block 26,600,000: 5.99 ETH + 1 priced token = $8,891
- The ETH held, 5.99 ETH at block 26,438,999, is accumulated message fees, which only the owner withdraws.
- Severity, impact and action left empty until the receivers are read (Questions).
- MessageReceived logs (destination indexed), five 1,000-block windows from 26,595,001 to 26,600,000: no events.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
- 2026-12-11: checked for #1543: active flag read; no MessageReceived in the last 5,000 blocks; left a candidate with a narrower question.

### Questions

- Which contracts receive this bridge's messages? None did in blocks 26,595,001 to 26,600,000. The next step is MessageReceived logs further back in 1,000-block windows (or the Root side's configured peg addresses, such as erc20Peg.contractAddress), then each receiver's holdings and owner at block 26,600,000. That decides impact and rating.
