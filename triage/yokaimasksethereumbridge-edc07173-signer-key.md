---
id: yokaimasksethereumbridge-edc07173-signer-key
format: 2
title: Yokai Masks bridge releases locked masks on one signer's ECDSA signature
status: candidate
severity: MEDIUM
justification: One forged signer key releases the masks users locked here; no upgrade, so a new bridge is the fix.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xedc07173f02d59695d8c154a39f35e5f7392de86"
  name: "YokaiMasksEthereumBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xedc07173f02d59695d8c154a39f35e5f7392de86#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x1bf939215e8722c7cb5b3adb4dfff8c8f0a59ebd"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Deploy a bridge that checks post-quantum signatures and stop locking masks in this one.
evidence_level: source
checks:
- id: recover
  source: '0xedc07173f02d59695d8c154a39f35e5f7392de86'
  file: contracts/YokaiEthereumBridge.sol
  line: 113
  has: return ecrecover(message, v, r, s);
  says: the signature is recovered with ecrecover
  for:
  - what
  - evidence-1
  - justification
- id: match
  source: '0xedc07173f02d59695d8c154a39f35e5f7392de86'
  file: contracts/YokaiEthereumBridge.sol
  line: 78
  has: require(recoverSigner(message, _signature) == signerAddress, 'Wrong signature');
  says: claimMask requires the stored signer
  for:
  - what
  - evidence-1
- id: release
  source: '0xedc07173f02d59695d8c154a39f35e5f7392de86'
  file: contracts/YokaiEthereumBridge.sol
  line: 87
  has: IYokaiMasks(yokaiMasksContract).safeTransferFrom(address(this), msg.sender, _mintIndex);
  says: a signed claim sends the locked mask to the caller
  for:
  - what
  - evidence-2
  - justification
- id: lock
  source: '0xedc07173f02d59695d8c154a39f35e5f7392de86'
  file: contracts/YokaiEthereumBridge.sol
  line: 65
  has: IYokaiMasks(yokaiMasksContract).safeTransferFrom(msg.sender, address(this), _mintIndex);
  says: users lock their masks here to bridge them
  for:
  - whose
  - evidence-2
- id: held
  call: '0xff4245b8fd43f75476608a94768ebb29bb678c2c'
  fn: balanceOf(address)(uint256)
  args:
  - '0xedc07173f02d59695d8c154a39f35e5f7392de86'
  is: 0
  says: the bridge holds no Yokai mask
  for:
  - what
  - notes
- id: setter
  source: '0xedc07173f02d59695d8c154a39f35e5f7392de86'
  file: contracts/YokaiEthereumBridge.sol
  line: 142
  has: function setSigner(address payable _signerAddress) external onlyOwner {
  says: the owner replaces the signer, with another ECDSA key
  for:
  - evidence-3
  - notes
- id: noupgrade
  source: '0xedc07173f02d59695d8c154a39f35e5f7392de86'
  file: contracts/YokaiEthereumBridge.sol
  line: 15
  has: contract YokaiMasksEthereumBridge is IERC721Receiver, Ownable {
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

Users lock Yokai Masks NFTs here to bridge them, and claimMask sends a locked mask to its caller when one stored signer signs the caller, mask and nonce with ECDSA. A quantum attacker who derives the signer key can sign claims for every locked mask. It holds none today.

## Evidence

- [claimMask](https://etherscan.io/address/0xedc07173f02d59695d8c154a39f35e5f7392de86#code) recovers the signature with ecrecover and requires the stored signer.
- It then [sends the locked mask](https://etherscan.io/address/0xedc07173f02d59695d8c154a39f35e5f7392de86#code) to the caller; sendMaskToBridge locks users' masks here.
- The [bridge](https://etherscan.io/address/0xedc07173f02d59695d8c154a39f35e5f7392de86#code) has no upgrade; setSigner installs only another ECDSA key.

## Reviewer notes

### Mechanism

claimMask (YokaiEthereumBridge.sol) hashes caller, mask index and nonce, requires recoverSigner (ecrecover, line 113) to equal signerAddress (78) and an unused nonce, then transfers the mask from the bridge to the caller (87) when the bridge holds it. sendMaskToBridge (65) locks users' masks. setSigner (142) is onlyOwner; there is no upgrade. It holds no mask at the block, so the path is live with nothing to take today. Rated MEDIUM (exposure rubric, step 3): no upgrade; the fix is a new bridge.

### Checks

- eth_getCode at block 26,600,000: 3,358 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x1bf939215e8722c7cb5b3adb4dfff8c8f0a59ebd
- Sourcify/Blockscout for 0xedc07173f02d59695d8c154a39f35e5f7392de86: verified, name YokaiMasksEthereumBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
