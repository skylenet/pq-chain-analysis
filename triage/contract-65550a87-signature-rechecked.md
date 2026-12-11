---
id: contract-65550a87-signature-rechecked
format: 2
title: Reports against a producer fail once its signing account takes real code
status: candidate
severity: LOW
justification: A producer whose account takes real code escapes reports; a live admin can upgrade the check.
category: voided-by-migration
pattern: PQ-15
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x65550a871bb02420ac9c820f98dda53e91d55be4"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x65550a871bb02420ac9c820f98dda53e91d55be4#code
  proxy_of: "0x2d5b173704cc1884ad22555d99e9962f3e7390bd"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Upgrade the contract to accept a producer's signature through ERC-1271 when its account has code.
evidence_level: bytecode
checks:
- id: impl-slot
  storage: '0x65550a871bb02420ac9c820f98dda53e91d55be4'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x0000000000000000000000002d5b173704cc1884ad22555d99e9962f3e7390bd'
  says: the proxy's EIP-1967 slot names the implementation 0x2d5b1737
  for: [what, notes]
- id: recover
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '82805260015afa156104dc575f5190610e7b6001600160a01b0383161515610c5b56'
  says: the code calls the precompile at address 1 and then requires only that the 160-bit word it returned is non-zero
  for: [what, evidence-1, justification, notes]
- id: require
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '5b15610c6257565b60405162461bcd60e51b815260206004820152601560248201527450726f6f66733a20626164207369676e617475726560581b6044820152606490fd'
  says: "that requirement reverts with the text \"Proofs: bad signature\""
  for: [what, evidence-1, notes]
- id: no-1271
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '1626ba7e'
  absent: true
  says: no ERC-1271 selector appears in the code
  for: [what, evidence-2, justification]
- id: no-1271-shift
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '630b135d3f60e11b'
  absent: true
  says: nor is that selector built by a shift
  for: [what, evidence-2]
- id: opening-eq
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '6001600160a01b0389161491826107af575b50501561075f'
  says: the caller of the recovery compares the recovered address with an address read from the opening, and reverts if they differ
  for: [notes]
- id: opening-text
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '50726f6f66733a206e6f74207468652070726f64756365722773206f70656e69'
  says: "that revert's text begins \"Proofs: not the producer's openi\""
  for: [notes]
- id: one-producer
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '6001600160a01b03868116911603610a5a57'
  says: on the other path the two recovered addresses are compared with each other and must be equal
  for: [notes]
- id: one-producer-text
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '50726f6f66733a206e6f74206f6e652070726f6475636572'
  says: "that revert's text is \"Proofs: not one producer\""
  for: [notes]
- id: two-outputs-text
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '50726f6f66733a206e6f742074776f206f757470757473206f66206f6e652069'
  says: "a further revert's text begins \"Proofs: not two outputs of one i\""
  for: [notes]
- id: report-call
  bytecode: '0x2d5b173704cc1884ad22555d99e9962f3e7390bd'
  has: '63e57d605160e01b855260018060a01b03169c8d60048601521660248401523360448401525af1'
  says: the code calls selector e57d6051 with an address as first argument, a uint64 as second and CALLER as third
  for: [what, notes]
- id: paybook-open
  call: '0xbf330faab9904e3edc6af3e6df68abe0b1d5437b'
  data: '0xe57d6051000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000beef'
  from: '0x65550a871bb02420ac9c820f98dda53e91d55be4'
  is: '0x'
  says: the pay book accepts that call from this contract
  for: [what, evidence-3]
- id: paybook-closed
  call: '0xbf330faab9904e3edc6af3e6df68abe0b1d5437b'
  data: '0xe57d6051000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000beef'
  from: '0x000000000000000000000000000000000000dead'
  reverts_with: 'PayBook: not the two-faced book'
  says: the pay book refuses the same call from any other address
  for: [evidence-3, notes]
- id: admin-slot
  storage: '0x65550a871bb02420ac9c820f98dda53e91d55be4'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000042166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  says: the proxy's admin slot names 0x42166ee1, which can upgrade it
  for: [justification, action]
- id: proxy-upgrade
  bytecode: '0x65550a871bb02420ac9c820f98dda53e91d55be4'
  has: '63278f794360e11b'
  says: the proxy builds the upgradeToAndCall selector (0x278f7943 shifted left by one bit) for its admin
  for: [justification, action]
- id: key
  call: '0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  fn: key()(address)
  is: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  says: the admin contract's key is 0x594aa03b
  for: [justification, action]
- id: key-eoa
  code: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: empty
  says: that key has no code
  for: [justification]
- id: key-nonce
  nonce: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: 0
  says: the key has sent no transaction, so it is presumed live
  for: [justification]
- id: announce-key
  call: '0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e0000000000000000000000000000000000000000000000000000000000000000100000000000000000000000065550a871bb02420ac9c820f98dda53e91d55be400000000000000000000000000000000000000000000000000000000000000010000000000000000000000002d5b173704cc1884ad22555d99e9962f3e7390bd000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: '0xd3cd4fa36ae11a2c2d8a19941dc6ee653f104419063b06510a4ea94909f472b5'
  says: the key can announce an upgrade of this proxy (announce, 0xecec5a55)
  for: [justification, action]
- id: announce-other
  call: '0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e0000000000000000000000000000000000000000000000000000000000000000100000000000000000000000065550a871bb02420ac9c820f98dda53e91d55be400000000000000000000000000000000000000000000000000000000000000010000000000000000000000002d5b173704cc1884ad22555d99e9962f3e7390bd000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x000000000000000000000000000000000000dead'
  reverts_with: '0x1e629b72'
  says: any other caller is refused with NotKey()
  for: [justification]
- id: delay
  call: '0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  fn: DELAY()(uint256)
  is: 43200
  says: an announced upgrade waits 12 hours
  for: [notes]
- id: upgrade-call
  bytecode: '0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  has: '278f7943'
  says: the admin contract builds the proxy's upgradeToAndCall selector (0x278f7943 shifted left by one bit)
  for: [justification, notes]
- id: not-ended
  call: '0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  fn: ended()(bool)
  is: false
  says: the admin contract's upgrade right has not ended
  for: [justification]
sources:
- who: "CPerezz:01a257fe, Claude"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

A report shows that a producer signed outputs that conflict. The contract recovers each signature with ecrecover only, with no ERC-1271 path, and hands the key to the pay book 0xbf330faa. Once the producer's account has real code, no address comes back and the report reverts.

## Evidence

- [The contract](https://etherscan.io/address/0x2d5b173704cc1884ad22555d99e9962f3e7390bd#code) recovers a producer's signature with ecrecover and reverts with "Proofs: bad signature" unless a non-zero address comes back.
- [The same code](https://etherscan.io/address/0x2d5b173704cc1884ad22555d99e9962f3e7390bd#code) has no ERC-1271 selector, so an account with real code has no way to answer.
- [The pay book](https://etherscan.io/address/0xbf330faab9904e3edc6af3e6df68abe0b1d5437b#code) takes the report only from this contract; any other caller reverts with "PayBook: not the two-faced book".

## Reviewer notes

### Mechanism

The proxy 0x65550a87 delegatecalls 0x2d5b1737 (EIP-1967 slot); only its admin 0x42166ee1 upgrades it. Selector 0x4e8ea331 takes three structs. A, and B on one path, is a signed record (uint8, uint64, uint32, five words, a 65-byte signature). The digest is the eth_sign hash of keccak256(typehash 0xd5500918, chain id, the address 0xffd19816.daddb179() returns, the fields). The helper at pc 0xc9f recovers it at pc 0xe5f; its only test is a non-zero result (memory word 0 is zeroed before the call, so a precompile that returns nothing gives zero and it reverts). No code-size test, no ERC-1271 selector. The helper returns the address and the caller compares it: if the opening C has kind byte 2, A's signer must equal an address inside C and a view call with selector 0xf6da23c1 must pass; otherwise B is recovered too, both signers must be equal, and A and B must agree on three fields and differ in the next. The recovered address then goes first into 0xbf330faa.e57d6051(signer, uint64 of A, caller) and is the third topic of event 0xe5445d96; CALLER is also recorded as the reporter. Nothing authenticates the caller. The accused is the producer key, the reporter is the caller.

### Checks

- eth_getCode at block 26,590,000: 794 bytes
- EIP-1967 implementation slot at block 26,590,000: 0x2d5b173704cc1884ad22555d99e9962f3e7390bd
- EIP-1967 admin slot at block 26,590,000: 0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c
- Sourcify/Blockscout for 0x65550a871bb02420ac9c820f98dda53e91d55be4: not verified
- Sourcify/Blockscout for 0x2d5b173704cc1884ad22555d99e9962f3e7390bd: not verified
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0
- Read from the runtime bytecode with a stack tracer from the dispatcher; the pay book gate was also called from this contract and from another address.
- Admin contract 0x42166ee1: key 0x594aa03b (no code, no transaction), announce from the key accepted by a dry run, DELAY 12 hours, not ended.

### Questions

What the pay book does with the reported key (it asks 0x65d74f0c about the signer and an id first, then calls a further contract): a penalty on the producer's stake or only a record. This decides whose money is at stake and whether LOW holds.

Whether this contract has judged any report yet is not established.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26590000; judged from the runtime bytecode (task #561, row 469).
