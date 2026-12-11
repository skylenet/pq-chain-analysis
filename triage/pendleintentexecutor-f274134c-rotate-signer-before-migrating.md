---
id: pendleintentexecutor-f274134c-rotate-signer-before-migrating
format: 2
title: Intent executor's checker signature stops verifying if the checker takes code
status: candidate
severity: INFORMATIONAL
justification: The roles are unset at the block, so no signature is checked, and the owner re-keys the checker without a migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xf274134cb3e7f7e099122e8544ae43b491ef362e"
  name: PendleIntentExecutor
  project: pendle
  label:
  code: verified
  code_url: https://etherscan.io/address/0xf274134cb3e7f7e099122e8544ae43b491ef362e#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Set a checker whose account stays a plain key, or re-key with setChecker before the checker's account takes code.
evidence_level: source
checks:
- id: name
  source: "0xf274134cb3e7f7e099122e8544ae43b491ef362e"
  file: PendleIntentExecutor.sol
  line: 15
  has: contract PendleIntentExecutor is IntentExecutorBase
  says: the verified contract names itself PendleIntentExecutor, over Pendle's intent base
  for: [name]
- id: recover
  source: "0xf274134cb3e7f7e099122e8544ae43b491ef362e"
  file: IntentExecutorBase.sol
  line: 72
  has: isValidSignatureNow(checker_, _hashMulticall(multicall_), checkerSig)
  says: a multicall of fills is authorized by a signature that must verify against the stored checker
  for: [what, evidence-1]
- id: eoa-only
  source: "0xf274134cb3e7f7e099122e8544ae43b491ef362e"
  file: IntentExecutorBase.sol
  lines: [67, 70]
  has: revert Errors.IntentNonEOA
  says: the code itself refuses an executor or checker whose account has code, calling an EIP-7702 delegation code
  for: [what, justification]
- id: rekey
  source: "0xf274134cb3e7f7e099122e8544ae43b491ef362e"
  file: IntentExecutorBase.sol
  lines: [103, 105]
  has: checker = checker_
  says: the owner alone replaces the checker, and setExecutor and setFiller beside it
  for: [action, justification]
- id: roles
  call: "0xf274134cb3e7f7e099122e8544ae43b491ef362e"
  fn: checker()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the checker is unset at the block, as are the executor and filler, so no signature is checked
  for: [what, evidence-2, justification]
- id: owner
  call: "0xf274134cb3e7f7e099122e8544ae43b491ef362e"
  fn: owner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the owner is unset at the block, so initialize(address) has not run
  for: [justification, evidence-2]
- id: no-upgrade
  selector: "0xf274134cb3e7f7e099122e8544ae43b491ef362e"
  fn: upgradeToAndCall(address,bytes)
  absent: true
  says: the code has no upgrade selector, so the deployment is not upgradeable
  for: [upgradeable]
- id: team
  source: "0xf274134cb3e7f7e099122e8544ae43b491ef362e"
  file: IntentExecutorBase.sol
  line: 43
  has: Pendle Intent Executor
  says: the verified base contract names Pendle as its team
  for: [project]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L441
  says: the post-snapshot bytecode sweep found this account comparing an ecrecover result with a stored address
  for: [what]
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for: [what]
sources:
- who: "skylenet:T-01a25f62-501b-7426-8751-299c03618695 (Claude)"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

A verified Pendle intent executor authorizes batched fills with the stored checker's signature and approves intents on the owner's signature. The owner, executor, filler and checker all read zero at the block, so initialize has not run, no signature is checked, and nothing breaks by migration.

## Evidence

- The [verified code](https://etherscan.io/address/0xf274134cb3e7f7e099122e8544ae43b491ef362e#code) reverts IntentNonEOA for a coded executor or checker, and re-keys them only through the owner's setters.
- `checker()`, `executor()`, `filler()` and `owner()` read the zero address at block 26,590,000 ([the account](https://etherscan.io/address/0xf274134cb3e7f7e099122e8544ae43b491ef362e)).

## Reviewer notes

### Mechanism

PendleIntentExecutor (lib/pendle-core-v2, OZ Initializable + EIP712 + BoringOwnableV2): approveIntent(intentOwner, intentHash, ownerSig) marks an intent approved — by the owner directly, else by the executor with the intent owner's signature (OZ SignatureChecker against the intentOwner parameter). multicall(Multicall, checkerSig) runs delegatecalls into the filler, authorized by the checker's signature over the typed multicall hash (the sweep's eq_storage), with a re-entrancy note that a coded executor could nest fills. terminateIntent is executor-only. The contract's own comment requires executor and checker to be EOAs and names an EIP-7702 delegation as code, so an EIP-8151 world matches its assumption; the checker key must still rotate before its account takes code, or fills stop until the owner re-keys.

### Checks

- Verified on Blockscout (PendleIntentExecutor, 29 files); Sourcify holds none
- TREASURY() reads 0x8270400d528c34e1596ef367eedec99080a1b592; intentState for a dummy user reverts
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode; re-judged from verified source the same day when Blockscout verified the contract (task #536, rows 421 to 500).

### Questions

- Who initializes the contract and holds the checker key once live.
