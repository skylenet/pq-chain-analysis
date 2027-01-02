---
id: gnosissafe-e79718fe-owner-ecdsa-keys
format: 2
title: "Two forged owner keys can empty this 2-of-6 Safe"
status: candidate
severity: MEDIUM
justification: "Two forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe79718fe76c718fe98a9a3d106fca773a40861a3#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 219842
  whose:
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
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  fn: "getOwners()(address[])"
  is: ["0x27425aa86c84d310864c2e03a564bea3e549fa92", "0xc534a745bffaf9466ed7b47fa23b0177b99a3e77", "0x80957b715ecaa9c10abe0594bf21d7a2d683a568", "0xb6d1621b770a088c16bfec22bad00f77d874d011", "0x541f3cc5772a64f2ba0a47e83236cce2f089b188", "0x3ba8e8e561798e5194c898f3a2303986a7d1e901"]
  says: "the six owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x27425aa86c84d310864c2e03a564bea3e549fa92"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0xc534a745bffaf9466ed7b47fa23b0177b99a3e77"
  is: contract
  says: "this owner is itself a Safe"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x80957b715ecaa9c10abe0594bf21d7a2d683a568"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0xb6d1621b770a088c16bfec22bad00f77d874d011"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0x541f3cc5772a64f2ba0a47e83236cce2f089b188"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-6
  code: "0x3ba8e8e561798e5194c898f3a2303986a7d1e901"
  is: contract
  says: "this owner is itself a Safe"
  for: [what, evidence-2, justification, notes]
- id: owner-2-need
  call: "0xc534a745bffaf9466ed7b47fa23b0177b99a3e77"
  fn: "getThreshold()(uint256)"
  is: 4
  says: "the signatures that Safe needs"
  for: [action, notes]
- id: owner-6-need
  call: "0x3ba8e8e561798e5194c898f3a2303986a7d1e901"
  fn: "getThreshold()(uint256)"
  is: 1
  says: "the signatures that Safe needs"
  for: [action, notes]
- id: owner-1-sent
  nonce: "0x27425aa86c84d310864c2e03a564bea3e549fa92"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0x80957b715ecaa9c10abe0594bf21d7a2d683a568"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-sent
  nonce: "0xb6d1621b770a088c16bfec22bad00f77d874d011"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0x541f3cc5772a64f2ba0a47e83236cce2f089b188"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  fn: "nonce()(uint256)"
  is: 498
  says: "the Safe has run 498 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0x163f8c2467924be0ae7b5347228cabf260318753"
  fn: "balanceOf(address)(uint256)"
  args: ["0xe79718fe76c718fe98a9a3d106fca773a40861a3"]
  is: 5438618603387781082775601
  says: "the Safe holds 5,438,619 WLD"
  for: [what, evidence-3]
- id: taken
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  data: "0x6a761202000000000000000000000000163f8c2467924be0ae7b5347228cabf2603187530000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000047fac1af208de93680031000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082b693adda75ac85aa04d6d914bf3424e5e2d36cd0db270b8770c125ff16468b2c0e4a06d295ccccc97c69037be7adac0d325337d15a6fc8f062c50eb9369e7f861b6fc0a48cb5ed63210bec4cd2b38e6eacfe653c139a00a36391662aa71ae6f7414e3d948cb8c5d41706cfcbdb1782c049319edefdcdc011aad98850948cb4e1da1b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xe79718fe76c718fe98a9a3d106fca773a40861a3":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their signatures send all of the WLD to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  data: "0x6a761202000000000000000000000000163f8c2467924be0ae7b5347228cabf2603187530000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000047fac1af208de93680031000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082b693adda75ac85aa04d6d914bf3424e5e2d36cd0db270b8770c125ff16468b2c0e4a06d295ccccc97c69037be7adac0d325337d15a6fc8f062c50eb9369e7f861b6fc0a48cb5ed63210bec4cd2b38e6eacfe653c139a00a36391662aa71ae6f7414e3d948cb8c5d41706cfcbdb1782c049319edefdcdc011aad98850948cb4e1da1b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  data: "0x6a761202000000000000000000000000163f8c2467924be0ae7b5347228cabf2603187530000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000047fac1af208de93680031000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082b693adda75ac85aa04d6d914bf3424e5e2d36cd0db270b8770c125ff16468b2c0e4a06d295ccccc97c69037be7adac0d325337d15a6fc8f062c50eb9369e7f861b6fc0a48cb5ed63210bec4cd2b38e6eacfe653c139a00a36391662aa71ae6f7414e3d948cb8c5d41706cfcbdb1782c049319edefdcdc011aad98850948cb4e1da1b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xe79718fe76c718fe98a9a3d106fca773a40861a3":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000027425aa86c84d310864c2e03a564bea3e549fa92000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xe79718fe76c718fe98a9a3d106fca773a40861a3"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000027425aa86c84d310864c2e03a564bea3e549fa92000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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

This Safe runs any transaction that two of its six owners sign. Four owners are ECDSA keys, and two are themselves Safes. A quantum attacker who derives two of them can take all it holds, above all 5,438,619 WLD.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0xd9db270c1b5e3bd161e8c8503c55ceabee709552#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0xe79718fe76c718fe98a9a3d106fca773a40861a3#readProxyContract) needs two of its six owners; four are keys and two are themselves Safes.
- In a simulation, two test keys in the owners' places make the Safe send all its [WLD](https://etherscan.io/address/0x163f8c2467924be0ae7b5347228cabf260318753?a=0xe79718fe76c718fe98a9a3d106fca773a40861a3) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 2 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0xe79718fe76c718fe98a9a3d106fca773a40861a3: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.01 ETH + 5 priced tokens = $219,842
- An owner that is itself a Safe is not needed for the attack: the plain keys are enough. Its own owners have to swap their keys too, or the owners replace it.
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: USDT $217k, USDC $2k. `value.usd` doesn't count WLD $1.30M, SAFE $14k. Those prices are DefiLlama's for the time of block 26,740,000 (2026-12-30 02:00 UTC).
- Known keys: four of the six owners have signed on chain by the block. Two are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. 0x59a0f983, a wallet contract tied to the owners, paid in $199.0M; where that came from isn't read, so it doesn't count as theirs. Four former owners count as owners. Of what it holds today, none is shown to be the owners'. The rest came from other accounts, the most from 0x59a0f983 ($196.0M), 0x4c192902 ($1.5M), 0xc4151dd1 ($1.1M). Nothing shows whose that is.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
