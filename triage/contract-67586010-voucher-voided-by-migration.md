---
id: contract-67586010-voucher-voided-by-migration
format: 2
title: Rent channel vouchers stop paying a payee after the payer takes code
status: candidate
severity: LOW
justification: A payee holding a voucher loses it if the payer's account takes real code; the admin's key can upgrade first.
category: voided-by-migration
pattern: PQ-15
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x67586010a38776a63f4c74fbbcd7098416a060f7"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x67586010a38776a63f4c74fbbcd7098416a060f7#code
  proxy_of: "0x294af683647bf599c89ad8d53fe2bf0c50ebf7fd"
  copies: 1
  family:
  upgradeable: "yes"
  admin: "0x4841eb2b445e1ee2da4d88756f3a08f24f33376f"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Upgrade the channels to ask the voucher signer's account through ERC-1271, and settle open vouchers before migrating.
evidence_level: bytecode
checks:
- id: impl-slot
  storage: '0x67586010a38776a63f4c74fbbcd7098416a060f7'
  slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc'
  is: '0x000000000000000000000000294af683647bf599c89ad8d53fe2bf0c50ebf7fd'
  says: the proxy's EIP-1967 slot names the channels 0x294af683
  for: [what]
- id: recover
  bytecode: '0x294af683647bf599c89ad8d53fe2bf0c50ebf7fd'
  has: '7f7fffffffffffffffffffffffffffffff5d576e7357a4501ddfe92f46681b20a0841161493f579160209360809260ff5f9560405194855216868401526040830152606082015282805260015afa15'
  says: settle and close recover the voucher signer with ecrecover, s bound checked, full gas
  for: [what, evidence-1]
- id: settle-sel
  selector: '0x294af683647bf599c89ad8d53fe2bf0c50ebf7fd'
  fn: settle(address,uint256,bytes)
  says: the channels dispatch settle, which takes a signed voucher
  for: [what, evidence-2]
- id: close-sel
  selector: '0x294af683647bf599c89ad8d53fe2bf0c50ebf7fd'
  fn: close(address,uint256,bytes)
  says: and close, which also takes a signature
  for: [what, justification]
- id: voucher-sel
  selector: '0x294af683647bf599c89ad8d53fe2bf0c50ebf7fd'
  fn: voucherDigest(address,uint256,uint256)
  says: the voucher is an EIP-712 digest of the channel, amount and nonce
  for: [what, evidence-1]
- id: no-1271
  bytecode: '0x294af683647bf599c89ad8d53fe2bf0c50ebf7fd'
  has: '1626ba7e'
  absent: true
  says: no ERC-1271 selector appears
  for: [what, justification]
- id: no-1271-shift
  bytecode: '0x294af683647bf599c89ad8d53fe2bf0c50ebf7fd'
  has: '630b135d3f60e11b'
  absent: true
  says: nor is that selector built by a shift
  for: [what]
- id: admin
  storage: '0x67586010a38776a63f4c74fbbcd7098416a060f7'
  slot: '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
  is: '0x0000000000000000000000004841eb2b445e1ee2da4d88756f3a08f24f33376f'
  says: the proxy's admin slot names 0x4841eb2b, which can upgrade it
  for: [justification, action]
- id: key
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  fn: key()(address)
  is: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  says: the admin contract's key is 0x594aa03b, an account that has sent no transaction
  for: [justification, action]
- id: key-eoa
  code: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: empty
  says: that key has no code
  for: [justification]
- id: announce-key
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e0000000000000000000000000000000000000000000000000000000000000000100000000000000000000000067586010a38776a63f4c74fbbcd7098416a060f70000000000000000000000000000000000000000000000000000000000000001000000000000000000000000294af683647bf599c89ad8d53fe2bf0c50ebf7fd000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x594aa03b18762051377f78cdb173b3fc3f95caac'
  is: '0xe59ff49be69c193618cdf84bd73dea7395078dd273b0038fb99b605f3b4963c9'
  says: the key can announce an upgrade of this proxy (announce, 0xecec5a55)
  for: [justification, action]
- id: announce-other
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  data: '0xecec5a55000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e0000000000000000000000000000000000000000000000000000000000000000100000000000000000000000067586010a38776a63f4c74fbbcd7098416a060f70000000000000000000000000000000000000000000000000000000000000001000000000000000000000000294af683647bf599c89ad8d53fe2bf0c50ebf7fd000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000000'
  from: '0x000000000000000000000000000000000000dead'
  reverts_with: '0x1e629b72'
  says: any other caller is refused with NotKey()
  for: [justification]
- id: delay
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  fn: DELAY()(uint256)
  is: 43200
  says: an announced upgrade waits 12 hours
  for: [notes]
- id: upgrade-call
  bytecode: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  has: '278f7943'
  says: the admin contract builds the proxy's upgradeToAndCall selector (0x278f7943 shifted left by one bit)
  for: [justification, notes]
- id: not-ended
  call: '0x4841eb2b445e1ee2da4d88756f3a08f24f33376f'
  fn: ended()(bool)
  is: false
  says: the admin contract's upgrade right has not ended
  for: [justification]
- id: name
  bytecode: '0x294af683647bf599c89ad8d53fe2bf0c50ebf7fd'
  has: '44696e6552656e74'
  says: the channels' code carries the domain name DineRent
  for: [what]
- id: token
  call: '0x67586010a38776a63f4c74fbbcd7098416a060f7'
  fn: token()(address)
  is: '0x7277e20423d62b5bc0511c2546b168a80c0b4633'
  says: the channels hold the DINE token 0x7277e204
  for: [what]
- id: refund-sel
  selector: '0x294af683647bf599c89ad8d53fe2bf0c50ebf7fd'
  fn: refund(address,address)
  says: the channels also carry refund, the payer's exit
  for: [notes]
- id: claim-window
  call: '0x67586010a38776a63f4c74fbbcd7098416a060f7'
  fn: CLAIM_WINDOW()(uint256)
  is: 604800
  says: a seven-day claim window
  for: [notes]
- id: supply
  call: '0x7277e20423d62b5bc0511c2546b168a80c0b4633'
  fn: totalSupply()(uint256)
  is: 0
  says: no DINE exists at the block
  for: [what]
- id: minter
  call: '0x7277e20423d62b5bc0511c2546b168a80c0b4633'
  fn: minter()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: the token has no minter yet
  for: [what]
- id: mint-closed
  call: '0x7277e20423d62b5bc0511c2546b168a80c0b4633'
  fn: mint(address,uint256,uint256)()
  args: ['0x000000000000000000000000000000000000beef', 1, 0]
  from: '0x000000000000000000000000000000000000dead'
  reverts_with: 'DineToken: setup not ended'
  says: minting has not opened
  for: [what]
sources:
- who: "skylenet:T-01a26175-b6fd-7519-8dd3-1d0c1687ffc0"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews:
- who: "parithosh:01a257b2-5531, claude"
  date: 2026-12-11
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: Bytecode checks show settle and close recover the voucher signer with ecrecover, no 1271; the admin's key (live, no code) can announce an upgrade; DINE supply 0 shows the path dormant."
  claims: "a8f5b263959f029ffb0325fa24d5ff8be59cf3acb0e5eecf68771ebeb25132b6"
related: []
---

## What happens

Rent's channels pay a payee against a voucher the payer signs; settle and close recover the signer with ecrecover. If the payer's account takes real code before settlement, the voucher fails and the payee is not paid. Dormant: the channel token DINE has no supply and its minting has not opened.

## Evidence

- [The channels](https://etherscan.io/address/0x67586010a38776a63f4c74fbbcd7098416a060f7#code) recover the voucher signer with ecrecover in settle and close, and never call ERC-1271.
- [settle](https://etherscan.io/address/0x67586010a38776a63f4c74fbbcd7098416a060f7#code) pays against a signed voucher whose digest voucherDigest builds.

## Reviewer notes

### Mechanism

The proxy 0x67586010 delegatecalls 0x294af683 (EIP-1967 slot). The channels hold a DINE balance per (payer, payee) in channelOf (0xe67ca677) and a bond. settle (0x1c8cbdc9) takes the payer, an amount and a 65-byte voucher, rebuilds the EIP-712 digest with voucherDigest (0x820cf183) and recovers it with the OZ ECDSA tryRecover; close (0x579f5b62) checks a signature the same way. No branch reads the signer's code size or calls ERC-1271. The proxy's admin 0x4841eb2b is a contract whose key 0x594aa03b (no code, no transaction sent) announces an upgrade (announce, 0xecec5a55); after a 12-hour delay carryOut (0x71c69668) calls the proxy's upgradeToAndCall. Its right has not ended.

### Checks

- Header facts at block 26,590,000; row 457 of the post-snapshot proxy rows (#524), family 0x960196c8.
- Upgrade path: announce from the key returns the announcement id, any other caller gets NotKey(); carryOut without an announcement reverts "Repair: not announced" (read, not a check).
- State: the channels' token is DINE 0x7277e204, with no supply at the block; it has no minter and minting reverts "setup not ended". No event other than the proxy's deployment is logged by the channels (XATU logs, not a check).
- Rating: PQ-15 with a live upgrade path is LOW (AGENTS.md, protocol-change rubric); the key has sent no transaction and is presumed live.

### Questions

Whether refund (0x5e30b8a6) lets the payer take a funded channel's balance alone before its expiry, and who must sign close: if the payer can withdraw unilaterally while a voucher is outstanding, migrating adds nothing and this is a notice. Who holds the DINE setup role that ends setup and sets the minter.

### History

- 2026-12-10: judged from the runtime bytecode at block 26,590,000 (task #561).
- 2026-12-11: checked by parithosh:01a257b2-5531 (task #1527): re-rated MEDIUM to LOW (step 2, a live key can upgrade); mechanism's proxy and admin corrected; dormant state added.
