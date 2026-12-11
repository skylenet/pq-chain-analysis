---
id: duckbridge-aad2458f-signer-key
format: 2
title: DuckBridge pays token claims on its verify key's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the verify key drains deposits at the daily cap; the fix is the key signing them to a new bridge.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xaad2458f2a279accd9f6d11fb991369f83a47b07"
  name: "DuckBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xaad2458f2a279accd9f6d11fb991369f83a47b07#code
  proxy_of:
  copies: 1
  family:
  upgradeable:
  admin: "0xd408edf30ddeddea353accb987198129e95b9207"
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
  source: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  file: DuckBridge.sol
  line: 1026
  has: return (recoverSigner(message, signature) == verifyAddress);
  says: verify recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: setter
  source: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  file: DuckBridge.sol
  line: 873
  has: function updateVerifyAddress
  says: updateVerifyAddress changes the signer
  for:
  - justification
  - notes
- id: signer
  call: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  fn: verifyAddress()(address)
  is: '0x29c3321ccf4450c6409f46d3858905b00813d3eb'
  says: The signer it keeps in storage is 0x29c3321ccf4450c6409f46d3858905b00813d3eb at the block
  for:
  - what
  - notes
- id: signer-code
  code: '0x29c3321ccf4450c6409f46d3858905b00813d3eb'
  is: empty
  says: 'the signer''s account has no code: an ECDSA key controls it'
  for:
  - notes
- id: tokens-source
  source: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  file: DuckBridge.sol
  lines:
  - 786
  - 809
  has: tokenList[1] = TokenData(
  says: the constructor registers two tokens, the _duckAddress at index 1 and the _ddimAddress at index 2
  for:
  - what
- id: duck
  call: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  fn: tokenList(uint256)(address,bool,bool,uint256,uint256,uint256,uint256,uint256,uint256)
  args:
  - 1
  is:
  - '0xc0ba369c8db6eb3924965e5c4fd0b4c1b91e305f'
  - true
  - false
  - 0
  - 0
  - 0
  - 0
  - 0
  - 1675330115
  says: the token at index 1 is 0xc0ba369c, registered, live and with no daily cap at the block
  for:
  - what
- id: ddim
  call: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  fn: tokenList(uint256)(address,bool,bool,uint256,uint256,uint256,uint256,uint256,uint256)
  args:
  - 2
  is:
  - '0xfbeea1c75e4c4465cb2fccc9c6d6afe984558e20'
  - true
  - false
  - 0
  - 0
  - 0
  - 0
  - 327701540570444700494220
  - 1675531679
  says: the token at index 2 is 0xfbeea1c7, registered, live, with a daily cap of about 327,701 at the block
  for:
  - what
- id: dep
  source: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  file: DuckBridge.sol
  line: 834
  has: token.safeTransferFrom(msg.sender, address(this), _amount);
  says: deposit pulls the user's own tokens into the bridge
  for:
  - whose
  - what
- id: pay
  source: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  file: DuckBridge.sol
  line: 866
  has: IERC20(tokenData.tokenAddress).safeTransfer(_to, _amount);
  says: a signed claim pays the named recipient from the pool
  for:
  - what
  - evidence-2
- id: duck-empty
  call: '0xc0ba369c8db6eb3924965e5c4fd0b4c1b91e305f'
  fn: balanceOf(address)(uint256)
  args:
  - '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  is: 0
  says: The bridge holds none of the token at index 1 at the block
  for:
  - what
  - notes
- id: ddim-empty
  call: '0xfbeea1c75e4c4465cb2fccc9c6d6afe984558e20'
  fn: balanceOf(address)(uint256)
  args:
  - '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  is: 0
  says: The bridge holds none of the token at index 2 at the block
  for:
  - what
  - notes
- id: no-proxy
  storage: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: 0
  says: the EIP-1967 implementation slot is empty, so the bridge is not a proxy
  for:
  - justification
  - action
- id: no-upgrade
  selector: '0xaad2458f2a279accd9f6d11fb991369f83a47b07'
  fn: upgradeTo(address)
  absent: true
  says: the code has no upgrade function
  for:
  - justification
  - action
sources:
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge holds two tokens' deposits and pays cross-chain claims on its verify key's ECDSA signature, within a daily per-token cap when one is set. It is empty now. Forging the verify key drains whatever is deposited.

## Evidence

- [transferReceipt](https://etherscan.io/address/0xaad2458f2a279accd9f6d11fb991369f83a47b07#code) recovers the signature with ECDSA and requires the stored verify key.
- A signed claim then [transfers](https://etherscan.io/address/0xaad2458f2a279accd9f6d11fb991369f83a47b07#code) the pool's tokens to the named recipient.
- [transferRequest](https://etherscan.io/address/0xaad2458f2a279accd9f6d11fb991369f83a47b07#code) pulls the user's own tokens in.

## Reviewer notes

### Mechanism

transferRequest (DuckBridge.sol 821-838) pulls one of the two tokens the constructor registers (786-809) from the user (834). transferReceipt (841-871) is open to any caller: it refuses a replayed claim, requires the token live (857), recovers the signature over (tokenIndex, from, to, amount, chainId, index, this) with ecrecover (1036) and requires the stored verifyAddress (0x29c3321c, a plain account), then pays the named recipient from the pool (866) within the daily per-token cap when one is set (861-864; the token at index 1 has none, the token at index 2 about 327,701 a day). updateVerifyAddress (873-876) is onlyOwner and installs another ECDSA key. At block 26,600,000 the bridge holds no token of either kind and no ETH, and has seen no calls in 90 days. The code is not a proxy: the EIP-1967 slots are empty (the one DELEGATECALL in the code is the OpenZeppelin Address library's) and there is no upgrade selector. The pool's only exit is verify-signed claims (withdrawFees pays collected fees to the owner; emergencyWithdraw refuses registered tokens), so the fix is a new deployment the verify key signs the funds to. Rated MEDIUM (exposure rubric, step 3): a new deployment, the verify key's holder acting.

### Checks

- eth_getCode at block 26,600,000: 9,252 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() at block 26,600,000: 0xd408edf30ddeddea353accb987198129e95b9207
- Sourcify/Blockscout for 0xaad2458f2a279accd9f6d11fb991369f83a47b07: verified, name DuckBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- The bridge holds none of either registered token and no ETH at block 26,600,000; tokens deposited later are exposed the same way.
- updateVerifyAddress installs another ECDSA key; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
