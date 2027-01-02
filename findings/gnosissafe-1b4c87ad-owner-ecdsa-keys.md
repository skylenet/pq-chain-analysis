---
id: gnosissafe-1b4c87ad-owner-ecdsa-keys
format: 2
title: "Two forged owner keys can empty this 2-of-8 Safe"
status: confirmed
severity: MEDIUM
justification: "Two forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b#code
  proxy_of: "0x34cfac646f301356faa8b21e94227e3583fe3f5f"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1379335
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
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 797
  - 800
  has: checkSignatures(txHash, txHashData, signatures, true);
  says: execTransaction checks the owners' signatures before executing the call
  for: [what, justification]
- id: ecdsa
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 911
  has: currentOwner = ecrecover(dataHash, v, r, s);
  says: an owner's approval is recovered with ECDSA
  for: [what, evidence-1, justification]
- id: ecdsa-prefixed
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 908
  has: currentOwner = ecrecover(keccak256(abi.encodePacked(
  says: an eth_sign approval is also recovered with ECDSA
  for: [evidence-1, notes]
- id: owner-match
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 913
  - 916
  has: currentOwner > lastOwner && owners[currentOwner] != address(0)
  says: each recovered address must be a distinct owner
  for: [what, evidence-1, justification]
- id: legacy-magic
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 583
  has: EIP1271_MAGIC_VALUE = 0x20c13b0b;
  says: a contract owner must answer the legacy ERC-1271 magic value 0x20c13b0b
  for: [action, notes]
- id: legacy-bytes
  bytecode: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  has: 20c13b0b
  says: the singleton's code holds the legacy isValidSignature(bytes,bytes) selector and magic value
  for: [action, notes]
- id: no-final
  selector: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  fn: isValidSignature(bytes32,bytes)
  absent: true
  says: the singleton's code never uses the final ERC-1271 selector 0x1626ba7e
  for: [action, notes]
- id: approve
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 950
  - 954
  has: approvedHashes[msg.sender][hashToApprove] = 1;
  says: an owner can approve a transaction hash by calling approveHash from its own account
  for: [notes]
- id: erc1271
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 895
  has: ISignatureValidator(currentOwner).isValidSignature(data, contractSignature) == EIP1271_MAGIC_VALUE
  says: a contract owner's approval is asked through ERC-1271
  for: [action, justification, notes]
- id: swap
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 392
  - 408
  has: owners[prevOwner] = newOwner;
  says: swapOwner replaces an owner with a new address
  for: [action, justification]
- id: self-only
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  lines:
  - 392
  - 394
  has: authorized
  says: swapOwner carries the authorized modifier
  for: [action, justification]
- id: authorized
  source: '0x34cfac646f301356faa8b21e94227e3583fe3f5f'
  file: GnosisSafe.sol
  line: 7
  has: require(msg.sender == address(this)
  says: the authorized modifier admits only the Safe itself, so a transaction the owners approve
  for: [action, justification]
- id: threshold
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  fn: "getOwners()(address[])"
  is: ["0x44188677d0de796c5996a73f6353bb32d3f9d7ed", "0x5bbc255797a26e5b5a50b46a9912958a181452a1", "0x53233d3c3eba216a60ccdb4a0190c22dbf9b36cf", "0xbd9e6ab2d9046d2ec8d609c974a8cde841b354ec", "0xf1b72c5b67ad4f92e441e3b73b1bf10fa820327b", "0x4ae960e66d07fee9e6b48450d211e3a7c3edacd3", "0x800e19fd8aa5194e228f39e563c6221b259da64c", "0x63d1685a3bd7557ef4c134d7a38050c83f53db61"]
  says: "the eight owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x44188677d0de796c5996a73f6353bb32d3f9d7ed"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0x5bbc255797a26e5b5a50b46a9912958a181452a1"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0x53233d3c3eba216a60ccdb4a0190c22dbf9b36cf"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0xbd9e6ab2d9046d2ec8d609c974a8cde841b354ec"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0xf1b72c5b67ad4f92e441e3b73b1bf10fa820327b"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-6
  code: "0x4ae960e66d07fee9e6b48450d211e3a7c3edacd3"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-7
  code: "0x800e19fd8aa5194e228f39e563c6221b259da64c"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-8
  code: "0x63d1685a3bd7557ef4c134d7a38050c83f53db61"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-sent
  nonce: "0x44188677d0de796c5996a73f6353bb32d3f9d7ed"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-2-sent
  nonce: "0x5bbc255797a26e5b5a50b46a9912958a181452a1"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0x53233d3c3eba216a60ccdb4a0190c22dbf9b36cf"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-sent
  nonce: "0xbd9e6ab2d9046d2ec8d609c974a8cde841b354ec"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0xf1b72c5b67ad4f92e441e3b73b1bf10fa820327b"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-6-sent
  nonce: "0x4ae960e66d07fee9e6b48450d211e3a7c3edacd3"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-7-sent
  nonce: "0x800e19fd8aa5194e228f39e563c6221b259da64c"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-8-sent
  nonce: "0x63d1685a3bd7557ef4c134d7a38050c83f53db61"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  fn: "VERSION()(string)"
  is: "1.1.1"
  says: "the Safe runs version 1.1.1"
  for: [notes]
- id: singleton
  storage: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  slot: "0x0"
  is: "0x00000000000000000000000034cfac646f301356faa8b21e94227e3583fe3f5f"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  fn: "nonce()(uint256)"
  is: 2638
  says: "the Safe has run 2,638 transactions, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xca11bde05977b3631167028862be2a173976ca11"
  fn: "getEthBalance(address)(uint256)"
  args: ["0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"]
  is: 890925355358177738881
  says: "the Safe holds 891 ETH"
  for: [what, evidence-3]
- id: taken
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  data: "0x6a761202000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000304c12b25f98d840810000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000016000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082f12f32c05168153034c1071c1fa0ca2155d20e9d65ae87bd17cd9c083eed8e5a1af003927c45891ae7d29efb61a10edcb52f588034d2db1b1d76211381c441d11c680b18d0d96f2cec6177a7d8cda59f07163ed110e860c504647067656edd786b6aa7ce28440f723567495e05aed260b828b71311f604557105dc970b95e3161c1b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their signatures send all of the ETH to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  data: "0x6a761202000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000304c12b25f98d840810000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000016000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082f12f32c05168153034c1071c1fa0ca2155d20e9d65ae87bd17cd9c083eed8e5a1af003927c45891ae7d29efb61a10edcb52f588034d2db1b1d76211381c441d11c680b18d0d96f2cec6177a7d8cda59f07163ed110e860c504647067656edd786b6aa7ce28440f723567495e05aed260b828b71311f604557105dc970b95e3161c1b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  data: "0x6a761202000000000000000000000000000000000000000000000000000000000000dead0000000000000000000000000000000000000000000000304c12b25f98d840810000000000000000000000000000000000000000000000000000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000016000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082f12f32c05168153034c1071c1fa0ca2155d20e9d65ae87bd17cd9c083eed8e5a1af003927c45891ae7d29efb61a10edcb52f588034d2db1b1d76211381c441d11c680b18d0d96f2cec6177a7d8cda59f07163ed110e860c504647067656edd786b6aa7ce28440f723567495e05aed260b828b71311f604557105dc970b95e3161c1b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000044188677d0de796c5996a73f6353bb32d3f9d7ed000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000044188677d0de796c5996a73f6353bb32d3f9d7ed000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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
  note: "tools/verify_card.py, another model, from --prepare: 2-of-8 Safe 1.1.1: all eight owners plain and exposed (nonce checks pass); value $1,379,335 equals the tool; mixed holds (owners 11-49%, a $73.5M payer untied); run and swap checks pass."
  claims: "b19d4a24b3664fb161da0f5cfdfa0b0edd1abc2de3e5b1eee34c2f3e0c5a4e6f"
related: []
---

## What happens

This Safe runs any transaction that two of its eight owners sign. All eight owners are ECDSA keys. A quantum attacker who derives two of them can take all it holds, above all 891 ETH.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0x34cfac646f301356faa8b21e94227e3583fe3f5f#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b#readProxyContract) needs two of its eight owners, none with code.
- In a simulation, two test keys in the owners' places make the Safe send all its [ETH](https://etherscan.io/address/0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 2 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 170 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x34cfac646f301356faa8b21e94227e3583fe3f5f
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify for 0x1b4c87add7a98d28910a0e1ab616d71aa4b4ce8b: verified, name Proxy
- Sourcify for 0x34cfac646f301356faa8b21e94227e3583fe3f5f: verified, name GnosisSafe
- value at block 26,740,000: 890.93 ETH + 5 priced tokens = $1,379,335
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: ETH $1.37M, LINK $7k.
- Known keys: eight of the eight owners have signed on chain by the block. Two are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. 0xa9e5c25a paid in $11.1M, and gave an owner most of its ETH before that owner ran the Safe. 0xce9b9ecb paid in $2.4M, and gave an owner most of its ETH before that owner ran the Safe. 0x2532dc2d, a wallet contract tied to the owners, paid in $6.1M; where that came from isn't read, so it doesn't count as theirs. Six former owners count as owners. Of what it holds today, 11 to 49% is the owners' by three ways of counting. The rest came from other accounts, the most from 0x27158157 ($73.5M), 0xbea6c5de ($11.0M), 0x5041ed75 ($9.4M); nothing shows whose it is. So part is the owners' own and part isn't shown to be.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
