---
id: pstocksbridge-da964c45-validator-signatures
format: 2
title: PStocks bridge mints its token on one validator's ECDSA signature
status: candidate
severity: MEDIUM
justification: One forged validator key mints unbacked PSTOCKS on Ethereum; no upgrade, so a new bridge holders move to is the fix.
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xda964c450c94b2920d0e0321d77056ef36f9667e"
  name: "PStocksBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xda964c450c94b2920d0e0321d77056ef36f9667e#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x315f93b9037ccfbbc5f35d92e930f6560713e9df"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Pause the bridge and deploy one that checks post-quantum validator signatures.
evidence_level: source
checks:
- id: recover
  source: '0xda964c450c94b2920d0e0321d77056ef36f9667e'
  file: src/PStocksBridge.sol
  line: 168
  has: address signer = ECDSA.recover(digest, sigs[i]);
  says: each signature is recovered with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: member
  source: '0xda964c450c94b2920d0e0321d77056ef36f9667e'
  file: src/PStocksBridge.sol
  line: 170
  has: if (signer <= last || !isValidator[signer]) revert BadSignatures();
  says: the recovered address must be a stored validator, in ascending order
  for:
  - what
  - evidence-1
- id: threshold
  call: '0xda964c450c94b2920d0e0321d77056ef36f9667e'
  fn: threshold()(uint256)
  is: 1
  says: one validator signature is enough
  for:
  - what
  - evidence-1
- id: remote
  call: '0xda964c450c94b2920d0e0321d77056ef36f9667e'
  fn: isHomeChain()(bool)
  is: 'false'
  says: Ethereum is a remote chain for this bridge, where it mints
  for:
  - what
  - evidence-2
- id: mint
  source: '0xda964c450c94b2920d0e0321d77056ef36f9667e'
  file: src/PStocksBridge.sol
  line: 149
  has: else IBridgedToken(address(token)).mint(to, amount);
  says: on a remote chain a signed transfer mints the token to the recipient
  for:
  - what
  - evidence-2
  - justification
- id: burnout
  source: '0xda964c450c94b2920d0e0321d77056ef36f9667e'
  file: src/PStocksBridge.sol
  line: 132
  has: if (!isHomeChain()) IBridgedToken(address(token)).burn(amount);
  says: holders burn the token here to bridge it out
  for:
  - whose
  - evidence-2
- id: paused
  call: '0xda964c450c94b2920d0e0321d77056ef36f9667e'
  fn: paused()(bool)
  is: 'false'
  says: the bridge is not paused
  for:
  - notes
- id: setter
  source: '0xda964c450c94b2920d0e0321d77056ef36f9667e'
  file: src/PStocksBridge.sol
  line: 92
  has: function setValidator(address v, bool enabled) external onlyOwner {
  says: the owner sets validators, which are ECDSA keys
  for:
  - evidence-3
  - notes
- id: noupgrade
  source: '0xda964c450c94b2920d0e0321d77056ef36f9667e'
  file: src/PStocksBridge.sol
  line: 40
  has: contract PStocksBridge is Ownable2Step, Pausable, ReentrancyGuard, EIP712 {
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

On Ethereum this bridge mints PSTOCKS to a recipient when its validators sign the transfer with ECDSA; one signature is enough today, and holders burn the token to bridge out. A quantum attacker who derives the validator key can mint any amount to itself and bridge it out against the other chains.

## Evidence

- [_checkSignatures](https://etherscan.io/address/0xda964c450c94b2920d0e0321d77056ef36f9667e#code) recovers each signature with ECDSA; one stored validator meets the threshold.
- [bridgeIn](https://etherscan.io/address/0xda964c450c94b2920d0e0321d77056ef36f9667e#code) then mints the signed amount to the recipient, since Ethereum is not the token's home chain.
- The [bridge](https://etherscan.io/address/0xda964c450c94b2920d0e0321d77056ef36f9667e#code) has no upgrade; the owner can only set other ECDSA validators or pause it.

## Reviewer notes

### Mechanism

bridgeIn (PStocksBridge.sol 138-151, any caller, whenNotPaused) marks the source nonce processed, builds the EIP-712 transfer digest and calls _checkSignatures (163-175): at least threshold (1) signatures, each recovered with OpenZeppelin ECDSA (168) and a stored validator in ascending order (170). isHomeChain() is false here, so it mints the bridged token to the recipient (149). bridgeOut (127-132) takes and burns holders' tokens. setValidator (92) and setThreshold are onlyOwner; the contract inherits Ownable2Step, Pausable, ReentrancyGuard and EIP712, with no upgrade. Rated MEDIUM (exposure rubric, step 3): no upgrade; the fix is a new deployment holders move to.

### Checks

- eth_getCode at block 26,600,000: 5,925 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x315f93b9037ccfbbc5f35d92e930f6560713e9df
- Sourcify/Blockscout for 0xda964c450c94b2920d0e0321d77056ef36f9667e: verified, name PStocksBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
