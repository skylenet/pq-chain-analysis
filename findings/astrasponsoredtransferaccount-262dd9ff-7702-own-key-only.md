---
id: astrasponsoredtransferaccount-262dd9ff-7702-own-key-only
format: 2
title: Tokens lock if an account takes this transfer logic as real code
status: candidate
severity: INFORMATIONAL
justification: Breaks only if an account takes this logic as real code; an EIP-7702 delegation keeps working.
category: migration-notice
pattern: PQ-20
study: eip-8151-impact
as_of: 2026-11-18
block: 26438999
contract:
  address: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  name: AstraSponsoredTransferAccount
  code: verified
  code_url: https://etherscan.io/address/0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373#code
  copies: 6
  family: 094b85945202a4e2c7d1dfd135caa62b
  upgradeable: 'no'
value:
  usd: 0
  basis: held
activity:
  txs_90d: 0
impact: funds-locked
action: Keep the EIP-7702 delegation, or move the tokens out, before an account on this logic takes real code.
evidence_level: bytecode
checks:
- id: code
  code: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  is: contract
  says: 'this address holds real code: it is the logic, not a delegated account'
  for:
  - notes
- id: nonce
  nonce: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  is: 1
  says: the address has nonce 1, as a contract that deployed nothing
  for:
  - notes
- id: bal
  call: '0xca11bde05977b3631167028862be2a173976ca11'
  fn: getEthBalance(address)(uint256)
  args:
  - '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  is: '0'
  says: this address holds no ETH
  for:
  - evidence-2
- id: sel
  says: the sponsored transfer function is in the code
  bytecode: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  has: 8063d18d3f0514
  for:
  - evidence-2
- id: acct
  bytecode: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  has: 306102cf6020860186610e32565b6001600160a01b0316146102f657
  says: the transfer's account field must equal the address the code runs at
  for:
  - action
  - justification
  - what
- id: own
  bytecode: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  has: 5b3061044d610446866106d0565b858561082a565b6001600160a01b03161461047457
  says: the recovered signer must equal the address the code runs at, else the call reverts
  for:
  - action
  - evidence-1
  - justification
  - what
- id: rec
  bytecode: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  has: 60019060a0016020604051602081039080840390855afa
  says: the recovery calls the ecrecover precompile with all remaining gas
  for:
  - evidence-1
- id: xfer
  bytecode: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  has: 63a9059cbb60e01b17905291515f92839290871691610a9c9190610e6a565b5f604051808303815f865af1
  says: the only CALL sends an ERC-20 transfer with no ETH value
  for:
  - evidence-2
  - what
- id: noexec
  selector: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  fn: execute(address,uint256,bytes)
  absent: true
  says: no execute(address,uint256,bytes)
  for:
  - action
  - evidence-2
  - what
- id: noexecb
  selector: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  fn: executeBatch((address,uint256,bytes)[])
  absent: true
  says: no executeBatch
  for:
  - evidence-2
  - what
- id: no7821
  selector: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  fn: execute(bytes32,bytes)
  absent: true
  says: no ERC-7821 execute
  for:
  - evidence-2
  - what
- id: no1271
  selector: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  fn: isValidSignature(bytes32,bytes)
  absent: true
  says: no ERC-1271 isValidSignature
  for:
  - evidence-2
  - what
- id: other
  call: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  data: '0xd18d3f05000000000000000000000000262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373000000000000000000000000dac17f958d2ee523a2206206994597c13d831ec7000000000000000000000000222222222222222222222222222222222222222200000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000000000000000000000000000033333333333333333333333333333333333333330000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000174876e7ff0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001800000000000000000000000000000000000000000000000000000000000000041197595b044ffc4a7d42f2b976893f0cf45e2fad0e22bdbd6fe44a32ddcc2444776da24a1767d8ff205cb522066bd558e5066bdf4bc3efcf0534dc42617b18fd31b00000000000000000000000000000000000000000000000000000000000000'
  reverts_with: '0x8baa579f'
  says: a transfer for this address signed by another key (0x1a642f0e) over the digest the code returns is refused
    at the signature check
  for:
  - evidence-1
  - what
- id: name-src
  source: '0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373'
  file: src/AstraSponsoredTransferAccount.sol
  line: 37
  has: contract AstraSponsoredTransferAccount {
  says: the verified source names the contract AstraSponsoredTransferAccount
  for:
  - name
sources:
- study: eip-8151-impact
  who: Claude (families read, judged from bytecode or placed by measured rules)
  date: 2026-11-19
  by: ai-assisted
  verdict: reported
reviews:
- who: r-262dd9ff, the row's refuter
  date: 2026-12-10
  by: ai-assisted
  verdict: refuted
  note: 'disagree: facts: the card shows Code: verified, but the facts read verified=false and no verified source
    for this address; contract.code should be bytecode (explorer bytecode page) unless verification is shown; what-2
    (minor, not wrong): the code also accepts ETH (empty-calldata receive) and ERC-721/1155 tokens but can never
    send them, so those lock too (the card was edited after this answer)'
- who: reader-51, the reader who settled the row (also its author)
  date: 2026-12-10
  by: ai-assisted
  verdict: confirmed
  rating: INFORMATIONAL
  note: 'kept: Kept, with the reader''s corrections. 0x262dd9ff is EIP-7702 account logic, AstraSponsoredTransferAccount
    (verified on Etherscan, solc 0.8.26), whose sponsoredTransfer sends an account''s tokens only when the EIP-712
    signature recovers to the account itself (lines 170 and 192), with all gas forwarded, no stored key, no execute
    and no ERC-1271: an account that takes it as real code locks its tokens, while a delegation keeps working, so
    PQ-20, INFORMATIONAL. The refuter objected that the header''s ''Code: verified'' was wrong; Etherscan''s getsourcecode
    returns verified source, so the header stands, and the reader corrected the author''s mechanism and question,
    which called the code unverified, and filled contract.name from the verified line 37 after the card check found
    it empty. The refuter''s addition (ETH and NFTs it receives would lock too) is true but not needed for the claim.
    The delegating accounts and the team stay open questions, so it stays a candidate.'
- who: "reader-51"
  date: 2026-12-10
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: sponsoredTransfer requires _recover(...) == address(this) (src/AstraSponsoredTransferAccount.sol:192), its only token path; no execute or ERC-1271; other-key call reverts 0x8baa579f"
  claims: "d124d7ac89b0fbd8321b0e45dd6c2d4894be9a08403b4ef177f96de0a2fc4830"
- who: "skylenet:T-01a27183-48c9-71ae-930e-d03f26315325, Z.ai GLM"
  date: 2026-12-18
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Verified source and node checks agree: the only transfer path recovers to address(this), there is no execute, batch, ERC-7821 or ERC-1271 function, and a foreign-key signature reverts 0x8baa579f."
  claims: "7105631749618afd95c295f93a7f5420e238ebd07b7436533d2f4cab12bd0e99"
- who: "skylenet:T-01a27183-48c9-71ae-930e-d03f26315325, Z.ai GLM"
  date: 2026-12-18
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Verified source and node checks agree: the only transfer path recovers to address(this), there is no execute, batch, ERC-7821 or ERC-1271 function, and a foreign-key signature reverts 0x8baa579f."
  claims: "d124d7ac89b0fbd8321b0e45dd6c2d4894be9a08403b4ef177f96de0a2fc4830"
related: []
---

## What happens

This EIP-7702 account logic sends an account's tokens on a sponsored transfer only when the signature recovers to the account itself. An EIP-7702 delegation keeps working. An account that takes this logic as real code can no longer sign for itself and has no other way to move tokens, so they lock.

## Evidence

- [The code](https://etherscan.io/address/0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373#code) compares the recovered signer with the address it runs at; a valid signature of another key is refused.
- [Its only transfer function](https://etherscan.io/address/0x262dd9ff74fcc5e10ff1d8a4a34cfdb5fd7f3373#code) sends tokens with ERC-20 transfer; it has no execute, batch or ERC-1271 function. This address holds no ETH.

## Reviewer notes

### Mechanism

Code verified on Etherscan as AstraSponsoredTransferAccount (solc 0.8.26); its 3,820 bytes were read from the disassembly. Selector 0xd18d3f05 takes an 11-word transfer struct and a 65-byte signature. It takes a reentrancy lock, requires the struct's account field to equal ADDRESS (0x2c2), lets only a named executor submit when one is set, checks a deadline against TIMESTAMP, that the total equals amount plus fee, and that token, recipient and fee recipient are set. It then hashes the struct (EIP-712, the same digest view 0xcde8ece5 returns), recovers the signer with one STATICCALL to precompile 1 that passes all remaining gas (0x913), and reverts 0x8baa579f unless the signer equals ADDRESS (0x43a-0x457). It checks and bumps the sponsoredTransferNonce, requires the token to have code, checks its balanceOf, and sends amount and fee with ERC-20 transfer (one CALL, value 0, 0xaa8). Other selectors are views and token-receiver hooks; empty calldata is accepted. There is no stored key, no execute and no ERC-1271 function. Under EIP-8151 ecrecover returns nothing for an account with real code, and EIP-3607 stops such an account from sending transactions, so its tokens could not leave.

### Checks

- Header facts: this address alone, at block 26,438,999; 6 addresses run this code.
- Ruled out: erc1271: the code has no isValidSignature selector (0x1626ba7e absent) and never asks another contract; the recovered signer must equal ADDRESS.
- Ruled out: direct-path: no execute (0xb61d27f6), executeBatch (0x34fcd5be) or ERC-7821 execute (0xe9ae5c53) selector; the only CALL is the ERC-20 transfer of 0xd18d3f05, which needs the own-key signature.
- Ruled out: breaks-by-itself: the recovery passes all remaining gas (GAS STATICCALL), so no fixed gas amount fails under EIP-8151; the dossier lists no replay.
- Ruled out: key-state: there is no stored key; the key is the account's own. Off chain, with this code placed at a test key's address, that key's signature passed the check (then reverted on balance) and another key's failed with 0x8baa579f.
- Ruled out: unused-implementation: this address is the logic itself (real code, nonce 1, no ETH); EIP-7702 accounts delegate to logic and get no row of their own. Which accounts delegate here is an open question.
- Ruled out: old card: filed LOW; a change that needs the account to move to real code is a migration notice, INFORMATIONAL.

### Questions

- Which accounts hold an EIP-7702 delegation to this address at block 26,438,999, and what do they hold? Listing them needs logs or a scan; the study's tables count EIP-7702 accounts on this code family, not on this address.
- Which team runs this logic? Its verified contract name is AstraSponsoredTransferAccount, but nothing checked names a team.

### History

- 2026-11-19: reported by study eip-8151-impact.
- 2026-12-10: reviewed again and rewritten from checks that were re-run.
