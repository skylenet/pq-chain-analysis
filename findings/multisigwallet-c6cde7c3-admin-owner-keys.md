---
id: multisigwallet-c6cde7c3-admin-owner-keys
format: 2
title: "Three forged keys can mint USDT, XAUt and LEO without limit from one wallet"
status: confirmed
severity: MEDIUM
justification: "Three forged owner keys give any order, minting too; the owners can be replaced by post-quantum accounts."
category: quantum-exposure
pattern: PQ-12
study:
as_of: 2026-12-30
block: 26740000
contract:
  address: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  name: "MultiSigWallet"
  project: tether
  label:
  code: verified
  code_url: https://etherscan.io/address/0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 109165
  whose: operator
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Replace the six owners with post-quantum accounts that confirm by calling (replaceOwner), and put a delay before minting and code changes."
evidence_level: executed
checks:
- id: confirms
  source: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  file: "MultiSigWallet.sol"
  line: 200
  has: "confirmations[transactionId][msg.sender] = true;"
  says: "an owner confirms an order by a transaction from its own account"
  for: [what, evidence-1, notes]
- id: count
  source: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  file: "MultiSigWallet.sol"
  line: 247
  has: "if (count == required)"
  says: "the order runs when the number of confirmations is the required one"
  for: [what, evidence-1, notes]
- id: send
  source: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  file: "MultiSigWallet.sol"
  line: 226
  has: "tx.destination.call.value(tx.value)(tx.data)"
  says: "then the wallet makes the call, to any contract"
  for: [what, evidence-1, justification, notes]
- id: replace
  source: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  file: "MultiSigWallet.sol"
  line: 151
  has: "function replaceOwner(address owner, address newOwner)"
  says: "an owner can be replaced by another account"
  for: [action, justification]
- id: only-wallet
  source: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  file: "MultiSigWallet.sol"
  line: 32
  has: "if (msg.sender != address(this))"
  says: "only by an order of the wallet itself"
  for: [action, notes]
- id: required
  call: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  fn: "required()(uint256)"
  is: 3
  says: "three owners must confirm"
  for: [what, evidence-1, justification]
- id: owners
  call: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  fn: "getOwners()(address[])"
  is: ["0xac3b242e2e561da9f4ce34746e67d004e6341fa0", "0xee5207d3c88562fc814496af0845b34cfd4afc8c", "0x61d5a4d5bd270e59e9320243e574288e2a199fed", "0x25bb61643e4881147e6aabb65e6dd45cf2904155", "0x4096a34e582664f969753b34da6e72d55b3c85c1", "0x4d915dd2c56814bd3db51a1da35b302bcc9c8973"]
  says: "of these six"
  for: [what, evidence-1, action]
- id: owner-1
  code: "0xac3b242e2e561da9f4ce34746e67d004e6341fa0"
  is: empty
  says: "owner 1 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-1-sent
  nonce: "0xac3b242e2e561da9f4ce34746e67d004e6341fa0"
  is: 3794
  says: "owner 1 has sent 3,794 transactions, so its public key is known"
  for: [evidence-1, notes]
- id: owner-2
  code: "0xee5207d3c88562fc814496af0845b34cfd4afc8c"
  is: empty
  says: "owner 2 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-2-sent
  nonce: "0xee5207d3c88562fc814496af0845b34cfd4afc8c"
  is: 80
  says: "owner 2 has sent 80 transactions, so its public key is known"
  for: [evidence-1, notes]
- id: owner-3
  code: "0x61d5a4d5bd270e59e9320243e574288e2a199fed"
  is: empty
  says: "owner 3 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-3-sent
  nonce: "0x61d5a4d5bd270e59e9320243e574288e2a199fed"
  is: 5777
  says: "owner 3 has sent 5,777 transactions, so its public key is known"
  for: [evidence-1, notes]
- id: owner-4
  code: "0x25bb61643e4881147e6aabb65e6dd45cf2904155"
  is: empty
  says: "owner 4 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-4-sent
  nonce: "0x25bb61643e4881147e6aabb65e6dd45cf2904155"
  is: 100
  says: "owner 4 has sent 100 transactions, so its public key is known"
  for: [evidence-1, notes]
- id: owner-5
  code: "0x4096a34e582664f969753b34da6e72d55b3c85c1"
  is: empty
  says: "owner 5 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-5-sent
  nonce: "0x4096a34e582664f969753b34da6e72d55b3c85c1"
  is: 1
  says: "owner 5 has sent 1 transaction, so its public key is known"
  for: [evidence-1, notes]
- id: owner-6
  code: "0x4d915dd2c56814bd3db51a1da35b302bcc9c8973"
  is: empty
  says: "owner 6 has no code: a plain ECDSA key"
  for: [what, evidence-1]
- id: owner-6-sent
  nonce: "0x4d915dd2c56814bd3db51a1da35b302bcc9c8973"
  is: 4441
  says: "owner 6 has sent 4,441 transactions, so its public key is known"
  for: [evidence-1, notes]
- id: usdt-owner
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  fn: "owner()(address)"
  is: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  says: "the wallet owns USDT"
  for: [what, evidence-2, project, notes]
- id: tether
  source: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  file: "TetherToken.sol"
  line: 311
  has: "contract TetherToken is Pausable, StandardToken, BlackList {"
  says: "USDT's verified source is Tether's token contract"
  for: [project, what]
- id: usdt-issue
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  data: "0xcc872b6600000000000000000000000000000000000000000000000000038d7ea4c68000"
  from: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  is: "0x"
  says: "the wallet can issue 1 billion USDT in one call"
  for: [what, evidence-3, justification, notes]
- id: usdt-issue-stranger
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  data: "0xcc872b6600000000000000000000000000000000000000000000000000038d7ea4c68000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [notes]
- id: usdt-deprecate
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  data: "0x0753c30c0000000000000000000000009999999999999999999999999999999999999999"
  from: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  is: "0x"
  says: "and can point the whole token at another contract"
  for: [what, evidence-3, notes]
- id: usdt-deprecate-stranger
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  data: "0x0753c30c0000000000000000000000009999999999999999999999999999999999999999"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [notes]
- id: usdt-redeem
  source: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  file: "TetherToken.sol"
  line: 421
  has: "balances[owner] -= amount;"
  says: "USDT's redeem only destroys the wallet's own units and pays nothing"
  for: [notes]
- id: usdt-freeze
  source: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  file: "TetherToken.sol"
  line: 277
  has: "function addBlackList (address _evilUser) public onlyOwner {"
  says: "only the same wallet can freeze an address"
  for: [notes]
- id: xaut-owner
  call: "0x68749665ff8d2d112fa859aa293f07a622782f38"
  fn: "owner()(address)"
  is: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  says: "the wallet owns XAUt"
  for: [what, evidence-2, notes]
- id: xaut-mint
  call: "0x68749665ff8d2d112fa859aa293f07a622782f38"
  data: "0x40c10f190000000000000000000000009999999999999999999999999999999999999999000000000000000000000000000000000000000000000000000000e8d4a51000"
  from: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  is: "0x"
  says: "the wallet can mint 1 million XAUt to any account"
  for: [what, evidence-3, justification, notes]
- id: xaut-mint-stranger
  call: "0x68749665ff8d2d112fa859aa293f07a622782f38"
  data: "0x40c10f190000000000000000000000009999999999999999999999999999999999999999000000000000000000000000000000000000000000000000000000e8d4a51000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [notes]
- id: leo-controller
  call: "0x2af5d2ad76741191d15dfe7bf6ac92d4bd912ca3"
  fn: "controller()(address)"
  is: "0xf17ebb3a24dc6d6b56d38adf0df499c1cd9e5672"
  says: "this contract controls LEO"
  for: [what, evidence-2, notes]
- id: leo-owner
  call: "0xf17ebb3a24dc6d6b56d38adf0df499c1cd9e5672"
  fn: "owner()(address)"
  is: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  says: "and the wallet owns it"
  for: [what, evidence-2, notes]
- id: leo-name
  source: "0x2af5d2ad76741191d15dfe7bf6ac92d4bd912ca3"
  file: "LEO.sol"
  line: 4
  has: "// Bitfinex LEO Token 2019"
  says: "LEO is Bitfinex's token"
  for: [what]
- id: leo-issue
  call: "0xf17ebb3a24dc6d6b56d38adf0df499c1cd9e5672"
  data: "0xa5820daa0000000000000000000000000000000000000000033b2e3c9fd0803ce8000000"
  from: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: "the wallet can have 1 billion LEO made for itself"
  for: [what, evidence-3, justification, notes]
- id: leo-issue-stranger
  call: "0xf17ebb3a24dc6d6b56d38adf0df499c1cd9e5672"
  data: "0xa5820daa0000000000000000000000000000000000000000033b2e3c9fd0803ce8000000"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "nobody else can"
  for: [notes]
- id: usdt-supply
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  fn: "totalSupply()(uint256)"
  is: 80277818764390603
  says: "there are 80,277,818,764 USDT"
  for: [notes]
- id: xaut-supply
  call: "0x68749665ff8d2d112fa859aa293f07a622782f38"
  fn: "totalSupply()(uint256)"
  is: 827417630000
  says: "there are 827,418 XAUt"
  for: [notes]
- id: leo-supply
  call: "0x2af5d2ad76741191d15dfe7bf6ac92d4bd912ca3"
  fn: "totalSupply()(uint256)"
  is: 660000000000000000000000000
  says: "there are 660,000,000 LEO"
  for: [notes]
- id: ausdt
  call: "0x9eead9ce15383caeed975427340b3a369410cfbf"
  fn: "owner()(address)"
  is: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  says: "the wallet also owns aUSD₮"
  for: [notes]
- id: eurt
  call: "0xabdf147870235fcfc34153828c769a70b3fae01f"
  fn: "owner()(address)"
  is: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  says: "the wallet also owns EURT"
  for: [notes]
- id: eurt-old
  call: "0xc581b735a1688071a1746c968e0798d642ede491"
  fn: "owner()(address)"
  is: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  says: "the wallet also owns the older EURT"
  for: [notes]
- id: cnht
  call: "0x6e109e9dd7fa1a58bc3eff667e8e41fc3cc07aef"
  fn: "owner()(address)"
  is: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  says: "the wallet also owns CNHT"
  for: [notes]
- id: mxnt
  call: "0xed03ed872159e199065401b6d0d487d78d9464aa"
  fn: "owner()(address)"
  is: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  says: "the wallet also owns MXNT"
  for: [notes]
- id: held
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  fn: "balanceOf(address)(uint256)"
  args: ["0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"]
  is: 108983767000
  says: "the wallet itself holds 108,984 USDT"
  for: [notes]
- id: "usdt-issue-guard"
  source: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  file: "TetherToken.sol"
  line: 402
  has: "function issue(uint amount) public onlyOwner {"
  says: "USDT's issue asks only that the caller be the owner, with no pause or cap"
  for: [what, justification, notes]
- id: "usdt-deprecate-guard"
  source: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  file: "TetherToken.sol"
  line: 383
  has: "function deprecate(address _upgradedAddress) public onlyOwner {"
  says: "deprecate asks the same"
  for: [what, notes]
- id: "xaut-mint-guard"
  source: "0x4c0d2c74a8d26f1e4f5653021c521f5471f9e566"
  file: "project:/contracts/Tether/TetherToken.sol"
  line: 60
  has: "function mint(address _destination, uint256 _amount) public onlyOwner {"
  says: "XAUt's mint asks only that the caller be the owner"
  for: [what, justification, notes]
- id: "xaut-admin"
  storage: "0x68749665ff8d2d112fa859aa293f07a622782f38"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x000000000000000000000000856fcc085290ac1e40392442211e6a333afb873e"
  says: "this ProxyAdmin can replace XAUt's code"
  for: [what, notes]
- id: "xaut-admin-owner"
  call: "0x856fcc085290ac1e40392442211e6a333afb873e"
  fn: "owner()(address)"
  is: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  says: "and the wallet owns it, so no other key set upgrades XAUt"
  for: [what, notes]
- id: "leo-issue-guard"
  source: "0xf17ebb3a24dc6d6b56d38adf0df499c1cd9e5672"
  file: "LEOController.sol"
  line: 703
  has: "function issueTokens(uint _amount) public onlyOwner returns (bool) {"
  says: "the LEO controller's issueTokens asks only that the caller be its owner"
  for: [what, justification, notes]
- id: "leo-generate-guard"
  source: "0x2af5d2ad76741191d15dfe7bf6ac92d4bd912ca3"
  file: "LEO.sol"
  lines: [456, 457]
  has: "function generateTokens(address _owner, uint _amount ) public onlyController returns (bool) {"
  says: "and LEO mints for its controller, checking only for overflow"
  for: [what, notes]
- id: "replace-stranger"
  call: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  data: "0xe20056e6000000000000000000000000ac3b242e2e561da9f4ce34746e67d004e6341fa0000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0x9999999999999999999999999999999999999999"
  reverts: true
  says: "from another account the wallet refuses to replace an owner"
  for: [action, justification]
- id: "paid-launch-owner"
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  fn: "owner()(address)"
  at: 4634758
  is: "0x36928500bc1dcd7af6a2b4008875cc336b927d57"
  says: "when USDT's current contract went live, this account was its owner"
  for: [whose, notes]
- id: "paid-empty"
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  fn: "balanceOf(address)(uint256)"
  args: ["0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"]
  at: 4638567
  is: 0
  says: "the wallet held no USDT before then"
  for: [whose, notes]
- id: "paid-by-owner"
  logs: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  topic: "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
  topics: ["0x00000000000000000000000036928500bc1dcd7af6a2b4008875cc336b927d57", "0x000000000000000000000000c6cde7c39eb2f0f0095f41570af89efc2c1ea828"]
  from: 4638560
  to: 4638590
  count: 2
  says: "USDT's owner at launch sent the wallet 100 and 99,900 USDT"
  for: [whose, notes]
- id: "paid-outside"
  logs: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  topic: "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
  topics: ["0x000000000000000000000000f5437e158090b2a2d68f82b54a5864b95dd6dbea", "0x000000000000000000000000c6cde7c39eb2f0f0095f41570af89efc2c1ea828"]
  from: 4814010
  to: 4814010
  count: 1
  has: "0000000000000000000000000000000000000000000000000000000007ed6b40"
  says: "the one outside payment, 133 USDT"
  for: [whose, notes]
- id: "paid-by-2018"
  call: "0xdac17f958d2ee523a2206206994597c13d831ec7"
  fn: "balanceOf(address)(uint256)"
  args: ["0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"]
  at: 5000000
  is: 108983000000
  says: "by January 2018 the wallet held 108,983 USDT, all but 0.767 of today's"
  for: [whose, notes]
- id: replace-run
  call: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  data: "0xe20056e6000000000000000000000000ac3b242e2e561da9f4ce34746e67d004e6341fa0000000000000000000000000ca11bde05977b3631167028862be2a173976ca11"
  from: "0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828"
  is: "0x"
  says: "the wallet can put a contract in an owner's place"
  for: [action, justification]
- id: run
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/913ef7c6db0c9469a9aaca6f63f0a2ff8174e28a/token-controllers/c6cde7c3/run.txt"
  says: "the run on a fork: what three keys mint and change, and that two do nothing"
  for: [what, evidence-3, justification, notes]
- id: run-test
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/913ef7c6db0c9469a9aaca6f63f0a2ff8174e28a/token-controllers/c6cde7c3/Tether.t.sol"
  says: "the test that made it"
  for: [evidence-3, notes]
- id: read
  ref: "https://github.com/ethereum/pq-chain-analysis/blob/913ef7c6db0c9469a9aaca6f63f0a2ff8174e28a/token-controllers/c6cde7c3/README.md"
  says: "the supplies with their prices, what could stop it, and everything else the wallet runs"
  for: [notes]
sources:
- who: "parithosh:01a25a43-beea, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: reported
  rating: MEDIUM
reviews:
- who: "skylenet:T-01a2d5d4-447e-70b9-86b6-7ea9fe4868e6, Claude"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: 3 of 6 plain keys (nonces) own USDT, XAUt and its ProxyAdmin, and LEO's controller; each mint guard is onlyOwner; whose operator: USDT came from Tether's launch owner, 0.12% untied"
  claims: "0f270968e615868fbaa5b73451d3933477d4e725e90d329f2e3a29aa48503d22"
related: []
---

## What happens

This multisig wallet runs Tether's USDT and XAUt and Bitfinex's LEO. It obeys three of its six owners, all ECDSA keys. A quantum attacker who derives three can at once mint any amount of each. He can also point USDT at a contract of his own, and then no holder can move any.

## Evidence

- [The wallet](https://etherscan.io/address/0xc6cde7c39eb2f0f0095f41570af89efc2c1ea828#code) runs an order once three of its six owners confirm it, each by a transaction from its own account. None has code, and all have sent transactions.
- [USDT](https://etherscan.io/address/0xdac17f958d2ee523a2206206994597c13d831ec7#readContract) and [XAUt](https://etherscan.io/address/0x68749665ff8d2d112fa859aa293f07a622782f38#readProxyContract) name this wallet as their owner, and so does [the contract that issues LEO](https://etherscan.io/address/0xf17ebb3a24dc6d6b56d38adf0df499c1cd9e5672#readContract).
- In [a simulation](https://github.com/ethereum/pq-chain-analysis/blob/913ef7c6db0c9469a9aaca6f63f0a2ff8174e28a/token-controllers/c6cde7c3/run.txt), three owners' accounts mint 1 billion USDT, 1 billion LEO and 1 million XAUt for a stranger, and make a holder's USDT balance read 0. With two nothing happens.

## Reviewer notes

### Mechanism

submitTransaction records an order and confirmTransaction counts the sender as an owner. At the third confirmation the wallet makes the call. A forged key signs such a transaction from the owner's account. There is no wait, no module and no guard. USDT's deprecate makes every balance and transfer ask another contract.

Rating: owners replace owners, by an order of the wallet itself, and a new owner with code can confirm by calling. So they can move to post-quantum accounts without a protocol change: MEDIUM.

### Checks

- `value.usd` is what the wallet itself holds, $109,165, almost all USDT. **The tokens it can mint are not held and not counted.**
- Whose: operator, Tether's own. Read on the node: USDT's balance at sampled blocks, each change between USDT's launch and block 5,000,000 found by bisection, and the logs at each change. USDT's owner at launch sent 100,000 (paid-launch-owner, paid-empty, paid-by-owner), and its issue added 10,000 (a later 30 million left again). One outside account sent 133 (paid-outside), and 0.767 of dust came after 2018 (paid-by-2018). The untied part is 0.12%, under 1%. A pair that came in and left between two reads would not show; it changes nothing held.
- Guards: each mint asks only for the owner (usdt-issue-guard, xaut-mint-guard, leo-issue-guard, leo-generate-guard), with overflow checks and no pause, cap or delay. XAUt's ProxyAdmin is the wallet's too (xaut-admin, xaut-admin-owner), so no path needs fewer than three keys. All six owners have sent transactions.
- Up to the token's supply, holders could lose: USDT $80.2B, LEO $5.9B, XAUt $2.9B (80,277,818,764, 660,000,000 and 827,418 units; DefiLlama at the block's time: $0.9993, $8.98, $3,541.64). That is a ceiling and not what an attacker gets.
- The run sends each confirmation from a real owner's account, which stands for a transaction signed with its forged key. Two confirmations leave the order waiting; a stranger's call is refused.
- What could stop it: only this wallet can freeze a USDT address, so the real owners could try with their own keys. Three forged keys can remove the other three owners first (run). No contract pays out for the made-up units: USDT's redeem destroys the wallet's own units and pays nothing. What they bring on markets was not counted.
- The wallet also owns aUSD₮, two versions of EURT, CNHT and MXNT, each with 20 to 50 million units, and the gold vault behind aUSD₮, which held 0.0139 XAUt (read).

### History

- 2027-01-02: filed for #7194, from the search of who controls the large tokens.
- 2027-01-02: confirmed by skylenet:T-01a2d5d4-447e-70b9-86b6-7ea9fe4868e6 (#7611): `whose` operator from where the USDT came from; each mint guard read; three keys is the front.
