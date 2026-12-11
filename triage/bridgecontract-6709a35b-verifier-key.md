---
id: bridgecontract-6709a35b-verifier-key
format: 2
title: BridgeContract pays ETH deposits on its verifiers' ECDSA signatures
status: candidate
severity: MEDIUM
justification: Forging a verifier key drains the ETH deposits; the fix is the keys signing them to a new bridge.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x6709a35b20211479849f70e19bc248481a448fa5"
  name: "BridgeContract"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x6709a35b20211479849f70e19bc248481a448fa5#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x2680be10cd4b6f17948f581af732cd907bc111fa"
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
- id: recover
  source: '0x6709a35b20211479849f70e19bc248481a448fa5'
  file: BridgeContractETH.sol
  line: 829
  has: address signer = ECDSA.recover(hash, signature);
  says: withdrawEth recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: match
  source: '0x6709a35b20211479849f70e19bc248481a448fa5'
  file: BridgeContractETH.sol
  line: 832
  has: require(isVerifier[signer], 'Invalid signature');
  says: the recovered address must be an address on the signer list it keeps
  for:
  - what
  - evidence-1
- id: setter
  source: '0x6709a35b20211479849f70e19bc248481a448fa5'
  file: BridgeContractETH.sol
  line: 755
  has: function addVerifier
  says: addVerifier changes who may sign
  for:
  - justification
  - notes
- id: eth-payout
  source: '0x6709a35b20211479849f70e19bc248481a448fa5'
  file: BridgeContractETH.sol
  line: 836
  has: recipient.transfer(amount);
  says: A withdrawal admitted by signature ends by paying the amount in ETH held by the bridge
  for:
  - what
  - evidence-2
- id: no-inventory
  call: '0xca11bde05977b3631167028862be2a173976ca11'
  fn: getEthBalance(address)(uint256)
  args:
  - '0x6709a35b20211479849f70e19bc248481a448fa5'
  is: 0
  says: The bridge holds 0 ETH at the block, so any positive withdrawal reverts at the transfer
  for:
  - notes
- id: swap-open
  source: '0x6709a35b20211479849f70e19bc248481a448fa5'
  file: BridgeContractETH.sol
  lines:
  - 807
  - 808
  has: function swapEth(address recipient) external payable nonReentrant whenNotPaused {
  says: swapEth is public, has no owner gate and no cap, and takes ETH from any caller into the bridge
  for:
  - whose
  - what
sources:
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge holds ETH deposits and pays withdrawals on a stored verifier (line 832)'s ECDSA signature. It holds none now; anyone can deposit ETH to refill it. Forging a verifier key drains whatever is deposited.

## Evidence

- [withdrawEth](https://etherscan.io/address/0x6709a35b20211479849f70e19bc248481a448fa5#code) recovers the signature with ECDSA and requires a stored verifier (line 832).
- A valid withdrawal [transfers](https://etherscan.io/address/0x6709a35b20211479849f70e19bc248481a448fa5#code) the ETH to the recipient.
- [swapEth](https://etherscan.io/address/0x6709a35b20211479849f70e19bc248481a448fa5#code) is open to anyone refilling the pool.

## Reviewer notes

### Mechanism

swapEth (BridgeContract.sol 807) is open to anyone and pulls ETH into the bridge. withdrawEth (816-835) recovers the withdrawal signature with ECDSA (829) and requires a stored verifier (line 832) (831), then transfers the ETH out (835). addVerifier (755) replaces keys. At block 26,600,000 the bridge holds no ETH, so every payout reverts at the transfer. The code is immutable: no proxy, no upgrade selector. The pool's only exit is verifier-approved withdrawals, so the fix is a new deployment the verifiers sign the funds to. Rated MEDIUM (exposure rubric, step 3): a new deployment, the verifiers acting.

### Checks

- eth_getCode at block 26,600,000: 15,665 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x2680be10cd4b6f17948f581af732cd907bc111fa
- Sourcify/Blockscout for 0x6709a35b20211479849f70e19bc248481a448fa5: verified, name BridgeContract
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- The bridge holds no ETH at block 26,600,000; ETH deposited later is exposed the same way.
- addVerifier installs other ECDSA keys; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
