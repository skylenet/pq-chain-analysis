---
id: mintybridge-a4cd3fad-signer-key
format: 2
title: MINTYBRIDGE pays out the tokens it holds on one signer's ECDSA signature
status: candidate
severity: MEDIUM
justification: One forged signer key pays out the bridge's tokens; the owner can withdraw them, and only a new contract fixes it.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xa4cd3fad3972c1871c3a0c3261164dda77186979"
  name: "MINTYBRIDGE"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xa4cd3fad3972c1871c3a0c3261164dda77186979#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x40fc5ca16ef50951149a5eeeee08ba372b8142cd"
value:
  usd: 566
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Withdraw the bridge's tokens with the owner key and move to a bridge that checks post-quantum signatures.
evidence_level: source
checks:
- id: ecdsa
  source: '0xa4cd3fad3972c1871c3a0c3261164dda77186979'
  file: MINTYBRIDGE.sol
  line: 466
  has: require(isSigner(ecrecover(toEthSignedMessageHash(hash), sig.v, sig.r, sig.s)), "Incorrect Signer");
  says: a payout needs an ECDSA signature recovering to a stored signer
  for:
  - what
  - evidence-1
  - justification
- id: addsigner
  source: '0xa4cd3fad3972c1871c3a0c3261164dda77186979'
  file: MINTYBRIDGE.sol
  lines:
  - 283
  - 285
  has: function addSigner(address account) public onlySigner {
  says: a current signer can add another signer
  for:
  - evidence-3
  - notes
- id: signer
  call: '0xa4cd3fad3972c1871c3a0c3261164dda77186979'
  fn: isSigner(address)(bool)
  args:
  - '0x40fc5ca16ef50951149a5eeeee08ba372b8142cd'
  is: 'true'
  says: 0x40fc...42cd holds the signer role at the block
  for:
  - what
  - evidence-1
- id: owner
  call: '0xa4cd3fad3972c1871c3a0c3261164dda77186979'
  fn: owner()(address)
  is: '0x40fc5ca16ef50951149a5eeeee08ba372b8142cd'
  says: the signer is also the owner
  for:
  - notes
- id: usdc
  call: '0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48'
  fn: balanceOf(address)(uint256)
  args:
  - '0xa4cd3fad3972c1871c3a0c3261164dda77186979'
  is: '0'
  says: the bridge holds no USDC to pay out
  for:
  - notes
- id: pay
  source: '0xa4cd3fad3972c1871c3a0c3261164dda77186979'
  file: MINTYBRIDGE.sol
  line: 443
  has: if (IERC20(pairs[last]).transfer(_user, amount)) {
  says: a signed payout sends the contract's tokens to the user named in the signed message
  for:
  - what
  - evidence-2
  - justification
- id: swapin
  source: '0xa4cd3fad3972c1871c3a0c3261164dda77186979'
  file: MINTYBRIDGE.sol
  line: 394
  has: if (sourceToken.transferFrom(msg.sender, address(this), value)) {
  says: users' tokens enter the contract when they bridge out
  for:
  - whose
  - evidence-2
- id: ownerwd
  source: '0xa4cd3fad3972c1871c3a0c3261164dda77186979'
  file: MINTYBRIDGE.sol
  line: 418
  has: function sendToken(IERC20 token, address to, uint256 amount) external onlyOwner {
  says: the owner can send any token the contract holds
  for:
  - evidence-3
  - justification
  - action
sources:
- who: "parithosh:01a257ba-645f"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This bridge pays bridged transfers out of the tokens it holds when a holder of its signer role signs the payout with ECDSA; the signed message names the user and amount. A quantum attacker who derives a signer key can sign payouts of everything it holds to itself.

## Evidence

- [payWithPermit](https://etherscan.io/address/0xa4cd3fad3972c1871c3a0c3261164dda77186979#code) recovers the payout signature with ecrecover and requires a holder of the signer role.
- It then [pays the user named in the message](https://etherscan.io/address/0xa4cd3fad3972c1871c3a0c3261164dda77186979#code) from the contract's tokens, which users' bridge-outs fill.
- Signers add signers, and the [contract](https://etherscan.io/address/0xa4cd3fad3972c1871c3a0c3261164dda77186979#code) has no upgrade; the owner can withdraw any token.

## Reviewer notes

### Mechanism

payWithPermit (MINTYBRIDGE.sol 449-479) hashes the payout, refuses a hash used before, recovers the signature with ecrecover (466) and requires isSigner; a relayer other than the user must also be a signer. _payToAddress (433-447) sends the stable token, USDC, to the user or swaps it through the router. swap takes users' tokens in (394). The signer, 0x40fc...42cd, is also the owner; addSigner is onlySigner. It holds no USDC at the block, so a forged payout of the stable token fails until USDC arrives; the owner's sendToken (418) moves anything without a signature, and there is no upgrade. Rated MEDIUM (exposure rubric, step 3): the fix is the owner moving funds out and a new contract.

### Checks

- eth_getCode at block 26,600,000: 8,172 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x40fc5ca16ef50951149a5eeeee08ba372b8142cd
- Sourcify/Blockscout for 0xa4cd3fad3972c1871c3a0c3261164dda77186979: verified, name MINTYBRIDGE
- value at block 26,600,000: 0.38 ETH + 0 priced tokens = $566
- Checks taken over from the migration notice on the same address, re-read at block 26,600,000.
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
