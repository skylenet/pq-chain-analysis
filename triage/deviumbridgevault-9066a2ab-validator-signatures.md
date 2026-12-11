---
id: deviumbridgevault-9066a2ab-validator-signatures
format: 2
title: Devium vault releases locked tokens on two of three validators' signatures
status: candidate
severity: MEDIUM
justification: Forged validator keys release whatever is locked; the fix is a new vault the governance deploys.
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff"
  name: DeviumBridgeVault
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff#code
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
action: Deploy a new vault that checks post-quantum validator signatures and move users to it.
evidence_level: bytecode
checks:
- id: unlocksel
  selector: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  fn: unlock(bytes32,address,address,uint256,uint256,bytes[])
  says: the vault has the signed unlock function
  for:
  - what
- id: threshold
  call: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  fn: SIGNATURE_THRESHOLD()(uint256)
  is: 2
  says: two signatures are required
  for:
  - what
  - evidence-1
  - justification
- id: validators
  call: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  fn: validators()(address[3])
  is:
  - '0x389c95530a6a663c12e221298e35deee1cf1731b'
  - '0x541417de330b4fc54b7fa6076b13bbe9f324fed7'
  - '0x384b26a5415750ef2940cafa5577efb6430f0141'
  says: three validators are stored
  for:
  - what
- id: ecrec
  bytecode: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile (address 1) with all remaining gas
  for:
  - what
  - evidence-1
  - justification
- id: isval
  bytecode: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  has: 81165f9081526008602052604090205490915060ff166116055760405163de8e9f3b
  says: the recovered address must be marked in the validator mapping (slot 8), else UnauthorizedValidator
  for:
  - what
  - evidence-1
- id: locksel
  selector: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  fn: lock(address,uint256,address,uint256)
  says: users lock tokens through lock
  for:
  - whose
  - what
- id: lockopen
  bytecode: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  has: 5b5f80610e54610689565b610e5c6106af56
  says: lock checks only the pause flag and re-entry, no role, so any user can lock
  for:
  - whose
  - what
- id: setsel
  selector: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  fn: setValidators(address[3])
  says: the vault has a function that sets the validators
  for:
  - justification
- id: setguard
  bytecode: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  has: 5b5f61092a8161125a565b61093261126456
  says: setValidators checks role 0 (DEFAULT_ADMIN_ROLE) for the caller, then the paused requirement
  for:
  - justification
  - notes
- id: pausedreq
  bytecode: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  has: 5b60015460ff166106ad57604051638dfc202b
  says: that requirement reverts with ExpectedPause unless the vault is paused
  for:
  - notes
- id: bal
  call: '0xca11bde05977b3631167028862be2a173976ca11'
  fn: getEthBalance(address)(uint256)
  args:
  - '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  is: 0
  says: the vault holds no ETH
  for:
  - notes
- id: eth
  call: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  fn: isTokenEnabled(address)(bool)
  args:
  - '0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee'
  is: false
  says: ETH deposits are not enabled
  for:
  - notes
- id: domain
  call: '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  fn: eip712Domain()(bytes1,string,string,uint256,address,bytes32,uint256[])
  is:
  - '0x0f'
  - DeviumBridgeVault
  - '1'
  - 1
  - '0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff'
  - '0x0000000000000000000000000000000000000000000000000000000000000000'
  - []
  says: the contract names itself DeviumBridgeVault
  for:
  - name
sources:
- who: "skylenet:T-01a261e8-8d20-7160-bd8c-beb54c5406ad"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The vault takes users' token deposits and releases them on two of its three validators' ECDSA signatures. It is empty and saw no calls in 90 days. Forging two validator keys releases whatever gets locked; the deploy-time governance, itself 2-of-3 ECDSA, can replace the validators while paused.

## Evidence

- [unlock](https://etherscan.io/address/0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff#code) recovers each signature with the ecrecover precompile, two of three counting only mapped validators.
- [lock](https://etherscan.io/address/0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff#code) takes any user's tokens in, gated only by the pause flag.
- [setValidators](https://etherscan.io/address/0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff#code) needs the deploy-time admin role and a paused vault, and only installs three new ECDSA keys.

## Reviewer notes

### Mechanism

Unverified code, read from the bytecode. unlock (selector 0x7570bbc6) requires the vault unpaused and not re-entered, builds an EIP-712 digest, and for each signature calls the ecrecover precompile (offset 0x1c22); the recovered address must be marked in the isValidator mapping (slot 8), else UnauthorizedValidator. SIGNATURE_THRESHOLD is 2 and VALIDATOR_COUNT 3; the validators sit in slots 5 to 7 (0x389c9553, 0x541417de, 0x384b26a5). lock (selector 0x8f1a92a1 shape, address,uint256,address,uint256) checks only the pause flag and re-entry, so any user can lock tokens. setValidators (0x2f29d581) checks DEFAULT_ADMIN_ROLE, then requires the paused flag (ExpectedPause otherwise), and writes three new addresses; grantRole, revokeRole and renounceRole revert with RoleChangesDisabled, so the role holders set at deployment stay: the governance address, a contract named DeviumBridgeGovernance that executes calls on two of three signatures (the study's read), holds DEFAULT_ADMIN_ROLE and PAUSER_ROLE. At block 26,600,000 the vault holds no ETH (the balance is 0), ETH deposits are disabled, and it has seen no calls in 90 days. The code is immutable: no proxy, no upgrade selector. Rated MEDIUM (exposure rubric, step 3): the fix is a new deployment users move to, deployed by the governance.

### Checks

- eth_getCode at block 26,600,000: 8,632 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() and admin() at block 26,600,000: no answer
- Sourcify/Blockscout for 0x9066a2abe2c7f2fc698b9b95f378ae0af02206ff: not verified
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Holds no ETH and nothing is locked at block 26,600,000; tokens locked later are exposed the same way.
- setValidators installs other ECDSA keys; it does not end the exposure.
- Evidence is bytecode: the source is unverified, so the card stays a candidate until a second read.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
