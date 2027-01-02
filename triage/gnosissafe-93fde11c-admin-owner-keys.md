---
id: gnosissafe-93fde11c-admin-owner-keys
format: 2
title: "Two forged keys can replace TUSD's code and take any holder's tokens"
status: candidate
severity: MEDIUM
justification: "Two forged keys rewrite TUSD at once; the owners can swap in post-quantum signer contracts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0x93fde11c8107127a80ce95100df611790e4413c9"
  name: "GnosisSafe"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x93fde11c8107127a80ce95100df611790e4413c9#code
  proxy_of: "0x34cfac646f301356faa8b21e94227e3583fe3f5f"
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
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  fn: "getThreshold()(uint256)"
  is: 2
  says: "two owner approvals run a transaction"
  for: [what, evidence-1, justification, action, notes]
- id: owners
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  fn: "getOwners()(address[])"
  is: ["0xdb13f2a1ece32ae876ed8f2ac9e8c3671643d2e0", "0x3e6bf90e716d2ca36a186168bfee5df9ea4a6c94", "0x382d7a2a4847bd6c7d333bfa420b70db63b869de"]
  says: "the three owners"
  for: [what, evidence-1, justification, action, notes]
- id: owner-1
  code: "0xdb13f2a1ece32ae876ed8f2ac9e8c3671643d2e0"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-2
  code: "0x3e6bf90e716d2ca36a186168bfee5df9ea4a6c94"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3
  code: "0x382d7a2a4847bd6c7d333bfa420b70db63b869de"
  is: empty
  says: "this owner has no code: a plain ECDSA key"
  for: [what, evidence-1, notes]
- id: owner-3-sent
  nonce: "0x382d7a2a4847bd6c7d333bfa420b70db63b869de"
  min: 22
  says: "this key has sent 22 transactions, so its public key is known"
  for: [what, notes]
- id: nonce
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  fn: "nonce()(uint256)"
  is: 43
  says: "the Safe has run 43 transactions, so its owners act"
  for: [action, notes]
- id: version
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  fn: "VERSION()(string)"
  is: "1.1.1"
  says: "the Safe runs version 1.1.1"
  for: [notes]
- id: singleton
  storage: "0x93fde11c8107127a80ce95100df611790e4413c9"
  slot: "0x0"
  is: "0x00000000000000000000000034cfac646f301356faa8b21e94227e3583fe3f5f"
  says: "slot 0 names the code the Safe runs, whose source is cited"
  for: [proxy_of, upgradeable, evidence-1, notes]
- id: no-modules
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  fn: "getModulesPaginated(address,uint256)(address[],address)"
  args: ["0x0000000000000000000000000000000000000001", 50]
  is: [[], "0x0000000000000000000000000000000000000001"]
  says: "no module is enabled: nothing runs without the owners"
  for: [what, action, notes]
- id: no-guard
  storage: "0x93fde11c8107127a80ce95100df611790e4413c9"
  slot: "0x4a204f620c8c5ccdca3fd54d003badd85ba500436a431f0cbda4f558c93c34c8"
  is: 0
  says: "no transaction guard is set"
  for: [what, notes]
- id: swap-run
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000db13f2a1ece32ae876ed8f2ac9e8c3671643d2e0000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x93fde11c8107127a80ce95100df611790e4413c9"
  is: "0x"
  says: "the Safe, on its owners' approval, can put a contract in an owner's place"
  for: [justification, action, notes]
- id: swap-stranger
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  data: "0xe318b52b0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000db13f2a1ece32ae876ed8f2ac9e8c3671643d2e0000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [action, notes]
- id: token
  call: "0x0000000000085d4780b73119b644ae5ecd22b376"
  fn: "symbol()(string)"
  is: "TUSD"
  says: "the token is TUSD"
  for: [what, notes]
- id: token-name
  call: "0x0000000000085d4780b73119b644ae5ecd22b376"
  fn: "name()(string)"
  is: "TrueUSD"
  says: "its full name, which says whose token it is"
  for: [what, notes]
- id: supply
  call: "0x0000000000085d4780b73119b644ae5ecd22b376"
  fn: "totalSupply()(uint256)"
  is: 315125540952349698425178789
  says: "315,125,540 TUSD exist"
  for: [what, notes]
- id: controller-owner
  call: "0x0000000000075efbee23fe2de1bd0b7690883cc9"
  fn: "owner()(address)"
  is: "0x93fde11c8107127a80ce95100df611790e4413c9"
  says: "this Safe owns the contract that controls TUSD"
  for: [what, evidence-2, justification, notes]
- id: token-owner
  call: "0x0000000000085d4780b73119b644ae5ecd22b376"
  fn: "proxyOwner()(address)"
  is: "0x0000000000075efbee23fe2de1bd0b7690883cc9"
  says: "and that contract alone can change the code of TUSD"
  for: [what, evidence-2, justification, notes]
- id: code-now
  call: "0x0000000000085d4780b73119b644ae5ecd22b376"
  fn: "implementation()(address)"
  is: "0xdbc97a631c2fee80417d5d69f32b198c8c39c27e"
  says: "the code TUSD runs"
  for: [notes]
- id: upgrade
  call: "0x0000000000075efbee23fe2de1bd0b7690883cc9"
  data: "0x4fe5d431000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x93fde11c8107127a80ce95100df611790e4413c9"
  is: "0x"
  says: "called by this Safe, it accepts an order to set TUSD's code"
  for: [what, evidence-2, justification, notes]
- id: upgrade-other
  call: "0x0000000000075efbee23fe2de1bd0b7690883cc9"
  data: "0x4fe5d431000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from anyone else it refuses"
  for: [notes]
- id: mint-key
  call: "0x0000000000075efbee23fe2de1bd0b7690883cc9"
  fn: "mintKey()(address)"
  is: "0x641fa213531e4a013214320dcca9ece7a4e84ce2"
  says: "the normal mint needs this key"
  for: [notes]
- id: mint-sigs
  call: "0x0000000000075efbee23fe2de1bd0b7690883cc9"
  fn: "MULTISIG_MINT_SIGS()(uint8)"
  is: 3
  says: "and three approvals"
  for: [notes]
- id: mint-pool
  call: "0x0000000000075efbee23fe2de1bd0b7690883cc9"
  fn: "multiSigMintPool()(uint256)"
  is: 50000000000000000000000000
  says: "for at most 50,000,000 TUSD until this Safe refills it"
  for: [notes]
- id: taken
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  data: "0x6a7612020000000000000000000000000000000000075efbee23fe2de1bd0b7690883cc90000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001a000000000000000000000000000000000000000000000000000000000000000244fe5d431000000000000000000000000ca11bde05977b3631167028862be2a173976ca110000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000824a495f3bb62f2d84afc5c44542224089afa6a384478bef1509520ae78772e7a7500721708d9e0ee4a37557e8df777888be82a7fd183f60d27fc049bc74c0f1ef1c7d546ab03a74ce08167fc609d2ed81d1b5d69682ea77a5fc0ac14a135b4002b35e17b599fd1f434050e2f219fc324a038f01a93db83e8e2e0c0ceef1b137803f1b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x93fde11c8107127a80ce95100df611790e4413c9":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
        "0x6b6c03202ca0c5ce5f3355faf32a61cc6b9ce1a897a6a51c44ef23b33919c3f1": "0x0000000000000000000000000000000000000000000000000000000000000001"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with two test keys set as owners, their order to set TUSD's code goes through"
  for: [what, evidence-3, justification]
- id: refused
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  data: "0x6a7612020000000000000000000000000000000000075efbee23fe2de1bd0b7690883cc90000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001a000000000000000000000000000000000000000000000000000000000000000244fe5d431000000000000000000000000ca11bde05977b3631167028862be2a173976ca110000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000824a495f3bb62f2d84afc5c44542224089afa6a384478bef1509520ae78772e7a7500721708d9e0ee4a37557e8df777888be82a7fd183f60d27fc049bc74c0f1ef1c7d546ab03a74ce08167fc609d2ed81d1b5d69682ea77a5fc0ac14a135b4002b35e17b599fd1f434050e2f219fc324a038f01a93db83e8e2e0c0ceef1b137803f1b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "with the real owners the same order is refused"
  for: [evidence-3, notes]
- id: one-short
  call: "0x93fde11c8107127a80ce95100df611790e4413c9"
  data: "0x6a7612020000000000000000000000000000000000075efbee23fe2de1bd0b7690883cc90000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001a000000000000000000000000000000000000000000000000000000000000000244fe5d431000000000000000000000000ca11bde05977b3631167028862be2a173976ca110000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000824a495f3bb62f2d84afc5c44542224089afa6a384478bef1509520ae78772e7a7500721708d9e0ee4a37557e8df777888be82a7fd183f60d27fc049bc74c0f1ef1c7d546ab03a74ce08167fc609d2ed81d1b5d69682ea77a5fc0ac14a135b4002b35e17b599fd1f434050e2f219fc324a038f01a93db83e8e2e0c0ceef1b137803f1b000000000000000000000000000000000000000000000000000000000000"
  from: "0x9999999999999999999999999999999999999999"
  override:
    "0x93fde11c8107127a80ce95100df611790e4413c9":
      stateDiff:
        "0xf777c942d9638e168169ed6af66b3ad72ff4bfc4b40b17add2d654bbbb303500": "0x0000000000000000000000000000000000000000000000000000000000000001"
  reverts: true
  says: "with one test key fewer among the owners it is refused too"
  for: [evidence-3, notes]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/cdbf38706622d7d669c290ff519dbe11b7fd62f5/token-controllers/runs/TUSD.txt"
  says: "the run on a fork: what the forged keys take, and who is refused"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/cdbf38706622d7d669c290ff519dbe11b7fd62f5/token-controllers/runs/TenC.t.sol"
  says: "the test that made it"
  for: [notes]
- id: owner-2-signed
  call: "0x0000000000000000000000000000000000000001"
  data: "0xa88358a2ffe30b27f88526f18c9a02b083d8621574235f45ba10b7e7aeff4c4e000000000000000000000000000000000000000000000000000000000000001c5221892c51c844bd3c53bbbeabdef6e65d837f086ec2a197d1758b29f67af02b624c01d5d2394f7d5704bb17675e922c51098d77795b7b3d4801e34f2beb03e1"
  is: "0x0000000000000000000000003e6bf90e716d2ca36a186168bfee5df9ea4a6c94"
  says: "this owner signed the order of transaction 0x8e246a69, so its public key is known"
  for: [what, notes]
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

This Safe can replace the code of TUSD, the dollar token TrueUSD. It obeys two of its three ECDSA keys. A quantum attacker who derives two takes any holder's TUSD and writes itself new ones without limit, at once; market sales bring about $121,000.

## Evidence

- [This Safe](https://etherscan.io/address/0x93fde11c8107127a80ce95100df611790e4413c9#readProxyContract) needs two of its three owners, all plain ECDSA keys without code.
- [The controller](https://etherscan.io/address/0x0000000000075efbee23fe2de1bd0b7690883cc9#readProxyContract) that can replace the code of [TUSD](https://etherscan.io/address/0x0000000000085d4780b73119b644ae5ecd22b376#readProxyContract) is owned by this Safe.
- In [a run on a fork](https://github.com/ethereum/pq-chain-analysis/blob/cdbf38706622d7d669c290ff519dbe11b7fd62f5/token-controllers/runs/TUSD.txt), two test keys replace the code, take a holder's 524,128 TUSD and sell new ones. One is refused.

## Reviewer notes

### Mechanism

The Safe owns TUSD's controller, 0x00000000 (controller-owner), which alone can change the token's code (token-owner). The forged owners sign one order that puts their own code in TUSD's place. That code keeps TUSD working and adds two functions only the attacker can call: one writes new tokens to any account, the other moves any holder's tokens.

Rating: the owners can fix it in place by swapping each key for a contract that checks a post-quantum signature. MEDIUM.

### Checks

- eth_getCode at block 26,740,000: 170 bytes
- Safe proxy: slot 0 at block 26,740,000 holds the singleton 0x34cfac646f301356faa8b21e94227e3583fe3f5f
- Sourcify for 0x93fde11c8107127a80ce95100df611790e4413c9: verified, name Proxy
- Sourcify for 0x34cfac646f301356faa8b21e94227e3583fe3f5f: verified, name GnosisSafe
- value at block 26,740,000: 0.00 ETH + 0 priced tokens = $0
- `value.usd` is what the Safe holds: nothing the tool prices.
- Market sales, not counted in `value.usd`: new TUSD sold in the exchange pools pay 114,646 USDT, 1,999 3Crv, 1,880 crvFRAX, 1,575 crvUSD, 95.33 USDC, 0.83 WETH in the run. Every Uniswap pool of TUSD against a large token was read, and Curve's. Each sale stops once the price has moved far, so it is a lower bound. Lending markets that take TUSD were not run.
- Ceiling: all 315,125,540 TUSD in existence are within reach, and new ones without limit. That is the token's supply, not money this Safe holds, so it stays out of `value.usd`.
- Nothing stands between the order and its effect: no timelock, no module and no guard. It is one transaction.
- The keys can be forged: one owner has sent transactions, and another signed the order of this Safe in transaction 0x8e246a69, which shows its public key. Two are enough.
- The normal mint needs more keys: a mint key, 0x641fa213, and three approvals, within a pool (mint-key, mint-sigs, mint-pool). It was not run.

### History

- 2027-01-02: filed for #7194, from a scan of who controls the large tokens.
