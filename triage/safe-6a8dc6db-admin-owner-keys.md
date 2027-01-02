---
id: safe-6a8dc6db-admin-owner-keys
format: 2
title: "Three forged keys can replace USD1's code and take any holder's tokens"
status: candidate
severity: MEDIUM
justification: "Three forged keys rewrite USD1 at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  name: "Safe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x6a8dc6dbf909f542f2536edf8676d52630cf59e1#code
  proxy_of: "0x41675c099f32341bf84bfc5382af534df5c7461a"
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 0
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
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  fn: "getThreshold()(uint256)"
  is: 3
  says: "three owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  fn: "getOwners()(address[])"
  is: ["0xd057fb45c2653c9f55184802a22e1e43f6506be6", "0x4c89b2fbadb98c48e4584015977887bd0ff2e487", "0x1c62da7dea0dc205f3217c430ac0580fdfbd7910", "0x216db5a623a79229480aab22488563ed1982bb15", "0xc5c20349006c8ecce65049d5a4e03b94d5baf0f7"]
  says: "the five owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0xd057fb45c2653c9f55184802a22e1e43f6506be6"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x4c89b2fbadb98c48e4584015977887bd0ff2e487"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3
  code: "0x1c62da7dea0dc205f3217c430ac0580fdfbd7910"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-4
  code: "0x216db5a623a79229480aab22488563ed1982bb15"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5
  code: "0xc5c20349006c8ecce65049d5a4e03b94d5baf0f7"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-5-sent
  nonce: "0xc5c20349006c8ecce65049d5a4e03b94d5baf0f7"
  min: 29
  says: "this key has sent 29 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  fn: "nonce()(uint256)"
  is: 5
  says: "the Safe has run 5 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  fn: "VERSION()(string)"
  is: "1.4.1"
  says: "the Safe runs version 1.4.1"
  for: [notes]
- id: singleton
  storage: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  slot: "0x0"
  is: "0x00000000000000000000000041675c099f32341bf84bfc5382af534df5c7461a"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000d057fb45c2653c9f55184802a22e1e43f6506be6000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000d057fb45c2653c9f55184802a22e1e43f6506be6000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d"
  fn: "symbol()(string)"
  is: "USD1"
  says: "the token is USD1"
  for: [what, notes]
- id: token-name
  call: "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d"
  fn: "name()(string)"
  is: "World Liberty Financial USD"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d"
  fn: "totalSupply()(uint256)"
  is: 565814857064501461053893869
  says: "565,814,857 USD1 exist"
  for: [what, notes]
- id: pa-owner
  call: "0xa032fe6c496732bdfc0d235066f55f171fa4aece"
  fn: "owner()(address)"
  is: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  says: "this Safe owns the contract that replaces USD1's code"
  for: [what, evidence-2, justification, notes]
- id: pa-slot
  storage: "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x000000000000000000000000a032fe6c496732bdfc0d235066f55f171fa4aece"
  says: "and USD1 names that contract as its admin"
  for: [what, evidence-2, justification, notes]
- id: upgrade
  call: "0xa032fe6c496732bdfc0d235066f55f171fa4aece"
  data: "0x99a88ec40000000000000000000000008d0d000ee44948fc98c9b98a4fa4921476f08b0d000000000000000000000000694aa534bdef8ed63244eb902e7914e527891f08"
  from: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  is: "0x"
  says: "called by this Safe, it accepts an order to set USD1's code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other
  call: "0xa032fe6c496732bdfc0d235066f55f171fa4aece"
  data: "0x99a88ec40000000000000000000000008d0d000ee44948fc98c9b98a4fa4921476f08b0d000000000000000000000000694aa534bdef8ed63244eb902e7914e527891f08"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: taken
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  data: "0x6a761202000000000000000000000000a032fe6c496732bdfc0d235066f55f171fa4aece0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec40000000000000000000000008d0d000ee44948fc98c9b98a4fa4921476f08b0d000000000000000000000000694aa534bdef8ed63244eb902e7914e527891f080000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c366c067b4a9b31bd88519591e8c769cdd4a3bf3137a21537a0c996170a445b4e04f3ae5e8a2e858299dbdb23bb5fa21e4b52579e1ccaf84ec5c05f2332cacbc241c7b9bb2713c3b65e2b376a98b11ff7aa76ae802dba9198acab12b9aa972bb7a1a33ce218e3c0389a70f8e76d7c7eda43aab7ebbf4536106e4079c0971ccaf82981bbb4bba329532a1c81ebf7542ccc6c7fe42097cd8ae6c3c33cc559dd35019ac967c57933897a99b63a47fc9042fc7fdf19110a5bf9d1954fc4ac0767a1891b8ee1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x02070375f1c9c69daf9724b72d8e639d300cee89a64c8b7797e2fb1466b58980": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with three test keys set as owners, their order to set USD1's code goes through"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  data: "0x6a761202000000000000000000000000a032fe6c496732bdfc0d235066f55f171fa4aece0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec40000000000000000000000008d0d000ee44948fc98c9b98a4fa4921476f08b0d000000000000000000000000694aa534bdef8ed63244eb902e7914e527891f080000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c366c067b4a9b31bd88519591e8c769cdd4a3bf3137a21537a0c996170a445b4e04f3ae5e8a2e858299dbdb23bb5fa21e4b52579e1ccaf84ec5c05f2332cacbc241c7b9bb2713c3b65e2b376a98b11ff7aa76ae802dba9198acab12b9aa972bb7a1a33ce218e3c0389a70f8e76d7c7eda43aab7ebbf4536106e4079c0971ccaf82981bbb4bba329532a1c81ebf7542ccc6c7fe42097cd8ae6c3c33cc559dd35019ac967c57933897a99b63a47fc9042fc7fdf19110a5bf9d1954fc4ac0767a1891b8ee1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  data: "0x6a761202000000000000000000000000a032fe6c496732bdfc0d235066f55f171fa4aece0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001c0000000000000000000000000000000000000000000000000000000000000004499a88ec40000000000000000000000008d0d000ee44948fc98c9b98a4fa4921476f08b0d000000000000000000000000694aa534bdef8ed63244eb902e7914e527891f080000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c366c067b4a9b31bd88519591e8c769cdd4a3bf3137a21537a0c996170a445b4e04f3ae5e8a2e858299dbdb23bb5fa21e4b52579e1ccaf84ec5c05f2332cacbc241c7b9bb2713c3b65e2b376a98b11ff7aa76ae802dba9198acab12b9aa972bb7a1a33ce218e3c0389a70f8e76d7c7eda43aab7ebbf4536106e4079c0971ccaf82981bbb4bba329532a1c81ebf7542ccc6c7fe42097cd8ae6c3c33cc559dd35019ac967c57933897a99b63a47fc9042fc7fdf19110a5bf9d1954fc4ac0767a1891b8ee1c0000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/USD1.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/Seven.t.sol"
  says: "the test that made it"
  for: [notes]
- id: minters
  call: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  fn: "getMinters()(address[])"
  is: ["0x0d190b74308669e8f4fe7dbce3466169b285289d", "0x0f33afb00334ea05f6f0e64fc919920ecd4bd16c", "0x87e0017503560a655309c470666645472c66246e"]
  says: "USD1's governor contract names three minters"
  for: [what, notes]
- id: key-minter
  code: "0x87e0017503560a655309c470666645472c66246e"
  is: empty
  says: "one of them is a plain key"
  for: [what, notes]
- id: key-minter-sent
  nonce: "0x87e0017503560a655309c470666645472c66246e"
  min: 388
  says: "it has sent 388 transactions, so its public key is known"
  for: [what, notes]
- id: key-mints
  call: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  data: "0x40c10f19000000000000000000000000999999999999999999999999999999999999999900000000000000000000000000000000000000000000d3c21bcecceda1000000"
  from: "0x87e0017503560a655309c470666645472c66246e"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "that key alone mints a million USD1 to a stranger"
  for: [what, notes]
- id: mint-owner
  call: "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d"
  fn: "owner()(address)"
  is: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  says: "an account that is not this Safe mints USD1 in the normal way"
  for: [notes]
- id: mint-owner-code
  code: "0xee9b1a09aedaced9dcda74964ea447feb93861c2"
  is: contract
  says: "that account is a contract"
  for: [notes]
- id: other-owners
  call: "0x5be9a4959308a0d0c7bc0870e319314d8d957dbb"
  fn: "getOwners()(address[])"
  is: ["0x0cb30cc659e9cfa2a4bea140eb3577a51aa2f661", "0xc0670953bc75aaa28f93464bb6907154a035b576", "0x2adacc76089b26b03189d999991134052458e515", "0x2652067bc90dd89bb67ae6f08a723d58b05e543b", "0x407f66afb4f9876637accc3246099a2f9705c178"]
  says: "the owners of World Liberty's other Safe: none of them is an owner here"
  for: [notes]
- id: owners-signed
  tx: "0x6dca09ae8405a68963f430a0b2b10a26f0f45186034ffa6cafce1c629a1e8506"
  to: "0x6a8dc6dbf909f542f2536edf8676d52630cf59e1"
  ok: true
  says: "an order of this Safe that two more owners signed, which shows their public keys"
  for: [what, notes]
- id: owner-3-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xe727c8fa0de1a84844da02ed9df496a08957ed3a90799e84f6e7b50c4d84cee9000000000000000000000000000000000000000000000000000000000000001beee0d30b39bb486ce9ec3eebc25260dda48a4b2963ad87af4ff8e4e93c60be662fa56c7467b8a80635f13c4c013c99286dde5a0843925fec412453e17356073a"
  is: "0x0000000000000000000000001c62da7dea0dc205f3217c430ac0580fdfbd7910"
  says: "this owner signed the order of transaction 0x6dca09ae, so its public key is known"
  for: [what, notes]
- id: owner-1-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xe727c8fa0de1a84844da02ed9df496a08957ed3a90799e84f6e7b50c4d84cee9000000000000000000000000000000000000000000000000000000000000001bb650fef6d6d7f5358971ccad69eb3bc29961421de03d991f0fba32f5f66ad78551c18afd4946e8078096c4547aaf478fbf9124d95cdbcc058f83745df811191d"
  is: "0x000000000000000000000000d057fb45c2653c9f55184802a22e1e43f6506be6"
  says: "this owner signed the order of transaction 0x6dca09ae, so its public key is known"
  for: [what, notes]
sources:
- who: "parithosh:01a257b2-46d3, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews: []
related: [gnosissafe-5be9a495-safe-owner-ecdsa-keys, safe-0d190b74-admin-owner-keys, walletsimple-0f33afb0-usd1-minter-keys]
---

## What happens

This Safe can replace the code of USD1, World Liberty's dollar token. It obeys three of its five ECDSA keys. A quantum attacker who derives three takes any holder's USD1 and writes itself new ones, at once; market sales bring $3.6 million. To mint alone, one other key is enough.

## Evidence

- [This Safe](https://etherscan.io/address/0x6a8dc6dbf909f542f2536edf8676d52630cf59e1#readProxyContract) needs three of its five owners, all plain ECDSA keys without code.
- [The contract](https://etherscan.io/address/0xa032fe6c496732bdfc0d235066f55f171fa4aece#readContract) that replaces the code of [USD1](https://etherscan.io/address/0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d#readProxyContract) is owned by this Safe.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/c52aa0a80fc9c8938cbb34f418924dd5ec9b074e/token-controllers/runs/USD1.txt), three test keys replace the code, take the largest holder's 226.7 million USD1 and sell new ones. Two are refused.

## Reviewer notes

### Mechanism

The Safe owns the ProxyAdmin 0xa032fe6c, which alone can change USD1's code. The forged owners sign one order that puts their own code in USD1's place. That code keeps USD1 working and adds two functions only the attacker can call: one writes new tokens to any account, the other moves any holder's tokens.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 171 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x41675c099f32341bf84bfc5382af534df5c7461a
- Sourcify and Etherscan (a Similar Match only) for 0x6a8dc6dbf909f542f2536edf8676d52630cf59e1: not verified; Etherscan shows only a Similar Match of 0xbe6e7581935360ae1a562d4702c318e0978c932f, a lead
- Sourcify for 0x41675c099f32341bf84bfc5382af534df5c7461a: verified, name Safe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the Safe holds: nothing the tool prices.
- Market sales, not counted in `value.usd`: new USD1 sold in the exchange pools pay 26,091,169 WLFI, 2,773,490 USDT, 691,105 USDC, 12.40 WETH, 0.02 ETH in the run. Every Uniswap pool of USD1 against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take USD1 were not run.
- Ceiling: all 565,814,857 USD1 in existence are within reach, and new ones without limit. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: one owner has sent a transaction (owner-5-sent), and two more signed the order of this Safe in transaction 0x6dca09ae, which shows their public keys. Two have shown none.
- World Liberty's other Safe, gnosissafe-5be9a495, holds 10.0 million USD1 and controls WLFI. The two share no owner (owners, other-owners), so forging one doesn't open the other. This one reaches that USD1 too, through the token's code.
- USD1 is minted through its governor contract 0xee9b1a09 (mint-owner). One of its three minters is a plain key, 0x87e00175 (key-minter, key-mints), and another needs two keys: walletsimple-0f33afb0-usd1-minter-keys. The Safe that runs the governor is safe-0d190b74-admin-owner-keys.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
