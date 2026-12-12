---
id: contract-bca556ea-signed-shortcut-lost
format: 2
title: CALL holders whose accounts take real code lose permit
status: candidate
severity: INFORMATIONAL
justification: A holder loses only the signed way, and only by moving its account to real code; the direct approve
  still works.
category: migration-notice
pattern: PQ-19
study: eip-8151-impact
as_of: 2026-11-18
block: 26438999
contract:
  address: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  code: bytecode
  code_url: https://etherscan.io/address/0xbca556ea0dac44d8236fbc55d36a7fc849c01aff#code
  copies: 2
  family: b3dc71f2f27de1e29688ef73ac4f499a
  upgradeable: 'no'
value:
  usd: 0
  basis: held
activity:
  txs_90d: 0
impact: liveness
action: Tell holders that permit stops once their account takes real code; a direct approve call keeps working.
evidence_level: bytecode
checks:
- id: code
  code: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  is: contract
  bytes: 9293
  says: this address runs 9,293 bytes of code at the block
  for:
  - evidence-1
- id: permit-fn
  selector: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: permit(address,address,uint256,uint256,uint8,bytes32,bytes32)
  says: the code has permit, which takes the holder's signature
  for:
  - action
  - evidence-1
  - what
- id: approve-fn
  selector: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: approve(address,uint256)
  says: the code has a direct approve for the holder
  for:
  - action
  - evidence-1
  - justification
  - what
- id: no-1271
  selector: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: isValidSignature(bytes32,bytes)
  absent: true
  says: the code holds no ERC-1271 isValidSignature selector
  for:
  - action
  - evidence-1
  - justification
  - what
- id: no-1271-legacy
  selector: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: isValidSignature(bytes,bytes)
  absent: true
  says: the code holds no legacy isValidSignature selector
  for:
  - evidence-1
  - what
- id: typehash
  bytecode: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  has: 6e71edae12b1b97f4d1f60370fef10105fa2faae0126114a169c64845d6126c9
  says: the code holds the EIP-2612 Permit typehash
  for:
  - evidence-2
- id: precompile
  bytecode: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  has: 6000600187878787604051600081526020016040526040516112939493929190612239565b6020604051602081039080840390855afa
  says: the recovery calls address 1 with all remaining gas (GAS before STATICCALL)
  for:
  - evidence-2
- id: invalid-sig
  bytecode: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  has: 45524332305065726d69743a20696e76616c6964207369676e6174757265
  says: the code holds the reason permit reverts with when the signer is not the owner
  for:
  - evidence-2
- id: permit-ok
  call: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  data: '0xd505accf0000000000000000000000007e5f4552091a69125d5dfcb7b8c2659029395bdf000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000000000000000000003e80000000000000000000000000000000000000000000000000000000077359400000000000000000000000000000000000000000000000000000000000000001be8ed032327128f732148cd117da4f466c39d979fd4a5ff9283d24bff8c666b2219da58a36d7cc2ad390a0337644e824202ebbc59d660d6fc6759f4e3eee56c96'
  from: '0x0000000000000000000000000000000000000002'
  is: ''
  says: a valid permit for an EOA holder succeeds whoever sends it
  for:
  - action
  - evidence-2
  - what
- id: permit-wrong-owner
  call: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  data: '0xd505accf0000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000000000000000000003e80000000000000000000000000000000000000000000000000000000077359400000000000000000000000000000000000000000000000000000000000000001be8ed032327128f732148cd117da4f466c39d979fd4a5ff9283d24bff8c666b2219da58a36d7cc2ad390a0337644e824202ebbc59d660d6fc6759f4e3eee56c96'
  from: '0x0000000000000000000000000000000000000002'
  reverts_with: 'ERC20Permit: invalid signature'
  says: permit refuses a signature whose recovered address is not the owner
  for:
  - evidence-2
  - justification
  - what
- id: approve-ok
  call: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: approve(address,uint256)(bool)
  args:
  - '0x000000000000000000000000000000000000dEaD'
  - 1
  from: '0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf'
  is: true
  says: approve sets the caller's own allowance with no signature
  for:
  - evidence-2
  - what
- id: symbol
  call: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: symbol()(string)
  is: CALL
  says: the token's symbol is CALL
  for:
  - evidence-3
  - what
- id: supply
  call: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: totalSupply()(uint256)
  is: '1000000000000000000000000000'
  says: the token's supply is non-zero at the block
  for:
  - evidence-3
  - what
- id: zero-balance
  call: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: balanceOf(address)(uint256)
  args:
  - '0x0000000000000000000000000000000000000000'
  is: '0'
  says: no tokens sit at the zero address
  for:
  - notes
- id: domain
  call: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: DOMAIN_SEPARATOR()(bytes32)
  is: '0xffb8717cc9c4e02261d489c35ab1657a02c99ffa82da68e0d38dcc2588f39a1e'
  says: permit's EIP-712 domain separator at the block
  for:
  - notes
- id: nonce
  call: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  fn: nonces(address)(uint256)
  args:
  - '0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf'
  is: '0'
  says: the signing account's permit nonce is 0 at the block
  for:
  - notes
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; a 7702 delegation still recovers
  for:
  - what
- id: baked
  bytecode: '0xbca556ea0dac44d8236fbc55d36a7fc849c01aff'
  has: bca556ea0dac44d8236fbc55d36a7fc849c01aff
  says: the code carries this address as a constant
  for:
  - notes
sources:
- study: eip-8151-impact
  who: Claude (families read, judged from bytecode or placed by measured rules)
  date: 2026-11-19
  by: ai-assisted
  verdict: reported
reviews:
- who: r-bca556ea, the row's refuter
  date: 2026-12-11
  by: ai-assisted
  verdict: confirmed
  note: agree, no objection
- who: reader-62, the reader who settled the row
  date: 2026-12-11
  by: ai-assisted
  verdict: confirmed
  rating: INFORMATIONAL
  note: 'kept: Unverified code, holds nothing itself, at an address whose token is CALL (supply 1e27, two codeless
    EOAs hold 99.9999%). Its permit is OZ-style ERC-2612: the owner must equal the recovered address, the ECDSA
    library reverts when ecrecover returns nothing, there is no ERC-1271 or EXTCODESIZE path, and the one STATICCALL
    to 0x01 forwards all gas. approve works from an EOA and from a contract. A holder whose account takes real code
    loses permit and keeps approve. PQ-19, INFORMATIONAL, liveness. The refuter re-ran 13 attempts and confirmed
    permit writing allowance[owner][spender] and approve writing allowance[msg.sender][spender]. Evidence level
    bytecode, so the card stays a candidate. Header name and activity are the scaffold''s reads; the gateway refuses
    logs wider than 2,000 blocks so the 90-day count could not be settled.'
- who: "reader-62"
  date: 2026-12-12
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Permit recovers with ecdsa and reverts ERC20Permit: invalid signature for another owner, approve sets the caller's allowance, and neither ERC-1271 selector is in the code; supply is 1e27 CALL."
  claims: "1ec73b2d77c679d41ad8e09a83ad58f11828ca89314208831f297b801a4a3ada"
related: []
---

## What happens

The CALL token lets a holder approve a spender with an ECDSA-signed permit or by calling approve itself. A holder whose account takes real code loses permit; approve stays open to that account, and an EIP-7702 delegation keeps working. Its supply is 1,000,000,000 CALL at the block.

## Evidence

- [The deployed code](https://etherscan.io/address/0xbca556ea0dac44d8236fbc55d36a7fc849c01aff#code) (unverified) has permit and approve, and no ERC-1271 selector.
- [permit](https://etherscan.io/address/0xbca556ea0dac44d8236fbc55d36a7fc849c01aff#code) recovers the signer and reverts with ERC20Permit: invalid signature unless it is the owner; [approve](https://etherscan.io/address/0xbca556ea0dac44d8236fbc55d36a7fc849c01aff#code) sets the caller's own allowance without a signature.
- [The token](https://etherscan.io/token/0xbca556ea0dac44d8236fbc55d36a7fc849c01aff#balances) has a supply of 1,000,000,000 CALL at the block.

## Reviewer notes

### Mechanism

Unverified 9,293-byte ERC-20 with the OpenZeppelin ERC20Permit layout and 15 functions; the fallback reverts and there is no owner, mint or pause. permit (0xd505accf) checks the deadline, builds keccak256(abi.encode(PERMIT_TYPEHASH 0x6e71edae..., owner, spender, value, nonces[owner]++, deadline)) and hashes it with the 0x1901 prefix under the EIP-712 domain. The cached separator 0xffb8717c... is the one this address computes from its name CaesarVenomGubbinsBossyMadapesValhallaKobaSapphireBruiser, version 1 and chain 1. It then calls the precompile at address 1 with all remaining gas, requires the recovered address to equal the owner argument and reverts 'ERC20Permit: invalid signature' otherwise; on a match it calls the internal approve that writes allowance[owner][spender] and emits Approval. approve(address,uint256) writes the caller's own allowance with no signature. Neither isValidSignature selector is present, so a holder with real code is never asked.

### Checks

- Header facts: this address alone, at block 26,438,999; 2 addresses run this code.
- Ruled out: an ERC-1271 path for holders with code: the code holds neither isValidSignature selector, and permit's only comparison is the owner argument.
- Ruled out: a fixed gas amount: the recovery passes GAS to the precompile, so nothing fails for everyone on the day the change activates.
- Ruled out: another signed function left out: the dispatcher lists 15 functions, none other than permit recovers a signature, and the fallback reverts.
- Ruled out: an unused or burned token: totalSupply is 1,000,000,000,000,000,000,000,000,000 base units at the block and the zero address holds none.
- Ruled out: the one other address the study's tables count in this code family: another deployer's deployment of the same runtime code, which carries this address as a constant (the cached EIP-712 address), so this one is the original; the other's state is not read here, and this card's facts, state and checks are this address's own.
- Ruled out: a proxy or upgradeable code at this address: no proxy and no delegation are read and the address is not upgradeable, so the code read is the token itself.

### Questions

- Who holds CALL at the block: its supply is 1,000,000,000 and no holder is read, so the accounts this notice is for can only be listed from the token's Transfer logs.

### History

- 2026-11-19: reported by study eip-8151-impact.
- 2026-12-12: reviewed again and rewritten from checks that were re-run.
