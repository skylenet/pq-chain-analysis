---
id: safeproxy-7750d037-owner-ecdsa-keys
format: 2
title: "Two forged owner keys can empty this 2-of-3 Safe"
status: candidate
severity: MEDIUM
justification: "Two forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  name: "SafeProxy"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x7750d037011dd06a450ae236432cfc3830d3777d#code
  proxy_of: "0xff51a5898e281db6dfc7855790607438df2ca44b"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1012366
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Use swapOwner to replace each ECDSA owner with a post-quantum signer contract that answers isValidSignature(bytes32,bytes)."
evidence_level: executed
checks:
- id: exec
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 147
  has: checkSignatures(msg.sender, txHash, signatures);
  says: execTransaction checks the owners' signatures over the transaction hash
  for: [what, justification]
- id: exec-call
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 180
  has: success = execute(to, value, data, operation,
  says: then it executes whatever call or delegatecall the owners signed
  for: [what, justification]
- id: ecdsa
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 336
  has: currentOwner = ecrecover(dataHash, uint8(v), r, s);
  says: an owner's signature is recovered with ECDSA
  for: [what, evidence-1, justification]
- id: ethsign
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 332
  has: currentOwner = ecrecover(keccak256(abi.encodePacked(
  says: an eth_sign signature is recovered with ECDSA too
  for: [evidence-1, notes]
- id: isowner
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 338
  has: owners[currentOwner] == address(0)
  says: each recovered or named address must be an owner
  for: [what, evidence-1, justification]
- id: approve
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 328
  has: if (executor != currentOwner && approvedHashes[currentOwner][dataHash] == 0)
  says: an owner also counts if it sends the transaction or approved the hash on-chain
  for: [notes]
- id: erc1271
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/Safe.sol
  line: 270
  has: ISignatureValidator(owner).isValidSignature(dataHash, contractSignature) != EIP1271_MAGIC_VALUE
  says: a contract owner is asked through isValidSignature(bytes32,bytes) with the full signature
  for: [action, justification, notes]
- id: magic
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/interfaces/ISignatureValidator.sol
  line: 7
  has: bytes4 internal constant EIP1271_MAGIC_VALUE = 0x1626ba7e;
  says: the answer it wants is the final ERC-1271 magic value
  for: [action, notes]
- id: magic-code
  bytecode: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  has: 631626ba7e
  says: the singleton's code holds the final ERC-1271 selector
  for: [action, notes]
- id: legacy-absent
  bytecode: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  has: 20c13b0b
  absent: true
  says: the singleton's code does not hold the legacy isValidSignature(bytes,bytes) value
  for: [action, notes]
- id: swap
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/base/OwnerManager.sol
  lines:
  - 90
  - 102
  has: owners[newOwner] = owners[oldOwner]; owners[prevOwner] = newOwner; owners[oldOwner] = address(0);
  says: swapOwner puts a new owner in place of an old one
  for: [action, justification]
- id: swap-auth
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/base/OwnerManager.sol
  line: 90
  has: function swapOwner(address prevOwner, address oldOwner, address newOwner) public override authorized
  says: swapOwner is authorized only
  for: [action]
- id: self
  source: '0xff51a5898e281db6dfc7855790607438df2ca44b'
  file: contracts/common/SelfAuthorized.sol
  line: 12
  has: if (msg.sender != address(this)) revertWithError("GS031");
  says: authorized functions run only when the Safe calls itself, that is through an owner-approved transaction
  for: [action, justification]
- id: threshold
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  fn: "getOwners()(address[])"
  is: ["0x792b714f3ec89b9a2751e54b8ee085175977401a", "0xa658127bc274b8b5e6fa6b0d8796d3a0548ca3ab", "0x9dbe6a6295e9ea868858e1ad9f5ffe52a32c0cbf"]
  says: "the three owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x792b714f3ec89b9a2751e54b8ee085175977401a"
  is: contract
  says: "this owner is itself a Safe"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0xa658127bc274b8b5e6fa6b0d8796d3a0548ca3ab"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x9dbe6a6295e9ea868858e1ad9f5ffe52a32c0cbf"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-need
  call: "0x792b714f3ec89b9a2751e54b8ee085175977401a"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "the signatures that Safe needs"
  for: [action, notes]
- id: owner-2-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xca5b9701298c0cd5836215acdb11564218b5d095268986e42848117ea06a9465000000000000000000000000000000000000000000000000000000000000001b9045803c1a94d901458bf70b52cfcf4b88f67b5099ddf651bb8353955604632a5111d7fde69c4cc35b198684c1c90e9aa093377b5613664197dacc8e73407176"
  is: "0x000000000000000000000000a658127bc274b8b5e6fa6b0d8796d3a0548ca3ab"
  says: "this owner's signature in a transaction the Safe ran, 0x678fd457, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0x9dbe6a6295e9ea868858e1ad9f5ffe52a32c0cbf"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  fn: "VERSION()(string)"
  is: "1.5.0"
  says: "the Safe runs version 1.5.0"
  for: [notes]
- id: singleton
  storage: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  slot: "0x0"
  is: "0x000000000000000000000000ff51a5898e281db6dfc7855790607438df2ca44b"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  fn: "nonce()(uint256)"
  is: 5
  says: "the Safe has run 5 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xaca92e438df0b2401ff60da7e4337b687a2435da"
  fn: "balanceOf(address)(uint256)"
  args: ["0x7750d037011dd06a450ae236432cfc3830d3777d"]
  is: 974687750000
  says: "the Safe holds 974,688 mUSD"
  for: [what, evidence-3]
- id: taken
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  data: "0x6a761202000000000000000000000000aca92e438df0b2401ff60da7e4337b687a2435da0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000e2efeac770000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082b866e9890a2f1a9f6a5fe9ebc74df22f69df63367fffe1daf0798ff0f39799e3170cd0a2f4fd073cf6044fbc14d5830fe84097cb16af4d96e39ebd37a461cd151c220956545e80e6a7594cf0194617032a4a209dd65525acb1af02078a290fcc5307d0cca36395e5f5397a074a0b344d3c786f7af2f22855c73ce9b568052b7dbe1c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x7750d037011dd06a450ae236432cfc3830d3777d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their signatures send all of the mUSD to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  data: "0x6a761202000000000000000000000000aca92e438df0b2401ff60da7e4337b687a2435da0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000e2efeac770000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082b866e9890a2f1a9f6a5fe9ebc74df22f69df63367fffe1daf0798ff0f39799e3170cd0a2f4fd073cf6044fbc14d5830fe84097cb16af4d96e39ebd37a461cd151c220956545e80e6a7594cf0194617032a4a209dd65525acb1af02078a290fcc5307d0cca36395e5f5397a074a0b344d3c786f7af2f22855c73ce9b568052b7dbe1c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  data: "0x6a761202000000000000000000000000aca92e438df0b2401ff60da7e4337b687a2435da0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000e2efeac770000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082b866e9890a2f1a9f6a5fe9ebc74df22f69df63367fffe1daf0798ff0f39799e3170cd0a2f4fd073cf6044fbc14d5830fe84097cb16af4d96e39ebd37a461cd151c220956545e80e6a7594cf0194617032a4a209dd65525acb1af02078a290fcc5307d0cca36395e5f5397a074a0b344d3c786f7af2f22855c73ce9b568052b7dbe1c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x7750d037011dd06a450ae236432cfc3830d3777d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000792b714f3ec89b9a2751e54b8ee085175977401a000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x7750d037011dd06a450ae236432cfc3830d3777d"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000792b714f3ec89b9a2751e54b8ee085175977401a000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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

This Safe runs any transaction that two of its three owners sign. Two owners are ECDSA keys, and one is itself a Safe. A quantum attacker who derives two of them can take all it holds, above all 974,688 mUSD.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0xff51a5898e281db6dfc7855790607438df2ca44b#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0x7750d037011dd06a450ae236432cfc3830d3777d#readProxyContract) needs two of its three owners; two are keys and one is itself a Safe.
- In a simulation, two test keys in the owners' places make the Safe send all its [mUSD](https://etherscan.io/address/0xaca92e438df0b2401ff60da7e4337b687a2435da?a=0x7750d037011dd06a450ae236432cfc3830d3777d) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 2 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes32,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 123 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0x7750d037011dd06a450ae236432cfc3830d3777d: verified, name SafeProxy
- value at block 26,740,000: 26.92 ETH + 3 priced tokens = $1,012,366
- An owner that is itself a Safe is not needed for the attack: the plain keys are enough. Its own owners have to swap their keys too, or the owners replace it.
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: USDC $498k, stETH $462k, ETH $41k, WETH $11k. `value.usd` doesn't count mUSD $974k. That price is DefiLlama's for the time of block 26,740,000 (2026-12-30 02:00 UTC).
- Known keys: two of the three owners have signed on chain by the block, one of them only in a transaction of this Safe. Two are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. No owner was ever removed. Of what it holds today, none is shown to be the owners'. The rest came from other accounts, the most from 0x22de0b5c ($999k), 0x8e34dfb6 ($500k), 0x7c0db279 ($460k). Nothing shows whose that is.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
