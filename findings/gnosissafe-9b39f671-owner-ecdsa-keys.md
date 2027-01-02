---
id: gnosissafe-9b39f671-owner-ecdsa-keys
format: 2
title: "Two forged owner keys can empty this 2-of-6 Safe"
status: confirmed
severity: MEDIUM
justification: "Two forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x9b39f671bad9208534ac93e73645f98d2dd2f57f#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1507885
  whose: mixed
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes,bytes)."
evidence_level: executed
checks:
- id: exec
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 145
  has: checkSignatures(txHash, txHashData, signatures);
  says: execTransaction checks the owners' signatures before it executes
  for: [what, justification]
- id: execute
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 176
  has: success = execute(to, value, data, operation
  says: then it executes the signed call or delegatecall
  for: [what, justification]
- id: legacy1271
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 285
  has: require(ISignatureValidator(currentOwner).isValidSignature(data, contractSignature) == EIP1271_MAGIC_VALUE,
    "GS024");
  says: a contract signature (v == 0) is checked by the owner's isValidSignature(bytes,bytes)
  for: [action, justification, notes]
- id: magic
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/interfaces/ISignatureValidator.sol
  line: 6
  has: bytes4 internal constant EIP1271_MAGIC_VALUE = 0x20c13b0b;
  says: the magic value is the legacy one of isValidSignature(bytes,bytes)
  for: [action, notes]
- id: approved
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 291
  has: require(msg.sender == currentOwner || approvedHashes[currentOwner][dataHash] != 0, "GS025");
  says: v == 1 accepts an owner that sends the transaction or approved the hash on-chain
  for: [notes]
- id: ethsign
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 295
  has: currentOwner = ecrecover(keccak256(abi.encodePacked(
  says: v > 30 recovers an eth_sign signature with ecrecover
  for: [evidence-1, notes]
- id: ecdsa
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 299
  has: currentOwner = ecrecover(dataHash, v, r, s);
  says: otherwise the owner is recovered with ecrecover from the transaction hash
  for: [what, evidence-1, justification]
- id: member
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/GnosisSafe.sol
  line: 301
  has: require(currentOwner > lastOwner && owners[currentOwner] != address(0) && currentOwner != SENTINEL_OWNERS,
    "GS026");
  says: the recovered or named address only has to be an owner
  for: [what, evidence-1, justification]
- id: sel-legacy
  selector: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  fn: isValidSignature(bytes,bytes)
  says: the singleton's code holds the legacy selector 0x20c13b0b
  for: [action, notes]
- id: sel-final
  selector: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  fn: isValidSignature(bytes32,bytes)
  absent: true
  says: the final ERC-1271 selector 0x1626ba7e is not in the singleton's code
  for: [action, notes]
- id: swap
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/base/OwnerManager.sol
  lines:
  - 94
  - 98
  has: function swapOwner( address prevOwner, address oldOwner, address newOwner ) public authorized {
  says: swapOwner replaces an owner and is authorized only
  for: [action, justification]
- id: selfauth
  source: '0xd9db270c1b5e3bd161e8c8503c55ceabee709552'
  file: contracts/common/SelfAuthorized.sol
  line: 8
  has: require(msg.sender == address(this), "GS031");
  says: authorized means a call from the Safe itself
  for: [action, justification]
- id: threshold
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  fn: "getOwners()(address[])"
  is: ["0xc5b5d8011a02f2a512dbb4d6b66016b25b497a30", "0xc334268e52162c71a2168a5ec357122ab2435e56", "0x5d355b008de11cbcaf5ed4825672f2bb4a73953a", "0x10a1fdadff2e8432e13c912e51bdc336cf2ffd7d", "0x763bffd19b7c0351db4d730b631e145f79b44c9d", "0xffa91aecf70a0c988d2c0fd9808f8416e7700166"]
  says: "the six owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0xc5b5d8011a02f2a512dbb4d6b66016b25b497a30"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0xc334268e52162c71a2168a5ec357122ab2435e56"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x5d355b008de11cbcaf5ed4825672f2bb4a73953a"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0x10a1fdadff2e8432e13c912e51bdc336cf2ffd7d"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0x763bffd19b7c0351db4d730b631e145f79b44c9d"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-6
  code: "0xffa91aecf70a0c988d2c0fd9808f8416e7700166"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x32e9f1dfbc798a554f175f1b6779ffc85fc50940269214e7f92ace27617ab961000000000000000000000000000000000000000000000000000000000000001bad1874c833597aec7e2868212e7935c91bdc1ced3182b3d22ba99eeefa84c4bc1a685c2ab9a50b2ea18bcf8a22aef52e4e18a3f36da00095ad2f5b4eb6162b41"
  is: "0x000000000000000000000000c5b5d8011a02f2a512dbb4d6b66016b25b497a30"
  says: "this owner's signature in a transaction the Safe ran, 0x4860f752, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-2-sent
  nonce: "0xc334268e52162c71a2168a5ec357122ab2435e56"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0x5d355b008de11cbcaf5ed4825672f2bb4a73953a"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-sent
  nonce: "0x10a1fdadff2e8432e13c912e51bdc336cf2ffd7d"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0x763bffd19b7c0351db4d730b631e145f79b44c9d"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-6-sent
  nonce: "0xffa91aecf70a0c988d2c0fd9808f8416e7700166"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  fn: "nonce()(uint256)"
  is: 95
  says: "the Safe has run 95 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
  fn: "balanceOf(address)(uint256)"
  args: ["0x9b39f671bad9208534ac93e73645f98d2dd2f57f"]
  is: 891762155933
  says: "the Safe holds 891,762 USDC"
  for: [what, evidence-3]
- id: taken
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000cfa12aa19d000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082d6a57cb424c0d516d5c09ec42b0c5ef5368266dfd90a5d3faa93edb46026540301f5c3fea4fe2b5536248073e5212a3e6e7d2ebebcecad1179aebd19ca7c058b1bc207e3b98598c59bc955f44de1534d074a84e7951ed7ac94da3171be9e1315631f23aa2efca31916454bc8a83cfb72938a23f4eacc62eaca862d22f6f9da8bee1c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x9b39f671bad9208534ac93e73645f98d2dd2f57f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their signatures send all of the USDC to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000cfa12aa19d000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082d6a57cb424c0d516d5c09ec42b0c5ef5368266dfd90a5d3faa93edb46026540301f5c3fea4fe2b5536248073e5212a3e6e7d2ebebcecad1179aebd19ca7c058b1bc207e3b98598c59bc955f44de1534d074a84e7951ed7ac94da3171be9e1315631f23aa2efca31916454bc8a83cfb72938a23f4eacc62eaca862d22f6f9da8bee1c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000cfa12aa19d000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082d6a57cb424c0d516d5c09ec42b0c5ef5368266dfd90a5d3faa93edb46026540301f5c3fea4fe2b5536248073e5212a3e6e7d2ebebcecad1179aebd19ca7c058b1bc207e3b98598c59bc955f44de1534d074a84e7951ed7ac94da3171be9e1315631f23aa2efca31916454bc8a83cfb72938a23f4eacc62eaca862d22f6f9da8bee1c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x9b39f671bad9208534ac93e73645f98d2dd2f57f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000c5b5d8011a02f2a512dbb4d6b66016b25b497a30000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x9b39f671bad9208534ac93e73645f98d2dd2f57f"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000c5b5d8011a02f2a512dbb4d6b66016b25b497a30000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: who-paid
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/30186d36471fe76ff11c40c33bec2211969de880/safe-cards/whose/group-b3.md"
  says: "who paid in and took out, and the owners' share of what it holds today"
  for: [whose, notes]
sources:
- who: "parithosh:01a25a43-beea, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews:
- who: "CPerezz:census-01a28342-ConfirmB, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: 2 of 6, all six code-empty and exposed (five by nonce, owner 1 by ecrecover); value $1,507,885 = tool; owners' share 3.4-5.7% with the rest untied, so mixed fits; no module or guard."
  claims: "2d13de717ef61dde08f1b8f9c288ef9e043a2330bd5fd39ebe7cfad67ccfff65"
related: []
---

## What happens

This Safe runs any transaction that two of its six owners sign. All six owners are ECDSA keys. A quantum attacker who derives two of them can take all it holds, above all 891,762 USDC.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0xd9db270c1b5e3bd161e8c8503c55ceabee709552#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0x9b39f671bad9208534ac93e73645f98d2dd2f57f#readProxyContract) needs two of its six owners, none with code.
- In a simulation, two test keys in the owners' places make the Safe send all its [USDC](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48?a=0x9b39f671bad9208534ac93e73645f98d2dd2f57f) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 2 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0x9b39f671bad9208534ac93e73645f98d2dd2f57f: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 166.84 ETH + 4 priced tokens = $1,507,885
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: USDC $892k, WBTC $347k, ETH $257k, AAVE $12k.
- Known keys: six of the six owners have signed on chain by the block, one of them only in a transaction of this Safe. Two are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). Two owners paid in $207k and took out nothing, 0x10a1fdad the most. 0x226092b6 paid in $127k, and gave an owner most of its ETH before that owner ran the Safe. One former owner counts as owner. Of what it holds today, 3 to 6% is the owners' by three ways of counting. The rest came from other accounts, the most from 0x9a6e22aa ($3.3M), 0xd1dfcdbf ($160k), 0xcd4e76de ($141k); nothing shows whose it is. So part is the owners' own and part isn't shown to be.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
