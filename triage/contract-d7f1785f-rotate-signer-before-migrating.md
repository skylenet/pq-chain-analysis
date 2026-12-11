---
id: contract-d7f1785f-rotate-signer-before-migrating
format: 2
title: Uninitialized order filler checks no signature while its owner is unset
status: candidate
severity: INFORMATIONAL
justification: The owner is unset and a simulated signature check answers invalid, so nothing is checked and nothing breaks.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xd7f1785f9f6ece7c328bb72bcd9e7119d568d6c4"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0xd7f1785f9f6ece7c328bb72bcd9e7119d568d6c4#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "yes"
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action:
evidence_level: bytecode
checks:
- id: erc1271
  selector: "0xd7f1785f9f6ece7c328bb72bcd9e7119d568d6c4"
  fn: isValidSignature(bytes32,bytes)
  says: the account implements ERC-1271 signature checks
  for: [what]
- id: ecrecover
  bytecode: "0xd7f1785f9f6ece7c328bb72bcd9e7119d568d6c4"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout, where the address is pushed 20 bytes before GAS
  for: [what, evidence-1]
- id: owner
  call: "0xd7f1785f9f6ece7c328bb72bcd9e7119d568d6c4"
  fn: owner()(address)
  is: "0x0000000000000000000000000000000000000000"
  says: the owner is unset at the block, so the public initialize(address) has not run
  for: [what, evidence-2, justification]
- id: dummy-sig
  call: "0xd7f1785f9f6ece7c328bb72bcd9e7119d568d6c4"
  data: "0x1626ba7eabababababababababababababababababababababababababababababababab0000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000004111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111"
  is: "0xffffffff00000000000000000000000000000000000000000000000000000000"
  says: a simulated isValidSignature with a dummy signature answers the invalid magic 0xffffffff at the block
  for: [what, justification]
- id: upgrade
  selector: "0xd7f1785f9f6ece7c328bb72bcd9e7119d568d6c4"
  fn: UPGRADE_INTERFACE_VERSION()
  says: the code has the UUPS upgrade interface, though the EIP-1967 slot is unset at the block
  for: [upgradeable]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L428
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

An unverified order-filler in the 1inch limit-order shape (fillOrderArgs, takerInteraction, finalise, attestation setters, UUPS upgrade) recovers signatures with the ecrecover precompile and answers ERC-1271 checks.

## Evidence

- The [code](https://etherscan.io/address/0xd7f1785f9f6ece7c328bb72bcd9e7119d568d6c4#code) carries `fillOrderArgs`, `takerInteraction`, `setAttestation`, `setAllowedCallers`, an ERC-1967 upgrade interface and one OZ ecrecover callsite.
- `owner()` reads the zero address and a simulated `isValidSignature` with a dummy signature reverts at block 26,590,000 ([the account](https://etherscan.io/address/0xd7f1785f9f6ece7c328bb72bcd9e7119d568d6c4)).

## Reviewer notes

### Mechanism

The dispatch decodes to a 1inch limit-order/fusion-shaped filler: fillOrderArgs((8 uints),bytes32,bytes32,uint256,uint256,bytes), takerInteraction, finalise with attestation structs (r, s, v-style fields), rawRemainingInvalidatorForOrder, OrderAlreadyFilled, execute(address,uint256,bytes), setAllowedCallers with NotAllowedCaller, UUPS upgrade and OZ Ownable2Step + Initializable. The ERC-1271 handler decodes and reverts on a bad signature rather than returning the invalid magic. One OZ try-recover ecrecover site exists; the recovered word is masked and branched on right after. At the block the contract is uninitialized (owner zero), so the signed paths cannot run. The code also compares a caller address with a mapping-of-bools slot (the allowed-callers shape) beside the signature logic.

### Checks

- eth_getCode at block 26,590,000: 20,392 bytes; no EIP-7702 designator; the EIP-1967 implementation slot reads zero at the block (upgradeable by UUPS once initialized)
- Sourcify and Blockscout hold no verified source; the sweep's flags read M2 M6 P6
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode (task #536, rows 421 to 500).

### Questions

- Which stored value the recovered signer must match (the owner, or an attestation authority set by setAttestation), and whether the ERC-1271 check serves the filler's own orders or outside callers.
