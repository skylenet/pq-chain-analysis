---
id: contract-8ef0488a-ecdsa-only-token-permit
format: 2
title: Rent's paymaster checks ERC-2612 permits only through ecrecover
status: candidate
severity: MEDIUM
justification: A forged permit passes the paymaster's own check; the admin's key can upgrade it.
category: quantum-exposure
pattern: PQ-1
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x8ef0488a8494f2e368f7ad723913d2fce3810a57"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x8ef0488a8494f2e368f7ad723913d2fce3810a57#code
  proxy_of: "0x3ee692457b2e45d685ea473c249feeb0ade90454"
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
impact: 
action: Upgrade the paymaster to check permits through ERC-1271 for accounts with code.
evidence_level: bytecode
checks:
- id: impl-slot
  storage: '0x8ef0488a8494f2e368f7ad723913d2fce3810a57'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x0000000000000000000000003ee692457b2e45d685ea473c249feeb0ade90454'
  says: the proxy's EIP-1967 slot names the paymaster 0x3ee69245
  for: [what]
- id: recover
  bytecode: '0x3ee692457b2e45d685ea473c249feeb0ade90454'
  has: '7f7fffffffffffffffffffffffffffffff5d576e7357a4501ddfe92f46681b20a084116123eb579160209360809260ff5f9560405194855216868401526040830152606082015282805260015afa15'
  says: the paymaster recovers a permit signer with ecrecover, s bound checked, full gas
  for: [what, evidence-1]
- id: permit-typehash
  bytecode: '0x3ee692457b2e45d685ea473c249feeb0ade90454'
  has: '6e71edae12b1b97f4d1f60370fef10105fa2faae0126114a169c64845d6126c9'
  says: the digest is the ERC-2612 Permit(owner,spender,value,nonce,deadline) hash
  for: [what, evidence-1]
- id: paymaster-sel
  bytecode: '0x3ee692457b2e45d685ea473c249feeb0ade90454'
  has: '6352b7512c'
  says: the dispatcher carries validatePaymasterUserOp 0x52b7512c
  for: [what]
- id: no-1271
  bytecode: '0x3ee692457b2e45d685ea473c249feeb0ade90454'
  has: '1626ba7e'
  absent: true
  says: no ERC-1271 selector appears
  for: [what, justification]
- id: no-1271-shift
  bytecode: '0x3ee692457b2e45d685ea473c249feeb0ade90454'
  has: '630b135d3f60e11b'
  absent: true
  says: nor is that selector built by a shift
  for: [what]
- id: admin
  storage: '0x8ef0488a8494f2e368f7ad723913d2fce3810a57'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x00000000000000000000000042166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  says: the proxy's admin slot names 0x42166ee1, which can upgrade it
  for: [justification, action]
- id: key
  call: '0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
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
  call: '0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000010000000000000000000000008ef0488a8494f2e368f7ad723913d2fce3810a5700000000000000000000000000000000000000000000000000000000000000010000000000000000000000003ee692457b2e45d685ea473c249feeb0ade90454000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: '0x24fa05c683dc190e69cc7752031cce24ae9e02a90d08ec2a7e5540439b0a5ef6'
  says: the key can announce an upgrade of this proxy (announce, 0xecec5a55)
  for: [justification, action]
- id: announce-other
  call: '0x42166ee1e6bf0e65fe47a0cff1c330d07c1b740c'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e000000000000000000000000000000000000000000000000000000000000000010000000000000000000000008ef0488a8494f2e368f7ad723913d2fce3810a5700000000000000000000000000000000000000000000000000000000000000010000000000000000000000003ee692457b2e45d685ea473c249feeb0ade90454000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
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
- id: name
  bytecode: '0x3ee692457b2e45d685ea473c249feeb0ade90454'
  has: '4465736b52656e74'
  says: the paymaster's code carries the name DeskRent in its revert strings
  for: [what]
- id: rent
  call: '0x8ef0488a8494f2e368f7ad723913d2fce3810a57'
  fn: rent()(address)
  is: '0x86b1a2e2ba0c7bb8325c8e2e178e8db4d6d5fc10'
  says: the paymaster serves the channels 0x86b1a2e2
  for: [what]
- id: no-transfer
  bytecode: '0x3ee692457b2e45d685ea473c249feeb0ade90454'
  has: '23b872dd'
  absent: true
  says: the paymaster's code has no transferFrom selector
  for: [what, evidence-2]
- id: no-permit-call
  bytecode: '0x3ee692457b2e45d685ea473c249feeb0ade90454'
  has: 'd505accf'
  absent: true
  says: nor a permit selector, so it never submits the permit to the token
  for: [what, evidence-2]
- id: no-approve
  bytecode: '0x3ee692457b2e45d685ea473c249feeb0ade90454'
  has: '095ea7b3'
  absent: true
  says: nor an approve selector
  for: [evidence-2]
- id: supply
  call: '0xe1ee4f0b0f9bea64883cc496df2da568c7f88e5c'
  fn: totalSupply()(uint256)
  is: 0
  says: the channels' DINE token has no supply at the block
  for: [what]
sources:
- who: "skylenet:T-01a26175-b6fd-7519-8dd3-1d0c1687ffc0"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews:
- who: "parithosh:01a257b2-5531, claude"
  date: 2026-12-11
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Bytecode checks show ECDSA-only permit recovery and no transferFrom/approve/permit selector; key-announced upgrade path read; dormant state backed; what the check gates stays a question."
  claims: "b3974fe2370be00d6fba8f8ae3b57bad6740d424d554f43fbb2d3be33a56cdf9"
related: []
---

## What happens

Rent's paymaster sponsors operations on the channels 0x86b1a2e2. It rebuilds an ERC-2612 permit digest and recovers the owner with ecrecover, with no ERC-1271 path. It moves no tokens itself; what a passing check unlocks is open. Dormant: the channels' DINE token has no supply.

## Evidence

- [The paymaster](https://etherscan.io/address/0x8ef0488a8494f2e368f7ad723913d2fce3810a57#code) rebuilds the ERC-2612 permit digest and recovers the owner with ecrecover.
- [The same code](https://etherscan.io/address/0x8ef0488a8494f2e368f7ad723913d2fce3810a57#code) has no transferFrom, approve or permit selector: the permit it checks moves no tokens here.

## Reviewer notes

### Mechanism

The proxy 0x8ef0488a delegatecalls 0x3ee69245 (EIP-1967 slot). The permit helper builds keccak256 of the Permit typehash 0x6e71edae with the token's DOMAIN_SEPARATOR (staticcall 0x3644e515) and the owner, spender, value, nonce and deadline from calldata, then recovers v, r, s with the OZ ECDSA tryRecover and compares the result with the owner from the call. The paymaster carries validatePaymasterUserOp (0x52b7512c) and the channel selectors it sponsors (DELIVER, CLAIM, REFUND); it makes only static calls. The proxy's admin 0x42166ee1 is a contract whose key 0x594aa03b (no code, no transaction sent) announces an upgrade; after 12 hours carryOut calls upgradeToAndCall.

### Checks

- Header facts at block 26,590,000; row 459 of the post-snapshot proxy rows (#524), family 0x97cc6846.
- The finder's claim that a forged permit approves the paymaster for a holder's tokens is withdrawn: the code has no transferFrom, approve or permit selector and makes no state-changing call.
- Upgrade path: announce from the key returns the announcement id, any other caller gets NotKey().

### Questions

What the permit check gates: whether it runs inside validatePaymasterUserOp, so that a forged permit makes the paymaster pay an operation's gas from its EntryPoint deposit (the operator's money, which would also bring PQ-23 into view), or only a view. This decides whose money is at stake and the rating.

### History

- 2026-12-10: judged from the runtime bytecode at block 26,590,000 (task #561).
- 2026-12-11: checked by parithosh:01a257b2-5531 (task #1527): the token-approval claim withdrawn (no transfer or approve path), mechanism's proxy corrected, upgrade authority and dormant state added; whose and impact left open.
