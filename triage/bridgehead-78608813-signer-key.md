---
id: bridgehead-78608813-signer-key
format: 2
title: BridgeHead releases bridged NFTs on one allowed signer's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the allowed signer's key exits the bridged NFTs; the fix is the key signing them to a new bridge.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x78608813de5852bbec6a07116026b369ebe18c47"
  name: "BridgeHead"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x78608813de5852bbec6a07116026b369ebe18c47#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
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
- id: ecdsa
  source: '0x78608813de5852bbec6a07116026b369ebe18c47'
  file: BridgeHead.sol
  line: 1868
  has: address signer = ECDSA.recover(hash, _signatures[i]);
  says: each signature is recovered with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: allowed
  source: '0x78608813de5852bbec6a07116026b369ebe18c47'
  file: BridgeHead.sol
  line: 1869
  has: require(allowedSigner[signer]
  says: the recovered address must be an allowed signer
  for:
  - what
  - evidence-1
- id: minsig
  call: '0x78608813de5852bbec6a07116026b369ebe18c47'
  fn: minSignatures()(uint256)
  is: '1'
  says: one signature is enough at the block
  for:
  - what
  - justification
- id: setter
  source: '0x78608813de5852bbec6a07116026b369ebe18c47'
  file: BridgeHead.sol
  lines:
  - 1749
  - 1752
  has: onlyBridgeControl
  says: setAllowedSigners sets or clears signers and only the control key may call it
  for:
  - justification
  - notes
- id: control
  call: '0x78608813de5852bbec6a07116026b369ebe18c47'
  fn: bridgeControl()(address)
  is: '0x08101aaddb92c015cc317a9f6f5eba5bff09e3f1'
  says: the control key is this account
  for:
  - notes
- id: pay
  source: '0x78608813de5852bbec6a07116026b369ebe18c47'
  file: BridgeHead.sol
  line: 1938
  has: token.safeTransferFrom(currentOwner, _recipient, _tokenId);
  says: an approved exit transfers the bridged NFT out to the recipient
  for:
  - what
  - evidence-2
- id: dep
  source: '0x78608813de5852bbec6a07116026b369ebe18c47'
  file: BridgeHead.sol
  line: 1839
  has: IERC721(_tokenAddress).safeTransferFrom(msg.sender, bridgeData.getAddress("tokenHolder"), _tokenId, abi.encode(_otherCha
  says: deposits hold the bridged NFT with the bridge's token holder
  for:
  - whose
sources:
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge head holds bridged NFTs and releases one on an exit message approved by a single allowed signer's ECDSA signature. Forging that key exits whatever the bridge holds.

## Evidence

- [processExitData](https://etherscan.io/address/0x78608813de5852bbec6a07116026b369ebe18c47#code) needs minSignatures, one, recovered with ECDSA and marked in allowedSigner.
- An approved exit [transfers](https://etherscan.io/address/0x78608813de5852bbec6a07116026b369ebe18c47#code) the NFT out to the recipient.
- [deposit](https://etherscan.io/address/0x78608813de5852bbec6a07116026b369ebe18c47#code) holds the bridged NFT with the bridge's token holder.

## Reviewer notes

### Mechanism

processExitData (BridgeHead.sol 1852-1878) needs at least minSignatures, one, signatures, recovers each with ECDSA.recover and requires allowedSigner[signer] in ascending order, then runs the payload against itself — exitERC721 (1890-) transfers the NFT from its current owner to the recipient (1938), and the ERC-1155 exits do the same for batches. deposit (1839) holds the bridged NFT with the bridge's token holder, so the exits pay users' deposits out. setAllowedSigners is restricted to the bridge's control key. At block 26,600,000 the bridge holds about $0 and has seen two calls in 90 days. The code is immutable: no proxy, no upgrade selector. The held NFTs' only exit is signer-approved messages, so the fix is a new deployment the allowed signer signs the funds to. Rated MEDIUM (exposure rubric, step 3): a new deployment, the allowed signer's holder acting.

### Checks

- eth_getCode at block 26,600,000: 18,952 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() and admin() at block 26,600,000: no answer
- Sourcify/Blockscout for 0x78608813de5852bbec6a07116026b369ebe18c47: verified, name BridgeHead
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- The bridge holds about $0 at block 26,600,000; NFTs deposited later are exposed the same way.
- The control key replaces the allowed signers by a direct call; that installs another ECDSA key and does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
