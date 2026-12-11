---
id: contract-0a189dd1-rotate-signer-before-migrating
format: 2
title: Signed calls accept only a listed ECDSA signer; none is listed yet
status: candidate
severity: INFORMATIONAL
justification: A listed signer whose account takes real code stops counting; the owner replaces it. No signer is listed yet.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c#code
  proxy_of: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x3684e3a73b23019142339738c29b3b1558747481"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: List only signers that will not take real code; rotate one through the owner's setter before its account does.
evidence_level: bytecode
checks:
- id: impl-slot
  storage: "0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c"
  slot: "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"
  is: "0x000000000000000000000000398e1603c4f2aa8c7745001be9898be45e8ee214"
  says: the proxy's EIP-1967 slot names the implementation 0x398e1603
  for: [what, proxy_of, upgradeable]
- id: owner
  call: "0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c"
  fn: owner()(address)
  is: "0x3684e3a73b23019142339738c29b3b1558747481"
  says: the proxy's owner is 0x3684e3a7
  for: [admin, justification, action, evidence-2]
- id: owner-slot
  storage: "0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c"
  slot: "0x64aa2f2234aa5089699383930b91bd6ffcdd06328b8fae7bafded7ceb6610348"
  is: "0x0000000000000000000000003684e3a73b23019142339738c29b3b1558747481"
  says: the owner is stored in slot 0x64aa…0348, the slot the owner check below reads
  for: [admin, what]
- id: owner-code
  code: "0x3684e3a73b23019142339738c29b3b1558747481"
  is: empty
  says: the owner account has no code
  for: [justification, action]
- id: owner-nonce
  nonce: "0x3684e3a73b23019142339738c29b3b1558747481"
  is: 109
  says: the owner account has sent 109 transactions, so it is live
  for: [justification, action]
- id: owner-check
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "5b6001600160a01b037f64aa2f2234aa5089699383930b91bd6ffcdd06328b8fae7bafded7ceb661034854163303610cf657"
  says: the owner check reverts unless msg.sender is the address in slot 0x64aa…0348
  for: [admin, what]
- id: upgrade-sel
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "634f1ef286146119de57"
  says: the dispatcher carries the UUPS upgradeToAndCall selector 0x4f1ef286
  for: [upgradeable]
- id: upgrade-owner
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "611a21612de0565b"
  says: the upgrade function calls the owner check
  for: [upgradeable, admin]
- id: trailer
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "6354525347903560e01c0361469f57"
  says: the signed entry points revert unless the calldata ends with the magic word 0x54525347 ("TRSG")
  for: [what, evidence-1]
- id: recover
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "5260015afa15610b43575f516001600160a01b038116159081156146c757"
  says: the signer is recovered with ecrecover (a static call to address 1 with all gas) and cut to an address
  for: [what, evidence-1]
- id: no-1271
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "1626ba7e"
  absent: true
  says: no ERC-1271 selector appears
  for: [what, evidence-1]
- id: no-1271-shift
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "630b135d3f60e11b"
  absent: true
  says: nor is that selector built by a shift
  for: [what, evidence-1]
- id: allow-check
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "5b60ff9150614705906001600160a01b03165f527f64aa2f2234aa5089699383930b91bd6ffcdd06328b8fae7bafded7ceb661035b60205260405f2090565b5416155f61469856"
  says: the recovered address must have a non-zero low byte in its entry of the mapping at slot 0x64aa…035b
  for: [what, evidence-1, notes]
- id: allow-revert
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "5b5061469f57565b7f0d44954f"
  says: otherwise the call reverts with error 0x0d44954f; a valid signer lets it continue
  for: [what, notes]
- id: entry-sel
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "63aaa8ade81461075e57"
  says: the dispatcher carries the entry point 0xaaa8ade8
  for: [what]
- id: entry-trailer
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "610ad157604861080f61459a565b"
  says: that entry point calls the trailer check (pc 0x459a) after its header checks, and continues at pc 0x080f
  for: [what, notes]
- id: slot-fn
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "5b6001600160a01b03165f527f64aa2f2234aa5089699383930b91bd6ffcdd06328b8fae7bafded7ceb661035b60205260405f209056"
  says: the slot function at pc 0x0529 keys the same mapping, at slot 0x64aa…035b, by address
  for: [what, notes]
- id: set-sel
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "6333778b84146122ea57"
  says: the dispatcher carries the setter 0x33778b84
  for: [what, action]
- id: set-owner
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "61232d612de0565b821515"
  says: the setter calls the owner check first
  for: [what, action, justification]
- id: set-write
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "610ef8610529"
  says: the setter writes each address's entry through the slot function at pc 0x0529
  for: [what, notes]
- id: set-event
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "7f805c01bfc7d25e91ed5766cd0065d4eb0120230c96dcd92112b41545816cd062"
  says: the setter logs event 0x805c01bf… for each address
  for: [what, evidence-2, justification]
- id: view-sel
  bytecode: "0x398e1603c4f2aa8c7745001be9898be45e8ee214"
  has: "63e5e1f8771461050857"
  says: the dispatcher carries the view 0xe5e1f877, which reads the same mapping through the slot function
  for: [what, evidence-2]
- id: owner-listed
  call: "0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c"
  data: "0xe5e1f8770000000000000000000000003684e3a73b23019142339738c29b3b1558747481"
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: the view answers false for the owner
  for: [what, evidence-2, justification]
- id: no-signer-1
  logs: "0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c"
  topic: "0x805c01bfc7d25e91ed5766cd0065d4eb0120230c96dcd92112b41545816cd062"
  from: 26585236
  to: 26587235
  count: 0
  says: the setter's event has no log in blocks 26,585,236 to 26,587,235, from the deployment block
  for: [what, evidence-2, justification]
- id: no-signer-2
  logs: "0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c"
  topic: "0x805c01bfc7d25e91ed5766cd0065d4eb0120230c96dcd92112b41545816cd062"
  from: 26587236
  to: 26589235
  count: 0
  says: nor in blocks 26,587,236 to 26,589,235
  for: [what, evidence-2, justification]
- id: no-signer-3
  logs: "0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c"
  topic: "0x805c01bfc7d25e91ed5766cd0065d4eb0120230c96dcd92112b41545816cd062"
  from: 26589236
  to: 26590000
  count: 0
  says: nor in blocks 26,589,236 to 26,590,000
  for: [what, evidence-2, justification]
sources:
- who: "CPerezz:01a257fe, Claude"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This proxy's signed entry points need a signed trailer on the calldata. The signer is recovered with ecrecover, with no ERC-1271 path, and must be on a signer list that its owner fills. The owner's setter has logged no signer yet, so it sits dormant.

## Evidence

- [The implementation](https://etherscan.io/address/0x398e1603c4f2aa8c7745001be9898be45e8ee214#code) recovers the trailer's signer with ecrecover and reverts unless that address is on the signer list.
- [The proxy's events](https://etherscan.io/address/0x0a189dd1b9e5fac0a12084bc2b32cc2496596a7c#events) show the signer setter has never logged a signer since deployment; the owner is not on the list.

## Reviewer notes

### Mechanism

The proxy (EIP-1967 slot, implementation 0x398e1603, UUPS) runs packed-calldata entry points. The upgrade function 0x4f1ef286 and the signer setter 0x33778b84 both call the owner check at pc 0x2de0, comparing msg.sender with slot 0x64aa…0348. The trailer check is the subroutine at pc 0x459a: 0xaaa8ade8 calls it right after its header checks (pc 0x0802-0x080e), and the order decoder at pc 0x3268 (0x61461954) calls it at pc 0x3343. It needs 200+ bytes of calldata ending in "TRSG" (0x54525347), a block-number deadline at length-100 (error 0xba190dd5 when past), r at length-68 and an EIP-2098 s/v word at length-36 (s at most half the curve order). The digest is an EIP-712-style hash over the calldata between selector and trailer, plus msg.sender; the deadline word was not traced into it. ecrecover (address 1, all gas) gives the signer. At pcs 0x46c7-0x4710 the signer must be non-zero and its entry's low byte in the mapping at slot 0x64aa…035b must be non-zero, else revert 0x0d44954f: this is the signer list, not a used-nonce check (the trailer check reads no nonce or used-signature slot). View 0xe5e1f877(address); setter 0x33778b84(address[], bool), owner only, logs 0x805c01bf… per address. A separate list at slot …0356 (setter 0x9cae6eae, read at pc 0x43a3) gates callers, not signers. After a valid trailer 0xaaa8ade8 continues at pc 0x080f: reads balances of this contract and the caller (balanceOf), delegatecalls a module from transient storage (selector 0x657c307b), compares balance changes with calldata amounts, logs an event (topic 0xfe95c383…). Read from the bytecode, not executed.

### Checks

- Header facts at block 26,590,000. The proxy was created in block 26,585,236 by the owner through the CREATE2 factory 0x4e59…956c, whose tx holds all its logs (Upgraded, OwnershipTransferred, Initialized, a config event, 31 adapter registrations); no log of any topic follows it to block 26,590,000 (read in three windows, no topic filter).
- The setter's event has no log in that range (three checks of at most 2,000 blocks); the view answers false for the owner.
- Ruled out: ERC-1271 (selector 0x1626ba7e and its shifted form absent); a fixed gas amount (ecrecover gets GAS); a signed shortcut for the caller (the signer is a listed operator key, not the caller).
- Pattern: step 3 of "Choosing between patterns", a stored list the owner can replace, so the holder rotates before migrating; dormant while the list is empty.

### History

- 2026-12-11: judged from the runtime bytecode at block 26,590,000 (task #561, row 470). First read pcs 0x46c7-0x4704 as a used-nonce check; corrected: it is the signer list.

### Questions

- Do all signed entry points need a valid trailer, or do some order types at pc 0x3268 skip it? Only 0xaaa8ade8 was shown to always need it.
- Can a registered adapter (31 logged at deployment, delegatecalled from storage) write the signer list? Not read; if so, a signer could be listed without the setter's event.
