---
id: safe-30bcdc42-owner-ecdsa-keys
format: 2
title: "Three forged owner keys can empty this 3-of-6 Safe"
status: candidate
severity: MEDIUM
justification: "Three forged owner keys move all it holds; its owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x30bcdc42bb43776c4bcb6d86dbc727890c96306f#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 1362041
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
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-2, justification, action, notes]
- id: owners
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  fn: "getOwners()(address[])"
  is: ["0x1caea8478ec9c41cd5ddf3a7b67d86bec0c48d03", "0xd05565b7a0e7305316f1c6dc7740f3014b821c02", "0xbd750a1f2f9b3d278edad69b1f2d2d2a4262eeb0", "0xa4367102afcb61c23fdccbac8de7791a51170a75", "0xc42e1cdec13ee671d1e043f8d6ec0c5357104b91", "0x89216f361389305b5ce138e84deb377979c27760"]
  says: "the six owners"
  for: [what, evidence-2, justification, action, notes]
- id: owner-1
  code: "0x1caea8478ec9c41cd5ddf3a7b67d86bec0c48d03"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-2
  code: "0xd05565b7a0e7305316f1c6dc7740f3014b821c02"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-3
  code: "0xbd750a1f2f9b3d278edad69b1f2d2d2a4262eeb0"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-4
  code: "0xa4367102afcb61c23fdccbac8de7791a51170a75"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-5
  code: "0xc42e1cdec13ee671d1e043f8d6ec0c5357104b91"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-6
  code: "0x89216f361389305b5ce138e84deb377979c27760"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-2, justification, notes]
- id: owner-1-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0x056d6bb1d6c8272b7d4938b4dc4fcb0f0163330a851b73974d64e5c982c004f7000000000000000000000000000000000000000000000000000000000000001c7eb9fb31d689958f43faf4a434662e9e73da194bde4d154622f2757562b8015a6d73be03336943e105df5251017aaacc547402eab0c240a6b6ebbc0f9269f398"
  is: "0x0000000000000000000000001caea8478ec9c41cd5ddf3a7b67d86bec0c48d03"
  says: "this owner's signature in a transaction the Safe ran, 0xe1d42a6b, shows its public key"
  for: [what, evidence-2, notes]
- id: owner-2-sent
  nonce: "0xd05565b7a0e7305316f1c6dc7740f3014b821c02"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-3-sent
  nonce: "0xbd750a1f2f9b3d278edad69b1f2d2d2a4262eeb0"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-4-sent
  nonce: "0xa4367102afcb61c23fdccbac8de7791a51170a75"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-5-sent
  nonce: "0xc42e1cdec13ee671d1e043f8d6ec0c5357104b91"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: owner-6-sent
  nonce: "0x89216f361389305b5ce138e84deb377979c27760"
  min: 1
  says: "this owner has sent transactions, so its public key is known"
  for: [what, evidence-2, notes]
- id: version
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: nonce
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  fn: "nonce()(uint256)"
  is: 1
  says: "the Safe has run 1 transaction, so its owners act"
  for: [action, notes]
- id: no-modules
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: holds
  call: "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
  fn: "balanceOf(address)(uint256)"
  args: ["0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"]
  is: 1126043825678
  says: "the Safe holds 1,126,044 USDC"
  for: [what, evidence-3]
- id: taken
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000001062d71360e0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39c38b3088fc5bf9400b9994c96f3ffada7374e385ef0570cd7734babcb70409c49b02a1ff8365e385f585f0abfbfaf7ec474d0f29bf7ff3b50662b26291d33371cb37abc13f384efcc758e2fb297ae5f5520d4d46f194d44b942970b1756336c0f444f9bbb678a9f7311ff64f050214f7b60210303b8c9851c539502d6cae3d2241c8e7fcad9da84680318b38c83c2a1147eb492c519f02b2f4fff65f67877a0bc1e54044e4c751ce2f2841a7d499cc652e0a900b0ee656fda2b2477e3fc62bff4a41b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their signatures send all of the USDC to a stranger"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000001062d71360e0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39c38b3088fc5bf9400b9994c96f3ffada7374e385ef0570cd7734babcb70409c49b02a1ff8365e385f585f0abfbfaf7ec474d0f29bf7ff3b50662b26291d33371cb37abc13f384efcc758e2fb297ae5f5520d4d46f194d44b942970b1756336c0f444f9bbb678a9f7311ff64f050214f7b60210303b8c9851c539502d6cae3d2241c8e7fcad9da84680318b38c83c2a1147eb492c519f02b2f4fff65f67877a0bc1e54044e4c751ce2f2841a7d499cc652e0a900b0ee656fda2b2477e3fc62bff4a41b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same call is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  data: "0x6a761202000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c00000000000000000000000000000000000000000000000000000000000000044a9059cbb000000000000000000000000000000000000000000000000000000000000dead000000000000000000000000000000000000000000000000000001062d71360e0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c39c38b3088fc5bf9400b9994c96f3ffada7374e385ef0570cd7734babcb70409c49b02a1ff8365e385f585f0abfbfaf7ec474d0f29bf7ff3b50662b26291d33371cb37abc13f384efcc758e2fb297ae5f5520d4d46f194d44b942970b1756336c0f444f9bbb678a9f7311ff64f050214f7b60210303b8c9851c539502d6cae3d2241c8e7fcad9da84680318b38c83c2a1147eb492c519f02b2f4fff65f67877a0bc1e54044e4c751ce2f2841a7d499cc652e0a900b0ee656fda2b2477e3fc62bff4a41b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: swap-run
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000001caea8478ec9c41cd5ddf3a7b67d86bec0c48d03000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x30bcdc42bb43776c4bcb6d86dbc727890c96306f"
  data: "0xe318b52b00000000000000000000000000000000000000000000000000000000000000010000000000000000000000001caea8478ec9c41cd5ddf3a7b67d86bec0c48d03000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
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

This Safe runs any transaction that three of its six owners sign. All six owners are ECDSA keys. A quantum attacker who derives three of them can take all it holds, above all 1,126,044 USDC.

## Evidence

- [checkNSignatures](https://etherscan.io/address/0x41675c099f32341bf84bfc5382af534df5c7461a#code) recovers each owner's signature with ECDSA and then asks only whether that address is an owner.
- [This Safe](https://etherscan.io/address/0x30bcdc42bb43776c4bcb6d86dbc727890c96306f#readProxyContract) needs three of its six owners, none with code.
- In a simulation, three test keys in the owners' places make the Safe send all its [USDC](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48?a=0x30bcdc42bb43776c4bcb6d86dbc727890c96306f) to a stranger; with its real owners it refuses the same call.

## Reviewer notes

### Mechanism

execTransaction hashes the call with the Safe's nonce, has checkNSignatures count 3 valid owner approvals, then runs any call or delegatecall. An ordinary signature is recovered with ecrecover, and the address only has to be an owner; the owner's own account is never asked. A contract owner is asked through isValidSignature(bytes,bytes), but only when the submitter picks that form.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- not a proxy: a DELEGATECALL opcode or an upgrade selector is present; upgradeable left empty
- owner() and admin() at block 26,740,000: no answer
- Sourcify and Etherscan (a Similar Match only) for 0x30bcdc42bb43776c4bcb6d86dbc727890c96306f: not verified; Etherscan shows only a Similar Match of 0xbe6e7581935360ae1a562d4702c318e0978c932f, a lead
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.03 ETH + 2 priced tokens = $1,362,041
- No module and no guard at the block, so no other key set moves the money.
- What it holds, read for every token it ever received and for positions in the main lending, staking and pool contracts: USDC $1.13M, USDT $236k.
- Known keys: six of the six owners have signed on chain by the block, one of them only in a transaction of this Safe. Three are needed.
- The simulation writes test keys into the owner list and changes nothing else.
- Whose money: read from Etherscan's full lists up to block 26,740,000, by full address, not re-run here (table: check who-paid). No owner paid in. No owner was ever removed. Of what it holds today, none is shown to be the owners'. The rest came from other accounts, the most from 0x9ec6cac9 ($616k), 0x439b5e3b ($496k), 0x7c0dffae ($250k). Nothing shows whose that is.

### Questions

- Whose money is it: the owners' own, or deposits of other people? The chain does not show it. The rating does not depend on it, because the owners can change the signers.

### History

- 2027-01-01: filed for #6610, from the search of contracts by what they hold (#209).
