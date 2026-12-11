---
id: bridge-a9870610-tss-key
format: 2
title: Bridge pays redeems on its stored TSS key's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the TSS key drains the pool or mints; the fix is the TSS key signing the funds to a new bridge.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xa98706106f7710d743186031be2245f33acea106"
  name: "Bridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xa98706106f7710d743186031be2245f33acea106#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 82
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Move users to a new bridge that checks post-quantum signatures.
evidence_level: source
checks:
- id: recover
  source: '0xa98706106f7710d743186031be2245f33acea106'
  file: Bridge.sol
  line: 1356
  has: address signer = messageHash.recover(signature);
  says: redeem recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: match
  source: '0xa98706106f7710d743186031be2245f33acea106'
  file: Bridge.sol
  line: 1357
  has: 'require(signer == tss, "redeem: Wrong signature");'
  says: the recovered address must be the signer it keeps in storage
  for:
  - what
  - evidence-1
- id: setter
  source: '0xa98706106f7710d743186031be2245f33acea106'
  file: Bridge.sol
  line: 1474
  has: function setTss
  says: setTss changes the signer
  for:
  - justification
  - notes
- id: signer
  call: '0xa98706106f7710d743186031be2245f33acea106'
  fn: tss()(address)
  is: '0x0ab98fa0c13032a5feb1f7291c7a181d65c33e3a'
  says: The signer it keeps in storage is 0x0ab98fa0c13032a5feb1f7291c7a181d65c33e3a at the block
  for:
  - what
  - notes
- id: signer-code
  code: '0x0ab98fa0c13032a5feb1f7291c7a181d65c33e3a'
  is: empty
  says: 'the signer''s account has no code: an ECDSA key controls it'
  for:
  - notes
- id: pay-tr
  source: '0xa98706106f7710d743186031be2245f33acea106'
  file: Bridge.sol
  line: 1374
  has: IERC20(token).safeTransfer(to, amount);
  says: a redeem transfers the pool's tokens to the named recipient
  for:
  - what
  - evidence-2
- id: pay-mint
  source: '0xa98706106f7710d743186031be2245f33acea106'
  file: Bridge.sol
  line: 1371
  has: IToken(token).mint(to, amount);
  says: for wrapped tokens the bridge owns, a redeem mints instead
  for:
  - what
  - evidence-2
- id: dep
  source: '0xa98706106f7710d743186031be2245f33acea106'
  file: Bridge.sol
  line: 1385
  has: IERC20(token).safeTransferFrom(_msgSender(), address(this), amount);
  says: unwrap pulls the user's own tokens into the bridge
  for:
  - whose
  - what
sources:
- who: "skylenet:T-01a261e8-8d20-7160-bd8c-beb54c5406ad"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge holds users' deposits, $110 at the block. redeem pays any address, or mints the wrapped token, once the stored TSS key signs the redeem voucher with ECDSA. Forging the TSS key drains the pool or mints unbacked tokens.

## Evidence

- [redeem](https://etherscan.io/address/0xa98706106f7710d743186031be2245f33acea106#code) recovers the voucher signature with ECDSA and requires the stored TSS key.
- A redeem [transfers](https://etherscan.io/address/0xa98706106f7710d743186031be2245f33acea106#code) the pool's tokens to the named recipient, or mints the wrapped token the bridge owns.
- [unwrap](https://etherscan.io/address/0xa98706106f7710d743186031be2245f33acea106#code) pulls the user's own tokens in.

## Reviewer notes

### Mechanism

unwrap (Bridge.sol 1380-1395) pulls the user's tokens into the bridge (1385), burning the ones it owns. redeem (1343-1378) needs a redeemable token, an unused nonce and its delay passed; on the first redeem per nonce it recovers the voucher signature with ECDSA (1356) and requires the stored tss key (1357); the second redeem reuses the recorded params. It then transfers the pool's tokens to the named recipient (1374) or mints the wrapped token (1371). setTss (1474-1490) is callable by the administrator or, once allowKeyGen is set, by anyone with the current TSS key's signature over the rotation, so it only installs other ECDSA keys. At block 26,600,000 the bridge holds $110 of priced tokens, users' deposits. The code is immutable: no proxy, no upgrade selector. The pool's only exit is TSS-signed redeems, so the fix is a new deployment the TSS key signs the funds to. Rated MEDIUM (exposure rubric, step 3): a new deployment, the TSS key's holder acting.

### Checks

- eth_getCode at block 26,600,000: 16,028 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() and admin() at block 26,600,000: no answer
- Sourcify/Blockscout for 0xa98706106f7710d743186031be2245f33acea106: verified, name Bridge
- value at block 26,600,000: 0.00 ETH + 1 priced token = $82
- Holds $110 of priced tokens at block 26,600,000; the deposits unwrap pulls in are the exposure.
- setTss installs other ECDSA keys; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
