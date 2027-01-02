---
id: gnosissafe-9a8ba5c1-owner-ecdsa-keys
format: 2
title: "Three forged owner keys can empty this 3-of-5 Safe"
status: confirmed
severity: MEDIUM
justification: "Three forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x9a8ba5c16fc8223df664b9a212baab8ba57b3074#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 2194144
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
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  fn: "getOwners()(address[])"
  is: ["0x8854ee49f84929db543565b539426f7d8f6716f1", "0xd58ce43722fefdb30669a73b1af922a0d7b33070", "0xbf24c17467598c7f82bd369b3b4aef633834a6fc", "0xbdb27287c7f06b981e90bf3ec898c8c1ba3bdad6", "0x3fb9dede1c8d0e3ffab9f43070f3073f25be5978"]
  says: "the five owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x8854ee49f84929db543565b539426f7d8f6716f1"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0xd58ce43722fefdb30669a73b1af922a0d7b33070"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0xbf24c17467598c7f82bd369b3b4aef633834a6fc"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0xbdb27287c7f06b981e90bf3ec898c8c1ba3bdad6"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0x3fb9dede1c8d0e3ffab9f43070f3073f25be5978"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-sent
  nonce: "0x8854ee49f84929db543565b539426f7d8f6716f1"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-2-sent
  nonce: "0xd58ce43722fefdb30669a73b1af922a0d7b33070"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0xbf24c17467598c7f82bd369b3b4aef633834a6fc"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0x3fb9dede1c8d0e3ffab9f43070f3073f25be5978"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  fn: "nonce()(uint256)"
  is: 138
  says: "the Safe has run 138 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0x4d5f47fa6a74757f35c14fd3a6ef8e3c9bc514e8"
  fn: "balanceOf(address)(uint256)"
  args: ["0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"]
  is: 500105350689143559037
  says: "the Safe holds 500 aEthWETH"
  for: [what, evidence-3]
- id: taken
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  data: "0x6a7612020000000000000000000000004d5f47fa6a74757f35c14fd3a6ef8e3c9bc514e80000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000001b1c5b1ec7b28e937d0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3007c8a3ec7ec178d5c70f98f843817f4e46a96c6ca93f914d1cdaa8c216a575a6188a0bd1e2d11aa53b53acd4d899e1fe6406182a2b45393a241699691f233a71be24b9fb9a1c5d64cce1d094775bff887e8872163d052f4eb1492901812a11c554e7890b2085d5769ac2382a029ac25ed5450307efa604b7146011444aa9d216f1cfeed5498bfe8c62f617b16b04992b7e0bdc4642b8526d59dad8f347c8fc5850c351a6bab3d1964c71aff8d4510f8d447d6049ef670cc7d4e99e9ad92eb1642b31c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their signatures send all of the aEthWETH to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  data: "0x6a7612020000000000000000000000004d5f47fa6a74757f35c14fd3a6ef8e3c9bc514e80000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000001b1c5b1ec7b28e937d0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3007c8a3ec7ec178d5c70f98f843817f4e46a96c6ca93f914d1cdaa8c216a575a6188a0bd1e2d11aa53b53acd4d899e1fe6406182a2b45393a241699691f233a71be24b9fb9a1c5d64cce1d094775bff887e8872163d052f4eb1492901812a11c554e7890b2085d5769ac2382a029ac25ed5450307efa604b7146011444aa9d216f1cfeed5498bfe8c62f617b16b04992b7e0bdc4642b8526d59dad8f347c8fc5850c351a6bab3d1964c71aff8d4510f8d447d6049ef670cc7d4e99e9ad92eb1642b31c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  data: "0x6a7612020000000000000000000000004d5f47fa6a74757f35c14fd3a6ef8e3c9bc514e80000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead00000000000000000000000000000000000000000000001b1c5b1ec7b28e937d0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3007c8a3ec7ec178d5c70f98f843817f4e46a96c6ca93f914d1cdaa8c216a575a6188a0bd1e2d11aa53b53acd4d899e1fe6406182a2b45393a241699691f233a71be24b9fb9a1c5d64cce1d094775bff887e8872163d052f4eb1492901812a11c554e7890b2085d5769ac2382a029ac25ed5450307efa604b7146011444aa9d216f1cfeed5498bfe8c62f617b16b04992b7e0bdc4642b8526d59dad8f347c8fc5850c351a6bab3d1964c71aff8d4510f8d447d6049ef670cc7d4e99e9ad92eb1642b31c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000008854ee49f84929db543565b539426f7d8f6716f1000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x9a8ba5c16fc8223df664b9a212baab8ba57b3074"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000008854ee49f84929db543565b539426f7d8f6716f1000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: shared-1
  call: "0xf7627118bc17f9c76d69df04978bb81b0313d0c2"
  fn: "getOwners()(address[])"
  is: ["0x3fb9dede1c8d0e3ffab9f43070f3073f25be5978", "0x8854ee49f84929db543565b539426f7d8f6716f1", "0xd58ce43722fefdb30669a73b1af922a0d7b33070", "0xbf24c17467598c7f82bd369b3b4aef633834a6fc", "0xbdb27287c7f06b981e90bf3ec898c8c1ba3bdad6"]
  says: "Safe 0xf7627118 has five of the same owners"
  for: [what, notes]
- id: shared-1-need
  call: "0xf7627118bc17f9c76d69df04978bb81b0313d0c2"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "and needs three signatures"
  for: [what, notes]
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
- who: "CPerezz:census-01a28342-ConfirmA, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: 3-of-5 Safe: four owners have nonce checks (min 1) and the fifth never signed; shared Safe 0xf7627118 has the same five owners, threshold 3; value equals the tool; mixed holds (owners 1.8-2.7%)."
  claims: "37a57cb16d9a8e332f9ec2be4a8f8784bed04cd85bc12d86f7f2f91c9bb0c586"
related: [safeproxy-f7627118-owner-ecdsa-keys]
---

## What happens

This Safe runs any transaction that three of its five owners sign. All five owners are ECDSA keys. A quantum attacker who derives three of them can take all it holds, above all 500 aEthWETH. Three of the same keys also open one more Safe.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0xd9db270c1b5e3bd161e8c8503c55ceabee709552#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0x9a8ba5c16fc8223df664b9a212baab8ba57b3074#readProxyContract) needs three of its five owners, none with code.
- In a simulation, three test keys in the owners' places make the Safe send all its [aEthWETH](https://etherscan.io/address/0x4d5f47fa6a74757f35c14fd3a6ef8e3c9bc514e8?a=0x9a8ba5c16fc8223df664b9a212baab8ba57b3074) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 3 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0x9a8ba5c16fc8223df664b9a212baab8ba57b3074: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 8 priced tokens = $2,194,144, of it $769,905 on deposit, net of debt
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: stETH $773k, aEthWETH $767k, cbBTC $319k, USDT $207k, WBTC $67k, USDC $59k.
- Shared keys: one forgery of three keys reaches these Safes too, with holdings from our list of 1 January where they are on it: 0xf7627118 (safeproxy-f7627118-owner-ecdsa-keys), $8.2M.
- Known keys: four of the five owners have signed on chain by the block. Three are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). The owner 0xbf24c174 paid in $3.0M; the owners took out $3.0M. Four former owners count as owners. Of what it holds today, 2 to 3% is the owners' by three ways of counting. The rest came from other accounts, the most from 0x61186271 ($9.3M), 0x0bf365ec ($5.9M), 0xf89d7b9c ($4.8M); nothing shows whose it is. So part is the owners' own and part isn't shown to be.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
