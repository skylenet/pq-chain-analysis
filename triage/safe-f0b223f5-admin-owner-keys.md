---
id: safe-f0b223f5-admin-owner-keys
format: 2
title: "Three forged keys can mint Ripio's token RPC and replace its code"
status: candidate
severity: MEDIUM
justification: "Three forged keys mint RPC at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xf0b223f5ff6702e273a50390e2435c1666c02cd7#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 68
  whose: operator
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
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  fn: "getOwners()(address[])"
  is: ["0x23cec92f92bde95e401f0a2b50b072a6069dfbd5", "0x5b72e13f78feb8f5b44392f2e32940d4f37fa313", "0x00a74411ddbc50c04353543d5d3f4296936da645", "0x5ca3f8eeba12d83408fc097c2dad79212456f20f", "0x9850b4f631f1cae37bb1c42c8004ffc2cd31dcbe", "0xf637b10647e2d0fd00c6a0b70d9e85bf6ea0327f", "0xf7104ad39080c53e2c8c74a34c34e622d8abe2c5"]
  says: "the seven owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0x23cec92f92bde95e401f0a2b50b072a6069dfbd5"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-1-sent
  nonce: "0x23cec92f92bde95e401f0a2b50b072a6069dfbd5"
  min: 34
  says: "this key has sent 34 transactions, so its public key is known"
  for: [what, notes]
- id: owner-2
  code: "0x5b72e13f78feb8f5b44392f2e32940d4f37fa313"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2-sent
  nonce: "0x5b72e13f78feb8f5b44392f2e32940d4f37fa313"
  min: 87
  says: "this key has sent 87 transactions, so its public key is known"
  for: [what, notes]
- id: owner-3
  code: "0x00a74411ddbc50c04353543d5d3f4296936da645"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x00a74411ddbc50c04353543d5d3f4296936da645"
  min: 5
  says: "this key has sent 5 transactions, so its public key is known"
  for: [what, notes]
- id: owner-4
  code: "0x5ca3f8eeba12d83408fc097c2dad79212456f20f"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4-sent
  nonce: "0x5ca3f8eeba12d83408fc097c2dad79212456f20f"
  min: 206
  says: "this key has sent 206 transactions, so its public key is known"
  for: [what, notes]
- id: owner-5
  code: "0x9850b4f631f1cae37bb1c42c8004ffc2cd31dcbe"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0x9850b4f631f1cae37bb1c42c8004ffc2cd31dcbe"
  min: 35
  says: "this key has sent 35 transactions, so its public key is known"
  for: [what, notes]
- id: owner-6
  code: "0xf637b10647e2d0fd00c6a0b70d9e85bf6ea0327f"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-6-sent
  nonce: "0xf637b10647e2d0fd00c6a0b70d9e85bf6ea0327f"
  min: 167
  says: "this key has sent 167 transactions, so its public key is known"
  for: [what, notes]
- id: owner-7
  code: "0xf7104ad39080c53e2c8c74a34c34e622d8abe2c5"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-7-sent
  nonce: "0xf7104ad39080c53e2c8c74a34c34e622d8abe2c5"
  min: 4
  says: "this key has sent 4 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  fn: "nonce()(uint256)"
  is: 41
  says: "the Safe has run 41 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000023cec92f92bde95e401f0a2b50b072a6069dfbd5000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  data: "0xe318b52b000000000000000000000000000000000000000000000000000000000000000100000000000000000000000023cec92f92bde95e401f0a2b50b072a6069dfbd5000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0xed025a9fe4b30bcd68460bca42583090c2266468"
  fn: "symbol()(string)"
  is: "RPC"
  says: "the token is RPC"
  for: [what, notes]
- id: token-name
  call: "0xed025a9fe4b30bcd68460bca42583090c2266468"
  fn: "name()(string)"
  is: "Ripio Coin"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0xed025a9fe4b30bcd68460bca42583090c2266468"
  fn: "totalSupply()(uint256)"
  is: 9993921005000000000000000000
  says: "9,993,921,005 RPC exist"
  for: [what, notes]
- id: admin
  call: "0xed025a9fe4b30bcd68460bca42583090c2266468"
  fn: "hasRole(bytes32,address)(bool)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000000", "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"]
  is: true
  says: "this Safe is an admin of RPC"
  for: [what, evidence-2, justification, notes]
- id: role-admin
  call: "0xed025a9fe4b30bcd68460bca42583090c2266468"
  fn: "getRoleAdmin(bytes32)(bytes32)"
  args: ["0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6"]
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: "and that admin names its minters"
  for: [what, evidence-2, notes]
- id: name
  call: "0xed025a9fe4b30bcd68460bca42583090c2266468"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  is: "0x"
  says: "called by this Safe, RPC takes a stranger as a minter"
  for: [what, evidence-2, justification, notes]
- id: name-other
  call: "0xed025a9fe4b30bcd68460bca42583090c2266468"
  data: "0x2f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a60000000000000000000000009999999999999999999999999999999999999999"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  data: "0x6a761202000000000000000000000000ed025a9fe4b30bcd68460bca42583090c22664680000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3847ea5ce8fd388bfacf95a6c0afb0db3475ef140fa502ae03712479cb2501ab12517f1181cc43609b615c0f17354552a6a917a5673b13a948d2cf0001dcebf681c8edcf5a4ebc249e846dfc8a39ff311355a7320cf34d1dff096ac8e30a9f5aa6f332c835948ba1760460d50d9ebc3c0c7567a5dee3e1ea27119daef960a727c7d1b04a25eea0b68669c147cf700771f792876eee4056ab6e31029f5c7afeba2697069ffe679b16316f23a4de63b351a2fed8ca4ed4ff93573b9731777f816cef5681b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xf0b223f5ff6702e273a50390e2435c1666c02cd7":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order makes a stranger a minter of RPC"
  for: [what, evidence-3, justification]
- id: refused
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  data: "0x6a761202000000000000000000000000ed025a9fe4b30bcd68460bca42583090c22664680000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3847ea5ce8fd388bfacf95a6c0afb0db3475ef140fa502ae03712479cb2501ab12517f1181cc43609b615c0f17354552a6a917a5673b13a948d2cf0001dcebf681c8edcf5a4ebc249e846dfc8a39ff311355a7320cf34d1dff096ac8e30a9f5aa6f332c835948ba1760460d50d9ebc3c0c7567a5dee3e1ea27119daef960a727c7d1b04a25eea0b68669c147cf700771f792876eee4056ab6e31029f5c7afeba2697069ffe679b16316f23a4de63b351a2fed8ca4ed4ff93573b9731777f816cef5681b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  data: "0x6a761202000000000000000000000000ed025a9fe4b30bcd68460bca42583090c22664680000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c000000000000000000000000000000000000000000000000000000000000000442f2ff15d9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a600000000000000000000000099999999999999999999999999999999999999990000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c3847ea5ce8fd388bfacf95a6c0afb0db3475ef140fa502ae03712479cb2501ab12517f1181cc43609b615c0f17354552a6a917a5673b13a948d2cf0001dcebf681c8edcf5a4ebc249e846dfc8a39ff311355a7320cf34d1dff096ac8e30a9f5aa6f332c835948ba1760460d50d9ebc3c0c7567a5dee3e1ea27119daef960a727c7d1b04a25eea0b68669c147cf700771f792876eee4056ab6e31029f5c7afeba2697069ffe679b16316f23a4de63b351a2fed8ca4ed4ff93573b9731777f816cef5681b0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0xf0b223f5ff6702e273a50390e2435c1666c02cd7":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: pa-owner
  call: "0xd3da8a5a790bd2a21d8685dbff3efa383afe9469"
  fn: "owner()(address)"
  is: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  says: "this Safe owns the contract that replaces RPC's code"
  for: [what, evidence-2, justification, notes]
- id: pa-slot
  storage: "0xed025a9fe4b30bcd68460bca42583090c2266468"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x000000000000000000000000d3da8a5a790bd2a21d8685dbff3efa383afe9469"
  says: "and RPC names that contract as its admin"
  for: [what, evidence-2, justification, notes]
- id: upgrade
  call: "0xd3da8a5a790bd2a21d8685dbff3efa383afe9469"
  data: "0x99a88ec4000000000000000000000000ed025a9fe4b30bcd68460bca42583090c22664680000000000000000000000007174a7c1e016c95903890150160d08eefdd15ce6"
  from: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  is: "0x"
  says: "called by this Safe, it accepts an order to set RPC's code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other
  call: "0xd3da8a5a790bd2a21d8685dbff3efa383afe9469"
  data: "0x99a88ec4000000000000000000000000ed025a9fe4b30bcd68460bca42583090c22664680000000000000000000000007174a7c1e016c95903890150160d08eefdd15ce6"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/RPC.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/TenA.t.sol"
  says: "the test that made it"
  for: [notes]
- id: safe-made
  tx: "0xcbd4471bae80b85a9e04e09040b5492b3e1341223d33aa60549dd88f5b7f0b60"
  ok: true
  says: "0xdc1b783d creates this Safe"
  for: [whose, notes]
- id: paid-in
  tx: "0x62ebc31f2dbbfde7d21331fd2930faa28b19237d7de5b60bdf5e028fa6a0b8c9"
  to: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  ok: true
  says: "the same account pays 0.03 ETH in"
  for: [whose, notes]
- id: pool-paid
  tx: "0x2ea2560ec381cb27d71356136dfb9bf07b9a527c0175e0548e9c2dd26e3add77"
  to: "0xf0b223f5ff6702e273a50390e2435c1666c02cd7"
  ok: true
  says: "a Uniswap pool pays USDC and RPC to this Safe"
  for: [whose, notes]
sources:
- who: "parithosh:01a257b2-46d3, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: []
---

## What happens

This Safe names who may mint RPC, Ripio's token. It obeys three of its seven ECDSA keys. A quantum attacker who derives three mints without limit, at once, at every holder's expense. Few trade on Ethereum: market sales bring about $8,900.

## Evidence

- [This Safe](https://etherscan.io/address/0xf0b223f5ff6702e273a50390e2435c1666c02cd7#readProxyContract) needs three of its seven owners, all plain ECDSA keys without code.
- [RPC](https://etherscan.io/address/0xed025a9fe4b30bcd68460bca42583090c2266468#readProxyContract) has this Safe as an admin, who names its minters.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/900c695ee304cd69d87ff91f84e031f5a6ecd886/token-controllers/runs/RPC.txt), three test keys name a minter, who mints 99.9 trillion RPC and sells them in the pools. Two are refused.

## Reviewer notes

### Mechanism

The forged owners sign one order that makes the attacker a minter, who then mints. Holders keep their tokens, but each is worth less.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- Sourcify for 0xf0b223f5ff6702e273a50390e2435c1666c02cd7: verified, name GnosisSafeProxy
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.01 ETH + 1 priced token = $68
- `value.usd` is what the Safe holds: $68.
- Market sales, not counted in `value.usd`: new RPC sold in the exchange pools pay 8,932 USDC in the run. Every Uniswap pool of RPC against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take RPC were not run.
- Ceiling: new RPC have no limit beside the 9,993,921,005 that exist. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: all seven owners have sent transactions.
- The Safe also owns the contract that replaces RPC's code (pa-owner, upgrade), so the same keys could take any holder's tokens. That part was simulated only up to the change of code.
- An index of role events shows no minter today.
- Who paid in: 0.03 ETH from the account that created this Safe (safe-made, paid-in), and 52 USDC that the Safe's own position in a Uniswap pool paid back (pool-paid). `whose` is operator.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
