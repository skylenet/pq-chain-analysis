---
id: bridge-9d8a633c-signer-key
format: 2
title: Bridge pays token deposits on its verify key's ECDSA signature
status: candidate
severity: MEDIUM
justification: Forging the verify key drains deposits at the daily cap; the fix is the key signing them to a new bridge.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x9d8a633cee6438004099478af3120aa7e506b774"
  name: "Bridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x9d8a633cee6438004099478af3120aa7e506b774#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x910090ea889b64b4e722ea4b8ff6d5e734dfb38f"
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
  source: '0x9d8a633cee6438004099478af3120aa7e506b774'
  file: Bridge.sol
  line: 652
  has: return (recoverSigner(message, signature) == verifyAddress);
  says: verify recovers a signer with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: setter
  source: '0x9d8a633cee6438004099478af3120aa7e506b774'
  file: Bridge.sol
  line: 600
  has: function setVerifyAddress
  says: setVerifyAddress changes the signer
  for:
  - justification
  - notes
- id: signer
  call: '0x9d8a633cee6438004099478af3120aa7e506b774'
  fn: verifyAddress()(address)
  is: '0x072bc8750a0852c0eac038be3e7f2e7c7dab1e94'
  says: The signer it keeps in storage is 0x072bc8750a0852c0eac038be3e7f2e7c7dab1e94 at the block
  for:
  - what
  - notes
- id: signer-code
  code: '0x072bc8750a0852c0eac038be3e7f2e7c7dab1e94'
  is: empty
  says: 'the signer''s account has no code: an ECDSA key controls it'
  for:
  - notes
- id: token
  source: '0x9d8a633cee6438004099478af3120aa7e506b774'
  file: Bridge.sol
  line: 582
  has: address public constant TRUSTED_TOKEN_ADDRESS = 0xBD100d061E120b2c67A24453CF6368E63f1Be056;
  says: the bridge holds only this fixed token
  for:
  - what
- id: dep
  source: '0x9d8a633cee6438004099478af3120aa7e506b774'
  file: Bridge.sol
  line: 611
  has: IERC20(TRUSTED_TOKEN_ADDRESS).safeTransferFrom(msg.sender, address(this), amount);
  says: deposit pulls the user's own tokens into the bridge
  for:
  - whose
  - what
- id: pay
  source: '0x9d8a633cee6438004099478af3120aa7e506b774'
  file: Bridge.sol
  line: 622
  has: IERC20(TRUSTED_TOKEN_ADDRESS).safeTransfer(msg.sender, amount);
  says: a signed withdrawal pays the caller from the pool
  for:
  - what
  - evidence-2
- id: cap
  source: '0x9d8a633cee6438004099478af3120aa7e506b774'
  file: Bridge.sol
  line: 578
  has: uint public dailyTokenWithdrawLimitPerAccount = 25_000e18;
  says: a daily per-account cap of 25,000 tokens bounds each drain
  for:
  - what
  - notes
sources:
- who: "skylenet:T-01a26228-ff04-7076-97d4-f9ce8db585de"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

The bridge holds a single token's deposits and pays withdrawals on its verify key's ECDSA signature, up to a daily per-account cap. It is empty now. Forging the verify key drains whatever is deposited.

## Evidence

- [withdraw](https://etherscan.io/address/0x9d8a633cee6438004099478af3120aa7e506b774#code) recovers the signature with ECDSA and requires the stored verify key.
- A signed withdrawal then [transfers](https://etherscan.io/address/0x9d8a633cee6438004099478af3120aa7e506b774#code) the pool's tokens to the caller.
- [deposit](https://etherscan.io/address/0x9d8a633cee6438004099478af3120aa7e506b774#code) pulls the user's own tokens in.

## Reviewer notes

### Mechanism

deposit (Bridge.sol 607-614) pulls the trusted token 0xbd100d06 from the user (611). withdraw (615-625) is open to any non-contract caller: it refuses a replayed deposit id, recovers the signature with ECDSA (652) and requires the stored verifyAddress (0x072bc875, a plain account), then pays the caller from the pool (622) within the daily per-account cap (578, 627-633). setVerifyAddress (600-602) is onlyOwner and installs another ECDSA key. At block 26,600,000 the bridge holds nothing and has seen almost no calls. The code is immutable: no proxy, no upgrade selector. The pool's only exit is verify-signed withdrawals, so the fix is a new deployment the verify key signs the funds to. Rated MEDIUM (exposure rubric, step 3): a new deployment, the verify key's holder acting.

### Checks

- eth_getCode at block 26,600,000: 4,855 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x910090ea889b64b4e722ea4b8ff6d5e734dfb38f
- Sourcify/Blockscout for 0x9d8a633cee6438004099478af3120aa7e506b774: verified, name Bridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- The bridge holds about $0 at block 26,600,000; tokens deposited later are exposed the same way.
- setVerifyAddress installs another ECDSA key; it does not end the exposure.
- Project left empty: no check names the team.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
