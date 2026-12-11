---
id: ethbridge-f50783cf-signer-key
format: 2
title: ETHBridge pays any token out on its signer key's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the signer key drains whatever is deposited; the fix is the key signing it to a new bridge.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xf50783cff2b7e880ce58588c849ea06b7a1e478b"
  name: "ETHBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xf50783cff2b7e880ce58588c849ea06b7a1e478b#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x4a6262296754d9b7bee1596c1ab578d67decb782"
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
  source: '0xf50783cff2b7e880ce58588c849ea06b7a1e478b'
  file: browser/ETHBridge.sol
  line: 810
  has: require(ECDSA.recover(signature, _signature) == signer, "invalid signature");
  says: withdraw recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: setter
  source: '0xf50783cff2b7e880ce58588c849ea06b7a1e478b'
  file: browser/ETHBridge.sol
  line: 817
  has: function changeSigner
  says: changeSigner changes the signer
  for:
  - justification
  - notes
- id: signer
  call: '0xf50783cff2b7e880ce58588c849ea06b7a1e478b'
  fn: signer()(address)
  is: '0x4a6262296754d9b7bee1596c1ab578d67decb782'
  says: The signer it keeps in storage is 0x4a6262296754d9b7bee1596c1ab578d67decb782 at the block
  for:
  - what
  - notes
- id: signer-code
  code: '0x4a6262296754d9b7bee1596c1ab578d67decb782'
  is: empty
  says: 'the signer''s account has no code: an ECDSA key controls it'
  for:
  - notes
- id: dep
  source: '0xf50783cff2b7e880ce58588c849ea06b7a1e478b'
  file: browser/ETHBridge.sol
  line: 795
  has: TransferHelper.safeTransferFrom(_ercToken, msg.sender, address(this), _amount);
  says: deposit pulls the user's own tokens, of any kind, into the bridge
  for:
  - whose
  - what
- id: pay
  source: '0xf50783cff2b7e880ce58588c849ea06b7a1e478b'
  file: browser/ETHBridge.sol
  line: 812
  has: TransferHelper.safeTransfer(_ercToken, msg.sender, _amount);
  says: a signed withdrawal pays the caller the token the request names
  for:
  - what
  - evidence-2
- id: no-eth
  call: '0xca11bde05977b3631167028862be2a173976ca11'
  fn: getEthBalance(address)(uint256)
  args:
  - '0xf50783cff2b7e880ce58588c849ea06b7a1e478b'
  is: 0
  says: The bridge holds 0 ETH at the block
  for:
  - notes
sources:
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge pays any token out to a caller on its signer key's ECDSA signature; deposits pull any token in. It holds about $0 now. Forging the signer key drains whatever is deposited.

## Evidence

- [withdraw](https://etherscan.io/address/0xf50783cff2b7e880ce58588c849ea06b7a1e478b#code) recovers the signature with ECDSA and requires the stored signer.
- A signed withdrawal then [transfers](https://etherscan.io/address/0xf50783cff2b7e880ce58588c849ea06b7a1e478b#code) the named token to the caller.
- [transit](https://etherscan.io/address/0xf50783cff2b7e880ce58588c849ea06b7a1e478b#code) pulls the user's own tokens in.

## Reviewer notes

### Mechanism

transit (browser/ETHBridge.sol 793-797) pulls any token the depositor names (795). withdraw (799-815) is open to any caller: it refuses a reused withdraw id (800), recovers the signature over (chainId, this, token, amount, sender, withdrawId) with ECDSA (810) and requires the stored signer (0x4a626229, a plain account — the same account as owner()), then pays the caller (812). changeSigner (817-819) is onlyOwner and installs another ECDSA key. The signer can move any deposited token out by signing a withdrawal naming a recipient it chooses — the way to fund a new deployment. At block 26,600,000 the bridge holds no ETH — its token pool is whatever deposits left, and the value tool prices none — and has seen no calls in 90 days. The code is immutable: no proxy, no upgrade selector. Rated MEDIUM (exposure rubric, step 3): a new deployment, the signer key's holder acting.

### Checks

- eth_getCode at block 26,600,000: 5,604 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x4a6262296754d9b7bee1596c1ab578d67decb782
- Sourcify/Blockscout for 0xf50783cff2b7e880ce58588c849ea06b7a1e478b: verified, name ETHBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Holds about $0 at block 26,600,000 (no ETH, no priced tokens); tokens deposited later are exposed the same way.
- changeSigner installs another ECDSA key; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
