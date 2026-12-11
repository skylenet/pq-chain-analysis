---
id: contract-dcd16569-ecdsa-only-token-permit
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
  address: "0xdcd16569778b47f7a2b84b9c72262911bfe87478"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xdcd16569778b47f7a2b84b9c72262911bfe87478#code
  proxy_of: "0xc5971c52f4153cfddf72c4208b34cd4498ee1498"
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
impact: 
action: Upgrade the paymaster to check permits through ERC-1271 for accounts with code.
evidence_level: bytecode
checks:
- id: impl-slot
  storage: '0xdcd16569778b47f7a2b84b9c72262911bfe87478'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x000000000000000000000000c5971c52f4153cfddf72c4208b34cd4498ee1498'
  says: the proxy's EIP-1967 slot names the paymaster 0xc5971c52
  for: [what]
- id: recover
  bytecode: '0xc5971c52f4153cfddf72c4208b34cd4498ee1498'
  has: '7f7fffffffffffffffffffffffffffffff5d576e7357a4501ddfe92f46681b20a084116123eb579160209360809260ff5f9560405194855216868401526040830152606082015282805260015afa15'
  says: the paymaster recovers a permit signer with ecrecover, s bound checked, full gas
  for: [what, evidence-1]
- id: permit-typehash
  bytecode: '0xc5971c52f4153cfddf72c4208b34cd4498ee1498'
  has: '6e71edae12b1b97f4d1f60370fef10105fa2faae0126114a169c64845d6126c9'
  says: the digest is the ERC-2612 Permit(owner,spender,value,nonce,deadline) hash
  for: [what, evidence-1]
- id: paymaster-sel
  bytecode: '0xc5971c52f4153cfddf72c4208b34cd4498ee1498'
  has: '6352b7512c'
  says: the dispatcher carries validatePaymasterUserOp 0x52b7512c
  for: [what]
- id: no-1271
  bytecode: '0xc5971c52f4153cfddf72c4208b34cd4498ee1498'
  has: '1626ba7e'
  absent: true
  says: no ERC-1271 selector appears
  for: [what, justification]
- id: no-1271-shift
  bytecode: '0xc5971c52f4153cfddf72c4208b34cd4498ee1498'
  has: '630b135d3f60e11b'
  absent: true
  says: nor is that selector built by a shift
  for: [what]
- id: admin
  storage: '0xdcd16569778b47f7a2b84b9c72262911bfe87478'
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
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000001000000000000000000000000dcd16569778b47f7a2b84b9c72262911bfe874780000000000000000000000000000000000000000000000000000000000000001000000000000000000000000c5971c52f4153cfddf72c4208b34cd4498ee1498000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: '0xb73e7c55d1c769fcf1d28b645d7db10065ffd7d53a7616e80151edf6f9e6ea42'
  says: the key can announce an upgrade of this proxy (announce, 0xecec5a55)
  for: [justification, action]
- id: announce-other
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000001000000000000000000000000dcd16569778b47f7a2b84b9c72262911bfe874780000000000000000000000000000000000000000000000000000000000000001000000000000000000000000c5971c52f4153cfddf72c4208b34cd4498ee1498000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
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
- id: name
  bytecode: '0xc5971c52f4153cfddf72c4208b34cd4498ee1498'
  has: '4465736b52656e74'
  says: the paymaster's code carries the name DeskRent in its revert strings
  for: [what]
- id: rent
  call: '0xdcd16569778b47f7a2b84b9c72262911bfe87478'
  fn: rent()(address)
  is: '0x67586010a38776a63f4c74fbbcd7098416a060f7'
  says: the paymaster serves the channels 0x67586010
  for: [what]
- id: no-transfer
  bytecode: '0xc5971c52f4153cfddf72c4208b34cd4498ee1498'
  has: '23b872dd'
  absent: true
  says: the paymaster's code has no transferFrom selector
  for: [what, evidence-2]
- id: no-permit-call
  bytecode: '0xc5971c52f4153cfddf72c4208b34cd4498ee1498'
  has: 'd505accf'
  absent: true
  says: nor a permit selector, so it never submits the permit to the token
  for: [what, evidence-2]
- id: no-approve
  bytecode: '0xc5971c52f4153cfddf72c4208b34cd4498ee1498'
  has: '095ea7b3'
  absent: true
  says: nor an approve selector
  for: [evidence-2]
- id: supply
  call: '0x7277e20423d62b5bc0511c2546b168a80c0b4633'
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
  claims: "2ec54dd79fac76d2dd0e546ba2c02ce52a966f25ecf2e0923223804546156ac6"
related: []
---

## What happens

Rent's paymaster sponsors operations on the channels 0x67586010. It rebuilds an ERC-2612 permit digest and recovers the owner with ecrecover, with no ERC-1271 path. It moves no tokens itself; what a passing check unlocks is open. Dormant: the channels' DINE token has no supply.

## Evidence

- [The paymaster](https://etherscan.io/address/0xdcd16569778b47f7a2b84b9c72262911bfe87478#code) rebuilds the ERC-2612 permit digest and recovers the owner with ecrecover.
- [The same code](https://etherscan.io/address/0xdcd16569778b47f7a2b84b9c72262911bfe87478#code) has no transferFrom, approve or permit selector: the permit it checks moves no tokens here.

## Reviewer notes

### Mechanism

The proxy 0xdcd16569 delegatecalls 0xc5971c52 (EIP-1967 slot). The permit helper builds keccak256 of the Permit typehash 0x6e71edae with the token's DOMAIN_SEPARATOR (staticcall 0x3644e515) and the owner, spender, value, nonce and deadline from calldata, then recovers v, r, s with the OZ ECDSA tryRecover and compares the result with the owner from the call. The paymaster carries validatePaymasterUserOp (0x52b7512c) and the channel selectors it sponsors (DELIVER, CLAIM, REFUND); it makes only static calls. The proxy's admin 0x4841eb2b is a contract whose key 0x594aa03b (no code, no transaction sent) announces an upgrade; after 12 hours carryOut calls upgradeToAndCall.

### Checks

- Header facts at block 26,590,000; row 413 of the post-snapshot proxy rows (#524), family 0x60d7cbec.
- The finder's claim that a forged permit approves the paymaster for a holder's tokens is withdrawn: the code has no transferFrom, approve or permit selector and makes no state-changing call.
- Upgrade path: announce from the key returns the announcement id, any other caller gets NotKey().

### Questions

What the permit check gates: whether it runs inside validatePaymasterUserOp, so that a forged permit makes the paymaster pay an operation's gas from its EntryPoint deposit (the operator's money, which would also bring PQ-23 into view), or only a view. This decides whose money is at stake and the rating.

### History

- 2026-12-10: judged from the runtime bytecode at block 26,590,000 (task #561).
- 2026-12-11: checked by parithosh:01a257b2-5531 (task #1527): the token-approval claim withdrawn (no transfer or approve path), mechanism's proxy corrected, upgrade authority and dormant state added; whose and impact left open.
