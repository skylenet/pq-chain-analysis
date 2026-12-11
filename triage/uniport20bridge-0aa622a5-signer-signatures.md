---
id: uniport20bridge-0aa622a5-signer-signatures
format: 2
title: UNIPORT20 bridge mints its tokens on two signers' ECDSA signatures
status: candidate
severity: MEDIUM
justification: Two forged signer keys mint unbacked bridged tokens; no upgrade, so a new bridge holders move to is the fix.
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x0aa622a534fe7ea17b59193777c16fe219853aa0"
  name: "UNIPORT20Bridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x0aa622a534fe7ea17b59193777c16fe219853aa0#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x5495dfc1ac430c296471bb3ec080d13d97abda52"
value:
  usd: 16
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Deploy a bridge that checks post-quantum signer signatures and move holders of its tokens to it.
evidence_level: source
checks:
- id: recover
  source: '0x0aa622a534fe7ea17b59193777c16fe219853aa0'
  file: UNIPORT20Bridge.sol
  line: 869
  has: address signer = ecrecover(digest, v, r, s);
  says: each mint signature is recovered with ecrecover
  for:
  - what
  - evidence-1
  - justification
- id: member
  source: '0x0aa622a534fe7ea17b59193777c16fe219853aa0'
  file: UNIPORT20Bridge.sol
  line: 870
  has: require(isSigner(signer), "invalid signer");
  says: the recovered address must be a stored signer
  for:
  - what
  - evidence-1
- id: threshold
  call: '0x0aa622a534fe7ea17b59193777c16fe219853aa0'
  fn: threshold()(uint256)
  is: 2
  says: two signer signatures are required
  for:
  - what
  - evidence-1
- id: mint
  source: '0x0aa622a534fe7ea17b59193777c16fe219853aa0'
  file: UNIPORT20Bridge.sol
  line: 881
  has: UNIPORT20(token).mint(to, amount);
  says: a signed mint mints the token to the recipient
  for:
  - what
  - evidence-2
  - justification
- id: burn
  source: '0x0aa622a534fe7ea17b59193777c16fe219853aa0'
  file: UNIPORT20Bridge.sol
  line: 910
  has: UNIPORT20(token).burn(amount);
  says: holders burn the tokens here to bridge them back
  for:
  - whose
  - evidence-2
- id: setter
  source: '0x0aa622a534fe7ea17b59193777c16fe219853aa0'
  file: UNIPORT20Bridge.sol
  line: 957
  has: function addSigner(address account) external onlyOwner {
  says: the owner adds signers, which are ECDSA keys
  for:
  - evidence-3
  - notes
- id: noupgrade
  source: '0x0aa622a534fe7ea17b59193777c16fe219853aa0'
  file: UNIPORT20Bridge.sol
  line: 718
  has: contract UNIPORT20Bridge is Ownable, ReentrancyGuard {
  says: the bridge inherits no upgrade mechanism
  for:
  - evidence-3
  - justification
sources:
- who: "parithosh:01a257ba-645f"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This bridge mints its UNIPORT20 tokens to a recipient when two stored signers sign the mint with ECDSA; anyone may submit it, and holders burn the tokens here to bridge back. A quantum attacker who derives two signer keys can mint any amount of its tokens to itself.

## Evidence

- [mint](https://etherscan.io/address/0x0aa622a534fe7ea17b59193777c16fe219853aa0#code) recovers each signature with ecrecover and requires two distinct stored signers.
- It then [mints the token](https://etherscan.io/address/0x0aa622a534fe7ea17b59193777c16fe219853aa0#code) to the signed recipient; burn takes holders' tokens back out.
- The [bridge](https://etherscan.io/address/0x0aa622a534fe7ea17b59193777c16fe219853aa0#code) has no upgrade; the owner can only add, remove or count ECDSA signers.

## Reviewer notes

### Mechanism

mint (UNIPORT20Bridge.sol 839-884, any caller) builds the digest of token, recipient, amount, source chain and txid, refuses a used digest, then for threshold (2) signatures recovers each with ecrecover (869), requires isSigner (870) and no duplicate, and mints the token to the recipient (881). burn (899-) burns holders' tokens. addSigner, removeSigner and setThreshold are onlyOwner; the contract inherits Ownable and ReentrancyGuard, with no upgrade. Rated MEDIUM (exposure rubric, step 3): no upgrade; the fix is a new bridge.

### Checks

- eth_getCode at block 26,600,000: 15,658 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x5495dfc1ac430c296471bb3ec080d13d97abda52
- Sourcify/Blockscout for 0x0aa622a534fe7ea17b59193777c16fe219853aa0: verified, name UNIPORT20Bridge
- value at block 26,600,000: 0.01 ETH + 0 priced tokens = $16
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
