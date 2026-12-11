---
id: contract-47c60fe1-signature-rechecked
format: 2
title: Proofs against a producer fail once its account takes real code
status: candidate
severity: LOW
justification: A producer whose account takes real code escapes the proof; the admin's key can upgrade the contract.
category: voided-by-migration
pattern: PQ-15
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x47c60fe101573066b6850c043c7eb9eba2c00f77"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x47c60fe101573066b6850c043c7eb9eba2c00f77#code
  proxy_of: "0x3470028b5bc9b3f59628f592f15754f891b63b5c"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x4841eb2b445e1ee2da4d88756f3a08f24f33376f"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Upgrade the proof check to verify producers through ERC-1271 when their account has real code, before the contracts go live.
evidence_level: bytecode
checks:
- id: impl-slot
  storage: '0x47c60fe101573066b6850c043c7eb9eba2c00f77'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x0000000000000000000000003470028b5bc9b3f59628f592f15754f891b63b5c'
  says: the proxy's EIP-1967 slot names the implementation 0x3470028b
  for: [what]
- id: recover
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '60015afa156104dc575f5190610e7b6001600160a01b0383161515610c5b56'
  says: the code calls the ecrecover precompile with all its gas and rejects a result only when the address is zero
  for: [what, evidence-1, justification]
- id: bad-signature
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '7450726f6f66733a20626164207369676e617475726560581b'
  says: "that rejection reads \"Proofs: bad signature\""
  for: [what, evidence-1]
- id: same-signer
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '5b6001600160a01b03868116911603610a5a57'
  says: two recovered addresses are subtracted and a difference jumps to a revert, so the two must be equal
  for: [what, evidence-2]
- id: one-producer
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '50726f6f66733a206e6f74206f6e652070726f6475636572'
  says: "that revert reads \"Proofs: not one producer\""
  for: [what, evidence-2]
- id: opening
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '01356001600160a01b038116908190036104e7576001600160a01b0389161491826107af575b50501561075f57'
  says: on the opening path a recovered address is compared for equality with an address word read from the call data
  for: [what, evidence-2]
- id: opening-text
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '50726f6f66733a206e6f74207468652070726f64756365722773206f70656e69'
  says: "failing that comparison reverts with \"Proofs: not the producer's opening\""
  for: [what, evidence-2]
- id: report
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '63e57d605160e01b855260018060a01b03169c8d60048601521660248401523360448401525af1'
  says: the code makes a CALL to function 0xe57d6051 with an address, a 64-bit value and CALLER as its arguments
  for: [what]
- id: no-1271
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '1626ba7e'
  absent: true
  says: no ERC-1271 selector appears
  for: [what, evidence-2, action]
- id: no-1271-shift
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '630b135d3f60e11b'
  absent: true
  says: nor is that selector built by a shift
  for: [what, evidence-2, action]
- id: config-read
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '63daddb17960e01b81526020816004817f000000000000000000000000e3b72ff4f16a20c881e6365524168f8fc137dea96001600160a01b03165afa'
  says: the code staticcalls function 0xdaddb179 on 0xe3b72ff4, the settings contract, before it recovers a signer
  for: [what, evidence-3]
- id: settled
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '634c18768d60e01b84521660048301525afa9081156104dc57'
  says: the proof path then staticcalls settledAt(uint256) (0x4c18768d) and reverts if the call fails
  for: [what]
- id: opening-verify
  bytecode: '0x3470028b5bc9b3f59628f592f15754f891b63b5c'
  has: '63f6da23c160e01b'
  says: the opening path builds a call to function 0xf6da23c1
  for: [what]
- id: config-zero
  call: '0xe3b72ff4f16a20c881e6365524168f8fc137dea9'
  data: '0xdaddb179'
  is: '0x0000000000000000000000000000000000000000000000000000000000000000'
  says: the settings contract returns the zero address for 0xdaddb179
  for: [what, evidence-3]
- id: config-zero-2
  call: '0xe3b72ff4f16a20c881e6365524168f8fc137dea9'
  data: '0x47dd63f5'
  is: '0x0000000000000000000000000000000000000000000000000000000000000000'
  says: and for 0x47dd63f5, the other getter the proof path calls
  for: [notes]
- id: admin
  storage: '0x47c60fe101573066b6850c043c7eb9eba2c00f77'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x0000000000000000000000004841eb2b445e1ee2da4d88756f3a08f24f33376f'
  says: the proxy's admin slot names 0x4841eb2b, which can upgrade it
  for: [justification, action]
- id: key
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  fn: key()(address)
  is: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  says: the admin contract's key is 0x594aa03b, an account that has sent no transaction
  for: [justification, action]
- id: key-eoa
  code: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: empty
  says: that key has no code
  for: [justification]
- id: announce-key
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e0000000000000000000000000000000000000000000000000000000000000000100000000000000000000000047c60fe101573066b6850c043c7eb9eba2c00f7700000000000000000000000000000000000000000000000000000000000000010000000000000000000000003470028b5bc9b3f59628f592f15754f891b63b5c000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: '0xb02851baff1890a0d627f08e4b06ded43ad9e6ff0e601c1e8d1fa655219599ca'
  says: the key can announce an upgrade of this proxy (announce, 0xecec5a55)
  for: [justification, action]
- id: announce-other
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e0000000000000000000000000000000000000000000000000000000000000000100000000000000000000000047c60fe101573066b6850c043c7eb9eba2c00f7700000000000000000000000000000000000000000000000000000000000000010000000000000000000000003470028b5bc9b3f59628f592f15754f891b63b5c000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x000000000000000000000000000000000000dead'
  reverts_with: '0x1e629b72'
  says: any other caller is refused with NotKey()
  for: [justification]
- id: delay
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  fn: DELAY()(uint256)
  is: 43200
  says: an announced upgrade waits 12 hours
  for: [notes]
- id: upgrade-call
  bytecode: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  has: '278f7943'
  says: the admin contract builds the proxy's upgradeToAndCall selector (0x278f7943 shifted left by one bit)
  for: [justification, notes]
- id: not-ended
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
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

A proof function recovers the signer of two signed outputs, or of one output and the opening naming its producer, with ecrecover. It takes any non-zero result, requires a match, then calls another contract with that address and the caller. Dormant: its settings contract returns the zero address.

## Evidence

- [The implementation](https://etherscan.io/address/0x3470028b5bc9b3f59628f592f15754f891b63b5c#code) recovers each signer with ecrecover and rejects only a zero result.
- [The same code](https://etherscan.io/address/0x3470028b5bc9b3f59628f592f15754f891b63b5c#code) needs both signers to be one address, or one to match the opening's producer; it has no ERC-1271 call.
- [The settings contract](https://etherscan.io/address/0xe3b72ff4f16a20c881e6365524168f8fc137dea9#code) returns the zero address for the getter the proof code calls first.

## Reviewer notes

### Mechanism

The proxy 0x47c60fe1 (transparent proxy, admin 0x4841eb2b fixed in its code) delegatecalls 0x3470028b. The one state-changing entry, 0x4e8ea331, takes three calldata structs. For a signed output the code hashes abi.encode(tag 0xd5500918, chain id, the address the settings contract returns for 0xdaddb179, the output's fields), wraps it as an EIP-191 message hash and calls ecrecover (precompile 1, all gas, no code-size test, no ERC-1271), requiring a 65-byte signature and a non-zero result. If the record at offset 0xc0 of the third struct has kind byte 2 (opening path), the recovered address must equal that record's address word and a staticcall of 0xf6da23c1 on the settings address must return true. Otherwise the second output is recovered the same way and must give the same address. Both paths then require the outputs to share id and input words but differ in the word at +0x80, staticcall settledAt(uint256) on the settings address, and CALL 0xe57d6051(recovered address, a 64-bit field of the first output, caller) on an address got from 0x47dd63f5 on the settings contract and then 0x1bf784ec, after an extcodesize test. The recovered address is compared with nothing stored or immutable: it is the accused producer's key, not a claimant; the claimant is msg.sender, recorded in a mapping and passed on. Under EIP-8151 a producer with real code recovers nothing and the proof reverts.

### Checks

- Header facts at block 26,590,000; leftover row 475 (task #561), implementation unverified.
- Read from the runtime bytecode (disassembly, symbolic stack walk), then replayed on a local EVM with mock settings contracts: two outputs of one id signed by one key reach the CALL with signer, id and caller; a wrong opening address reverts "Proofs: not the producer's opening"; a zero settings answer reverts both paths.
- Settings contract 0xe3b72ff4 is another proxy of the same code (implementation 0xe5a2ced4) with storage slots 0 to 4 empty: unwired. Both proof paths call the settings address and decode a 32-byte answer, so with the zero address they revert.

### Questions

What the callee of 0xe57d6051 does with the producer, id and caller (a penalty, a reward, a record): it decides whose money the proof protects and whether LOW is right. Its address is unreadable while the settings contract is unset; `whose` stays empty for that reason.

Whether the settings contract will be set up or the deployment is abandoned; filed as dormant, not closed.

Which project this is: the admin is shared with card 0xdcd16569 (DINE token); no verified source or team statement was read.

### History

- 2026-12-11: judged from the runtime bytecode at block 26,590,000 and replayed locally (task #561, row 475): signer role is the accused producer; recovery is only required to be non-zero; compared with the other output's signer or the opening's address word.
