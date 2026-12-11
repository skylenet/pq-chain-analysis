---
id: wchainbridge-db5f8ab7-signer-signatures
format: 2
title: WChain bridge mints wrapped WCO on three of four signers' ECDSA keys
status: candidate
severity: MEDIUM
justification: Three forged signer keys mint unbacked wrapped WCO; no upgrade, so a new bridge holders move to is the fix.
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d"
  name: "WChainBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xaa2def7cc11187e7673f592ff6057cc5f71dbbb1"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Deploy a bridge that checks post-quantum signer signatures and move the wrapped token's minting to it.
evidence_level: source
checks:
- id: recover
  source: '0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d'
  file: contracts/Bridge.sol
  line: 92
  has: address signer = ecrecover(prefixedHashMessage, _v[i], _r[i], _s[i]);
  says: each signature is recovered with ecrecover
  for:
  - what
  - evidence-1
  - justification
- id: member
  source: '0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d'
  file: contracts/Bridge.sol
  line: 93
  has: if (_signers.contains(signer)) {
  says: a recovered address counts only if it is a stored signer
  for:
  - what
  - evidence-1
- id: quorum
  source: '0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d'
  file: contracts/Bridge.sol
  line: 196
  has: if (valid_count > (_signers.length() * 2) / 3) {
  says: mint needs more than two thirds of the signers
  for:
  - what
  - evidence-1
- id: signers
  call: '0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d'
  fn: getSigners()(address[])
  is:
  - '0xbc5c89e8256dfbe6ecd0d9570108e7524d887d05'
  - '0x62f03d2d06bfa309e2e454dd630f4adc002cfe01'
  - '0x5beb3bf56bdb1ca016da574ee3128ee98aa8e857'
  - '0xde9ef175939c982ee35f882f04f92fb44b9ddac2'
  says: the bridge has four signers, so three must sign
  for:
  - what
  - evidence-1
- id: mint
  source: '0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d'
  file: contracts/Bridge.sol
  line: 201
  has: wco_token.mint(msg.sender, _amount);
  says: a signed mint mints wrapped WCO to the caller
  for:
  - what
  - evidence-2
  - justification
- id: mintok
  call: '0xc79574dff58e51d012da4bd2fb9e4b0806f6b374'
  fn: mint(address,uint256)()
  args:
  - '0x000000000000000000000000000000000000dEaD'
  - 1
  from: '0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d'
  is: ''
  says: the wrapped WCO token lets this bridge mint at the block
  for:
  - what
  - evidence-2
- id: burn
  source: '0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d'
  file: contracts/Bridge.sol
  line: 181
  has: wco_token.burn(msg.sender, _amount);
  says: holders burn wrapped WCO here to bridge back
  for:
  - whose
  - evidence-2
- id: setter
  source: '0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d'
  file: contracts/Bridge.sol
  line: 151
  has: function addSigner(address _new_signer) external onlyOwner {
  says: the owner adds signers, which are ECDSA keys
  for:
  - evidence-3
  - notes
- id: noupgrade
  source: '0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d'
  file: contracts/Bridge.sol
  line: 13
  has: contract WChainBridge is Ownable2Step {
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

This bridge mints wrapped WCO to a caller when more than two thirds of its signers, three of four, sign the mint with ECDSA; holders burn it here to bridge back. A quantum attacker who derives three signer keys can mint any amount of wrapped WCO to itself and bridge it back.

## Evidence

- [getValidSignerCount](https://etherscan.io/address/0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d#code) recovers each signature with ecrecover and counts stored signers; mint needs three of the four.
- [mint](https://etherscan.io/address/0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d#code) then mints the signed amount of wrapped WCO to the caller; the token lets this bridge mint.
- The [bridge](https://etherscan.io/address/0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d#code) has no upgrade; the owner can only add or remove ECDSA signers.

## Reviewer notes

### Mechanism

mint (Bridge.sol 187-205) requires more than (2n/3) signatures, the next nonce for the caller, then getValidSignerCount (88-): each (v,r,s) recovered with ecrecover (92), counted once if a stored signer (93); with more than 2n/3 valid (196) it mints wco_token to msg.sender (201). burn (167-185) needs the same quorum and burns. Four signers are stored, so three are needed; the wrapped token accepts mint from the bridge. addSigner and removeSigner (151-160) are onlyOwner; the contract inherits only Ownable2Step. Rated MEDIUM (exposure rubric, step 3): no upgrade; the fix is a new bridge.

### Checks

- eth_getCode at block 26,600,000: 13,448 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0xaa2def7cc11187e7673f592ff6057cc5f71dbbb1
- Sourcify/Blockscout for 0xdb5f8ab72a9dd68cbc19da1fca783052e50fa53d: verified, name WChainBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
