---
id: safe-93b5f68c-owner-ecdsa-keys
format: 2
title: "Three forged owner keys can empty this 3-of-9 Safe"
status: candidate
severity: MEDIUM
justification: "Three forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x93b5f68cb949ab176c153f6ecffd5808701c03d3#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1368449
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes,bytes)."
evidence_level: executed
checks:
- id: checked
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 172
  has: checkSignatures(txHash, txHashData, signatures);
  says: execTransaction checks the owners' signatures before it executes
  for: [what, justification]
- id: exec
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 203
  has: success = execute(to, value, data, operation,
  says: execTransaction then executes any call with any value
  for: [what, justification]
- id: ecdsa
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 329
  has: currentOwner = ecrecover(dataHash, v, r, s);
  says: an ordinary signature slot is recovered with ECDSA
  for: [what, evidence-1, justification]
- id: owner-match
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 331
  has: owners[currentOwner] != address(0)
  says: the recovered address only has to be a current owner; the owner's account is not asked
  for: [what, evidence-1, justification]
- id: legacy-1271
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/Safe.sol
  line: 315
  has: ISignatureValidator(currentOwner).isValidSignature(data, contractSignature) == EIP1271_MAGIC_VALUE
  says: a contract owner is asked through isValidSignature(bytes,bytes)
  for: [action, justification, notes]
- id: legacy-magic
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/interfaces/ISignatureValidator.sol
  line: 6
  has: bytes4 internal constant EIP1271_MAGIC_VALUE = 0x20c13b0b;
  says: the answer expected is the legacy magic 0x20c13b0b
  for: [action, notes]
- id: legacy-bytecode
  bytecode: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  has: 6320c13b0b
  says: the singleton pushes the legacy selector 0x20c13b0b
  for: [action, notes]
- id: no-final-1271
  bytecode: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  has: 1626ba7e
  absent: true
  says: the final ERC-1271 selector 0x1626ba7e is not in the singleton
  for: [action, notes]
- id: swap
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/base/OwnerManager.sol
  line: 99
  has: function swapOwner(address prevOwner, address oldOwner, address newOwner) public authorized
  says: swapOwner replaces an owner, through a call by the Safe itself
  for: [action, justification]
- id: swap-set
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/base/OwnerManager.sol
  lines:
  - 107
  - 109
  has: owners[prevOwner] = newOwner;
  says: swapOwner puts the new owner in the old one's place and removes the old one
  for: [action]
- id: self-call
  source: '0x41675c099f32341bf84bfc5382af534df5c7461a'
  file: contracts/common/SelfAuthorized.sol
  line: 10
  has: require(msg.sender == address(this), "GS031");
  says: owner changes need a Safe transaction, so its owners have to approve them
  for: [action, justification]
- id: threshold
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  fn: "getOwners()(address[])"
  is: ["0x9ad6f8953b73b6efc3c790091ba24d7c155c3671", "0xa07808d4cd60d3ca5512474a6c9eeb8818c47d66", "0x90df8f05937ca84edd0e4d5a8a817e80afafa9db", "0x4ce96b512ce184d0ccdab675f13578ce5f55aa69", "0x6676d94f71d069bbec12b96335e4d306379b1162", "0x72fb85eb3b20a5b7b0c0444d3f2fcf8a9002ac5e", "0x943c050f810b1d87c883264e4385d971be7b4bfb", "0xc4810b382493be0ef6166339501283eab840e1c2", "0xcfbbdf308fbed76a96e6059a810f086192655082"]
  says: "the nine owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x9ad6f8953b73b6efc3c790091ba24d7c155c3671"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0xa07808d4cd60d3ca5512474a6c9eeb8818c47d66"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x90df8f05937ca84edd0e4d5a8a817e80afafa9db"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0x4ce96b512ce184d0ccdab675f13578ce5f55aa69"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0x6676d94f71d069bbec12b96335e4d306379b1162"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-6
  code: "0x72fb85eb3b20a5b7b0c0444d3f2fcf8a9002ac5e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-7
  code: "0x943c050f810b1d87c883264e4385d971be7b4bfb"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-8
  code: "0xc4810b382493be0ef6166339501283eab840e1c2"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-9
  code: "0xcfbbdf308fbed76a96e6059a810f086192655082"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2-sent
  nonce: "0xa07808d4cd60d3ca5512474a6c9eeb8818c47d66"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0x90df8f05937ca84edd0e4d5a8a817e80afafa9db"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-sent
  nonce: "0x4ce96b512ce184d0ccdab675f13578ce5f55aa69"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0x6676d94f71d069bbec12b96335e4d306379b1162"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-6-sent
  nonce: "0x72fb85eb3b20a5b7b0c0444d3f2fcf8a9002ac5e"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-7-sent
  nonce: "0x943c050f810b1d87c883264e4385d971be7b4bfb"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-8-sent
  nonce: "0xc4810b382493be0ef6166339501283eab840e1c2"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-9-sent
  nonce: "0xcfbbdf308fbed76a96e6059a810f086192655082"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  fn: "nonce()(uint256)"
  is: 97
  says: "the Safe has run 97 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
  fn: "balanceOf(address)(uint256)"
  args: ["0x93b5f68cb949ab176c153f6ecffd5808701c03d3"]
  is: 600000000000
  says: "the Safe holds 600,000 USDC"
  for: [what, evidence-3]
- id: taken
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000000000008bb2c970000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39bca4ce750ec0de7527f357e4a6d298430a9d88418c9822a937a6f402741a7e36e5822134203a57c20c7a3c56e788df1782941e2e9e985d1785012320b9accd31ce56f9f17b5fcfe8015628d13ff2183d7ccc26a87adc8577967a829f762a21c44513d045e1bb00d5ef6fe4bdaff81070fdbcf7536eda31e2aa6d123a02bd89dc01b4e6568127607a21f6ad61137b620ad8c24752f88bc0a0879b2eb537d43adc1935e54b36c2be2af023b2fa1cfbabb0f9a0f812df74f00a33885f4f138325ab8391c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x93b5f68cb949ab176c153f6ecffd5808701c03d3":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their signatures send all of the USDC to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000000000008bb2c970000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39bca4ce750ec0de7527f357e4a6d298430a9d88418c9822a937a6f402741a7e36e5822134203a57c20c7a3c56e788df1782941e2e9e985d1785012320b9accd31ce56f9f17b5fcfe8015628d13ff2183d7ccc26a87adc8577967a829f762a21c44513d045e1bb00d5ef6fe4bdaff81070fdbcf7536eda31e2aa6d123a02bd89dc01b4e6568127607a21f6ad61137b620ad8c24752f88bc0a0879b2eb537d43adc1935e54b36c2be2af023b2fa1cfbabb0f9a0f812df74f00a33885f4f138325ab8391c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000000000008bb2c970000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39bca4ce750ec0de7527f357e4a6d298430a9d88418c9822a937a6f402741a7e36e5822134203a57c20c7a3c56e788df1782941e2e9e985d1785012320b9accd31ce56f9f17b5fcfe8015628d13ff2183d7ccc26a87adc8577967a829f762a21c44513d045e1bb00d5ef6fe4bdaff81070fdbcf7536eda31e2aa6d123a02bd89dc01b4e6568127607a21f6ad61137b620ad8c24752f88bc0a0879b2eb537d43adc1935e54b36c2be2af023b2fa1cfbabb0f9a0f812df74f00a33885f4f138325ab8391c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x93b5f68cb949ab176c153f6ecffd5808701c03d3":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000009ad6f8953b73b6efc3c790091ba24d7c155c3671000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x93b5f68cb949ab176c153f6ecffd5808701c03d3"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000009ad6f8953b73b6efc3c790091ba24d7c155c3671000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: who-paid
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/30186d36471fe76ff11c40c33bec2211969de880/safe-cards/whose/group-b3.md"
  says: "who paid in and took out, and the owners' share of what it holds today"
  for: [notes]
sources:
- who: "parithosh:01a25a43-beea, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: []
---

## What happens

This Safe runs any transaction that three of its nine owners sign. All nine owners are ECDSA keys. A quantum attacker who derives three of them can take all it holds, above all 600,000 USDC.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0x41675c099f32341bf84bfc5382af534df5c7461a#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0x93b5f68cb949ab176c153f6ecffd5808701c03d3#readProxyContract) needs three of its nine owners, none with code.
- In a simulation, three test keys in the owners' places make the Safe send all its [USDC](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48?a=0x93b5f68cb949ab176c153f6ecffd5808701c03d3) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 3 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0x93b5f68cb949ab176c153f6ecffd5808701c03d3: verified, name GnosisSafeProxy
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 200.00 ETH + 4 priced tokens = $1,368,449
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: USDC $600k, WBTC $337k, ETH $308k, PAXG $123k.
- Known keys: eight of the nine owners have signed on chain by the block. Three are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). Two owners paid in $270k and took out $542k, 0xa07808d4 the most. 0xdf296838 paid in $46k, and gave an owner most of its ETH before that owner ran the Safe. No owner was ever removed. Of what it holds today, 1 to 24% is shown to be the owners'. The rest came from other accounts, the most from 0x160db2a5 ($329k), 0xfb0682d9 ($228k), 0xfefbc45f ($86k). Nothing shows whose that is.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
