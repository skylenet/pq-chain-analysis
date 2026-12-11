---
id: bridge-10248cd8-owner-key
format: 2
title: Bridge pays deposits out on its owner key's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the owner key drains the deposits; the fix is the key signing them to a new deployment.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x10248cd8ced4341af27695f7d5fc7b66371a43f6"
  name: "Bridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x10248cd8ced4341af27695f7d5fc7b66371a43f6#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x012116f5156da0adc1b677d6bd4563e041627ba0"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Move users to a new bridge that checks post-quantum signatures.
evidence_level: source
checks:
- id: release
  source: '0x10248cd8ced4341af27695f7d5fc7b66371a43f6'
  file: contracts/Bridge.sol
  lines:
  - 64
  - 68
  has: require(signedByOwner(hash, signature), "invalid signature");
  says: release requires the owner's signature before it transfers the tokens
  for:
  - what
  - evidence-2
- id: recover
  source: '0x10248cd8ced4341af27695f7d5fc7b66371a43f6'
  file: contracts/Bridge.sol
  line: 76
  has: return hash.recover(signature) == owner();
  says: the signature is recovered with ECDSA and compared with the stored owner
  for:
  - what
  - evidence-1
  - justification
- id: transfer
  source: '0x10248cd8ced4341af27695f7d5fc7b66371a43f6'
  file: '@openzeppelin/contracts/access/Ownable.sol'
  lines:
  - 63
  - 67
  has: function transferOwnership(address newOwner) public virtual onlyOwner {
  says: the owner can install a new owner by a direct call
  for:
  - what
  - evidence-2
- id: owner
  call: '0x10248cd8ced4341af27695f7d5fc7b66371a43f6'
  fn: owner()(address)
  is: '0x012116f5156da0adc1b677d6bd4563e041627ba0'
  says: the owner whose key signs releases
  for:
  - what
  - notes
- id: owner-eoa
  code: '0x012116f5156da0adc1b677d6bd4563e041627ba0'
  is: empty
  says: the owner has no code at the block
  for:
  - notes
- id: dep
  source: '0x10248cd8ced4341af27695f7d5fc7b66371a43f6'
  file: Bridge.sol
  line: 68
  has: token.transfer(to, amount);
  says: a signed release pays the tokens out to the named recipient
  for:
  - what
  - evidence-2
sources:
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge pays deposited tokens or ETH out only against its owner's ECDSA signature, which the caller supplies. It holds nothing now. Forging the owner key drains whatever is deposited.

## Evidence

- [release](https://etherscan.io/address/0x10248cd8ced4341af27695f7d5fc7b66371a43f6#code) marks the foreign deposit id used and pays out on signedByOwner.
- [signedByOwner](https://etherscan.io/address/0x10248cd8ced4341af27695f7d5fc7b66371a43f6#code) recovers the signature and compares it with owner() only.
- [releaseWETH](https://etherscan.io/address/0x10248cd8ced4341af27695f7d5fc7b66371a43f6#code) unwraps and sends ETH the same way.

## Reviewer notes

### Mechanism

release (Bridge.sol 55-69) marks the foreign transaction id used, hashes token, caller, amount, id and the bridge, and requires signedByOwner (71-77), which compares hash.recover(signature) with owner(); then it pays the tokens to the named recipient (68). releaseWETH (43-53) unwraps and sends ETH the same way (51). transferOwnership installs another ECDSA key. At block 26,600,000 the bridge holds nothing and has seen almost no calls. The code is immutable: no proxy, no upgrade selector. The pool's only exit is owner-signed releases, so the fix is a new deployment the owner key signs the funds to. Rated MEDIUM (exposure rubric, step 3): a new deployment, the owner key's holder acting.

### Checks

- eth_getCode at block 26,600,000: 5,039 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x012116f5156da0adc1b677d6bd4563e041627ba0
- Sourcify/Blockscout for 0x10248cd8ced4341af27695f7d5fc7b66371a43f6: verified, name Bridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- The bridge holds about $0 at block 26,600,000; tokens deposited later are exposed the same way.
- transferOwnership installs another ECDSA key; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
