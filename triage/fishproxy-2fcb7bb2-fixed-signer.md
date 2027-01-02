---
id: fishproxy-2fcb7bb2-fixed-signer
format: 2
title: Account unlock stops working if its lock key's account takes real code
status: candidate
severity: INFORMATIONAL
justification: If the key takes real code, receipt holders lose the unlock and can't make it vouch; nothing replaces
  it.
category: migration-notice
pattern: PQ-17
study: eip-8151-impact
as_of: 2026-11-18
block: 26438999
contract:
  address: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  name: FishProxy
  code: verified
  code_url: https://etherscan.io/address/0x2fcb7bb274072b277b98adab90a68e3f885aa03b#code
  copies: 531
  family: f35a72f721bb6446ad77e6d9d7c8b7ef
  upgradeable: 'no'
value:
  usd: 18
  whose: users
  basis: held
activity:
  txs_90d: null
  last: null
impact: liveness
unfixed: third-party
action: Unlock the account with the lock key's receipt before that key's account takes real code.
evidence_level: source
checks:
- id: ecdsa
  source: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  file: FishFactory.sol
  line: 109
  has: assert(ecrecover(sha3(uint8(0), target, newOwner), v, _r, _s) == lockAddr);
  says: unlock recovers the receipt's signer with ecrecover and requires it to be the lock key
  for:
  - action
  - evidence-1
  - justification
  - what
- id: ctor
  source: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  file: FishFactory.sol
  line: 87
  has: lockAddr = _lockAddr;
  says: the lock key is set when the account is created
  for:
  - action
  - evidence-1
  - justification
  - what
- id: clear
  source: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  file: FishFactory.sol
  lines:
  - 111
  - 112
  has: lockAddr = 0x0;
  says: a successful unlock makes the caller owner and clears the lock key
  for:
  - justification
  - what
- id: transfer
  source: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  file: FishFactory.sol
  lines:
  - 36
  - 38
  has: function transferOwnership(address newOwner) onlyOwner {
  says: the owner can hand the account to a new owner without the lock key
  for:
  - evidence-2
  - what
- id: forward
  source: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  file: FishFactory.sol
  lines:
  - 56
  - 58
  has: function forward(address _destination, uint256 _value, bytes _data) onlyOwner {
  says: the owner can send the account's ETH and make calls from it
  for:
  - evidence-2
  - what
- id: locked
  call: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  fn: isLocked()(bool)
  is: 'true'
  says: the lock key is still set at the block
  for:
  - what
- id: lock
  storage: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  slot: '0x1'
  is: '0x000000000000000000000000eaaa9055cd3ec255ecad3e3620705a2f99d8d032'
  says: the lock key is 0xeaaa9055cd3ec255ecad3e3620705a2f99d8d032
  for:
  - what
- id: lockcode
  code: '0xeaaa9055cd3ec255ecad3e3620705a2f99d8d032'
  is: empty
  says: the lock key's account has no code at the block
  for:
  - what
- id: locknonce
  nonce: '0xeaaa9055cd3ec255ecad3e3620705a2f99d8d032'
  is: 0
  says: the lock key has never sent a transaction
  for:
  - what
- id: owner
  call: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  fn: getOwner()(address)
  is: '0x4b678e549c71e1b15d257a67aac281df5f006f7d'
  says: the current owner
  for:
  - evidence-2
  - what
- id: ownercode
  code: '0x4b678e549c71e1b15d257a67aac281df5f006f7d'
  is: empty
  says: the owner is an account with no code
  for:
  - what
- id: cap
  source: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  file: FishFactory.sol
  line: 122
  has: assert(lockAddr == address(0) || this.balance <= 1e17);
  says: while locked, a deposit that takes the balance over 0.1 ETH fails
  for:
  - justification
  - what
- id: who-sends
  source: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  file: FishFactory.sol
  line: 94
  has: function unlock(bytes32 _r, bytes32 _s, bytes32 _pl) {
  says: 'unlock has no gate on its sender: whoever holds the receipt brings it'
  for:
  - what
  - justification
  - notes
- id: whose-money
  source: '0x2fcb7bb274072b277b98adab90a68e3f885aa03b'
  file: FishFactory.sol
  line: 56
  has: function forward(address _destination, uint256 _value, bytes _data) onlyOwner {
  says: the account's owner spends the ETH it holds
  for:
  - whose
sources:
- study: eip-8151-impact
  who: Claude (families read, judged from bytecode or placed by measured rules)
  date: 2026-11-19
  by: ai-assisted
  verdict: reported
reviews: []
related:
- fishproxy-415f5cbc-fixed-signer
---

## What happens

This account gives ownership to a caller with a receipt signed by its lock key, set at creation and still set. If that key takes real code, unlock fails for good. Receipt holders cannot make it vouch. The owner can still transfer it and move funds out; only unlock lifts its 0.1 ETH deposit cap.

## Evidence

- [unlock](https://etherscan.io/address/0x2fcb7bb274072b277b98adab90a68e3f885aa03b#code) recovers the receipt's signer with ecrecover and requires the lock key stored at creation.
- [transferOwnership and forward](https://etherscan.io/address/0x2fcb7bb274072b277b98adab90a68e3f885aa03b#code) let the current owner hand over the account or move its funds without the lock key.

## Reviewer notes

### Mechanism

The same code family as 0x415f5cbc212070719f607d18b620a6f7415dff74 (the same code), whose reviewed card (fishproxy-415f5cbc-fixed-signer) gives the path through the code and the judgment.

### Checks

- Every other check of that card was asked here at block 26,438,999 and gave the card's result: those on the card's address of this address, the values it read from its contract (lock, owner) from this one, the others unchanged.
- Header facts read at this address by tools/new_finding.py; not read here: activity.

### History

- 2027-01-02: Written by script from the reviewed card of the same code (fishproxy-415f5cbc-fixed-signer), by tools/copies.py; no reader has read this address.
