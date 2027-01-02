---
id: gnosissafe-5e8c9735-owner-ecdsa-keys
format: 2
title: "Two forged owner keys can empty this 2-of-3 Safe"
status: confirmed
severity: MEDIUM
justification: "Two forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d#code
  proxy_of: "0xd9db270c1b5e3bd161e8c8503c55ceabee709552"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1482545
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
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  fn: "getOwners()(address[])"
  is: ["0xaa965eadb8a10129dbe20878f099e29834753e8e", "0xdca62697f1756b7edef315c954de5698ba01d939", "0xe95c33898a1e494f6b6e8277fb2e725a57f4b894"]
  says: "the three owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0xaa965eadb8a10129dbe20878f099e29834753e8e"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0xdca62697f1756b7edef315c954de5698ba01d939"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0xe95c33898a1e494f6b6e8277fb2e725a57f4b894"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-sent
  nonce: "0xaa965eadb8a10129dbe20878f099e29834753e8e"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-2-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x4333f6da941dd8d915212a0a0e21ecb5a402b97c6ab362b506c65950ba40ecd8000000000000000000000000000000000000000000000000000000000000001cc3d630f77cdb1d3aee765d9e97fe9d30f4b8452456e45bf3548042c18d14e4836c99c6cde216ba1aa20b6dd1176be1e5e8451b429553fa9ffd1d605258fc6e1d"
  is: "0x000000000000000000000000dca62697f1756b7edef315c954de5698ba01d939"
  says: "this owner's signature in a transaction the Safe ran, 0x576c4fc1, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-3-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x4333f6da941dd8d915212a0a0e21ecb5a402b97c6ab362b506c65950ba40ecd8000000000000000000000000000000000000000000000000000000000000001b3fc2e43bf7dbb80a2227ec7c6ad75154a534a24313ac29c64dfd7ad1f28d292a6a006575eea14f18e70748c1953bbaf28139809476a36c7905a9cfee3c0cb74f"
  is: "0x000000000000000000000000e95c33898a1e494f6b6e8277fb2e725a57f4b894"
  says: "this owner's signature in a transaction the Safe ran, 0x576c4fc1, shows its public key"
  for: [what, evidence-2, notes]
- id: version
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  fn: "VERSION()(string)"
  is: "1.3.0"
  says: "the Safe runs version 1.3.0"
  for: [notes]
- id: singleton
  storage: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  slot: "0x0"
  is: "0x000000000000000000000000d9db270c1b5e3bd161e8c8503c55ceabee709552"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  fn: "nonce()(uint256)"
  is: 6
  says: "the Safe has run 6 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0x7f39c581f595b53c5cb19bd0b3f8da6c935e2ca0"
  fn: "balanceOf(address)(uint256)"
  args: ["0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"]
  is: 415221241790766621055
  says: "the Safe holds 415 wstETH"
  for: [what, evidence-3]
- id: taken
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  data: "0x6a7612020000000000000000000000007f39c581f595b53c5cb19bd0b3f8da6c935e2ca00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000016825a2f78e739a17f00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008239884279d1b1e7cc42a6ca55069763e734a767ae3f40286df030da5cc27049501c20c38c3d7f4e54de423b90a62780949007f4412af3959c2b133a4fed6f99d81b83d628f406681ee6f2122be404829f372ec0d3c8481237441b885d8bd59500d424f594ac502c21f5e0de88caf3d1b75ae19b55d11e7d544b3e923214a994ca801b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their signatures send all of the wstETH to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  data: "0x6a7612020000000000000000000000007f39c581f595b53c5cb19bd0b3f8da6c935e2ca00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000016825a2f78e739a17f00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008239884279d1b1e7cc42a6ca55069763e734a767ae3f40286df030da5cc27049501c20c38c3d7f4e54de423b90a62780949007f4412af3959c2b133a4fed6f99d81b83d628f406681ee6f2122be404829f372ec0d3c8481237441b885d8bd59500d424f594ac502c21f5e0de88caf3d1b75ae19b55d11e7d544b3e923214a994ca801b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  data: "0x6a7612020000000000000000000000007f39c581f595b53c5cb19bd0b3f8da6c935e2ca00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000016825a2f78e739a17f00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008239884279d1b1e7cc42a6ca55069763e734a767ae3f40286df030da5cc27049501c20c38c3d7f4e54de423b90a62780949007f4412af3959c2b133a4fed6f99d81b83d628f406681ee6f2122be404829f372ec0d3c8481237441b885d8bd59500d424f594ac502c21f5e0de88caf3d1b75ae19b55d11e7d544b3e923214a994ca801b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000aa965eadb8a10129dbe20878f099e29834753e8e000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000aa965eadb8a10129dbe20878f099e29834753e8e000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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
- who: "CPerezz:census-01a28342-ConfirmA, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: 2-of-3 Safe: owner-1 nonce 16, owners 2 and 3 backed by ecrecover (v28, v27) of their signatures in 0x576c4fc1; value $1,482,545 equals the tool; mixed holds (owners 14-46%)."
  claims: "32ce1d280944cf991e3aebdb83614a994f15d9a4ae163b30faf13d4c3c7697f8"
related: []
---

## What happens

This Safe runs any transaction that two of its three owners sign. All three owners are ECDSA keys. A quantum attacker who derives two of them can take all it holds, above all 415 wstETH.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0xd9db270c1b5e3bd161e8c8503c55ceabee709552#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d#readProxyContract) needs two of its three owners, none with code.
- In a simulation, two test keys in the owners' places make the Safe send all its [wstETH](https://etherscan.io/address/0x7f39c581f595b53c5cb19bd0b3f8da6c935e2ca0?a=0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 2 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xd9db270c1b5e3bd161e8c8503c55ceabee709552
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0x5e8c9735a3eb81b3b6c2d40567c0eb1316025d6d: verified, name GnosisSafeProxy
- Sourcify for 0xd9db270c1b5e3bd161e8c8503c55ceabee709552: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 2 priced tokens = $1,482,545
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: wstETH $797k, WBTC $685k.
- Known keys: three of the three owners have signed on chain by the block, two of them only in a transaction of this Safe. Two are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. 0x50db6300 paid in $690k, and gave an owner most of its ETH before that owner ran the Safe. No owner was ever removed. Of what it holds today, 14 to 46% is the owners' by three ways of counting. The rest came from other accounts, the most from 0xf786219c ($925k), 0x3b9e71ef ($237k); nothing shows whose it is. So part is the owners' own and part isn't shown to be.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
