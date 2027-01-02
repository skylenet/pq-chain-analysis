---
id: safe-ce6827bf-owner-ecdsa-keys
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
  address: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xce6827bf7bd704358bbbf8224d466d6c7d3be482#code
  proxy_of: "0xff51a5898e281db6dfc7855790607438df2ca44b"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1797698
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
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  fn: "getOwners()(address[])"
  is: ["0x54326df446a6b9077322fb82da8e949fa6ef6214", "0x49deec0c59d3def2d649570a9b28c9cf28212352", "0x7cdf153ead62a5d89ec1c791dfe1db5874ac02bf"]
  says: "the three owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x54326df446a6b9077322fb82da8e949fa6ef6214"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0x49deec0c59d3def2d649570a9b28c9cf28212352"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x7cdf153ead62a5d89ec1c791dfe1db5874ac02bf"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x710f434e11dcc968249006e5f7ea05781ae1d04e6cbb0bfcbf7944bd05f729d2000000000000000000000000000000000000000000000000000000000000001c9e90bfcccaf50c24d1795436d44b8164cac26f97a73781e50db06c2683bc61ae62b555161f8eca9e9ccfe10d8ff5271e5ecffca350165fe3007c66d5a8db56a6"
  is: "0x00000000000000000000000054326df446a6b9077322fb82da8e949fa6ef6214"
  says: "this owner's signature in a transaction the Safe ran, 0x16903894, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-3-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x710f434e11dcc968249006e5f7ea05781ae1d04e6cbb0bfcbf7944bd05f729d2000000000000000000000000000000000000000000000000000000000000001bdfa01853a9489bedd3de60f7fd9295df826bdb8d39ac94558ca03cace3aad7c41dfe83938d9df630f9ce055ab8aaad6b67268d57a2eaedcfd5168e94b763fb02"
  is: "0x0000000000000000000000007cdf153ead62a5d89ec1c791dfe1db5874ac02bf"
  says: "this owner's signature in a transaction the Safe ran, 0x16903894, shows its public key"
  for: [what, evidence-2, notes]
- id: version
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  fn: "VERSION()(string)"
  is: "1.5.0"
  says: "the Safe runs version 1.5.0"
  for: [notes]
- id: singleton
  storage: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  slot: "0x0"
  is: "0x000000000000000000000000ff51a5898e281db6dfc7855790607438df2ca44b"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  fn: "nonce()(uint256)"
  is: 11
  says: "the Safe has run 11 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
  fn: "balanceOf(address)(uint256)"
  args: ["0xce6827bf7bd704358bbbf8224d466d6c7d3be482"]
  is: 741194233880
  says: "the Safe holds 741,194 USDC"
  for: [what, evidence-3]
- id: taken
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000ac929e7818000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082cdb7f2dc9d20be9914af78e23f6d4e2978314fef3e5d89094fbe1e85c35204b36438480373de1c2ed8c5e3350cb860c3c0785f9ce5c85cbfbf8368416f6d90f81b56c4947b51c8d4607aa8664e008133a1e3ec1f663adc64718c0431b21514460c66a30f3697b77a59e2700448c34e088e9a721d5dccd2bbf4a1adb555787d50411c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xce6827bf7bd704358bbbf8224d466d6c7d3be482":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their signatures send all of the USDC to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000ac929e7818000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082cdb7f2dc9d20be9914af78e23f6d4e2978314fef3e5d89094fbe1e85c35204b36438480373de1c2ed8c5e3350cb860c3c0785f9ce5c85cbfbf8368416f6d90f81b56c4947b51c8d4607aa8664e008133a1e3ec1f663adc64718c0431b21514460c66a30f3697b77a59e2700448c34e088e9a721d5dccd2bbf4a1adb555787d50411c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000000ac929e7818000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082cdb7f2dc9d20be9914af78e23f6d4e2978314fef3e5d89094fbe1e85c35204b36438480373de1c2ed8c5e3350cb860c3c0785f9ce5c85cbfbf8368416f6d90f81b56c4947b51c8d4607aa8664e008133a1e3ec1f663adc64718c0431b21514460c66a30f3697b77a59e2700448c34e088e9a721d5dccd2bbf4a1adb555787d50411c000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xce6827bf7bd704358bbbf8224d466d6c7d3be482":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000054326df446a6b9077322fb82da8e949fa6ef6214000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xce6827bf7bd704358bbbf8224d466d6c7d3be482"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000054326df446a6b9077322fb82da8e949fa6ef6214000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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

This Safe runs any transaction that two of its three owners sign. All three owners are ECDSA keys. A quantum attacker who derives two of them can take all it holds, above all 741,194 USDC.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0xff51a5898e281db6dfc7855790607438df2ca44b#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0xce6827bf7bd704358bbbf8224d466d6c7d3be482#readProxyContract) needs two of its three owners, none with code.
- In a simulation, two test keys in the owners' places make the Safe send all its [USDC](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48?a=0xce6827bf7bd704358bbbf8224d466d6c7d3be482) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 2 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes32,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0xff51a5898e281db6dfc7855790607438df2ca44b
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0xce6827bf7bd704358bbbf8224d466d6c7d3be482: verified, name GnosisSafeProxy
- Sourcify for 0xff51a5898e281db6dfc7855790607438df2ca44b: verified, name Safe
- value at block 26,740,000: 29.70 ETH + 6 priced tokens = $1,797,698
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: USDC $741k, cbBTC $326k, LINK $264k, wstETH $231k, XAUt $145k, ETH $46k.
- Known keys: two of the three owners have signed on chain by the block, two of them only in a transaction of this Safe. Two are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. No owner was ever removed. Of what it holds today, none is shown to be the owners'. The rest came from other accounts, the most from 0xd8ecd7cb ($1.9M), 0xab8f5092 ($231k). Nothing shows whose that is.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
