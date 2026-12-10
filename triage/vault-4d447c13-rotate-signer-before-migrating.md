---
id: vault-4d447c13-rotate-signer-before-migrating
format: 2
title: "The three-signer vault tolerates one migrated signer, not two"
status: candidate
severity: "INFORMATIONAL"
justification: "Breaks only if signers' accounts take real code; two of three must sign, and the vault can rotate."
category: "migration-notice"
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x4d447c132881477350e526fc5b4d7cd4ca1dbf0f"
  name: "Vault"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x4d447c132881477350e526fc5b4d7cd4ca1dbf0f#code
  proxy_of:
  copies: 1
  family: "0x4d677d7885814608432b47dc17ecc304bff564f4980547b72afd12e78025c91a"
  upgradeable: "no"
  admin:
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: "funds-locked"
action: "Rotate a signer with a RotateSigner operation before its account takes real code."
evidence_level: "source"
checks:
- id: two-of-three
  source: "0x4d447c132881477350e526fc5b4d7cd4ca1dbf0f"
  file: src/Vault.sol
  lines: [376, 377]
  has: "if (approvers != (_A | _B) && approvers != (_A | _C) && approvers != (_B | _C)) {"
  says: spending needs two of the three signers' signatures
  for: [what, evidence-1]
- id: signer-check
  source: "0x4d447c132881477350e526fc5b4d7cd4ca1dbf0f"
  file: src/Vault.sol
  lines: [630, 639]
  has: "return SignatureCheckerLib.isValidSignatureNowCalldata(signer, digest, sig);"
  says: each slot's signature must recover to the stored signer of that slot
  for: [what, evidence-1]
- id: rotate
  source: "0x4d447c132881477350e526fc5b4d7cd4ca1dbf0f"
  file: src/Vault.sol
  lines: [647, 649]
  has: "} else if (kind == OpKind.RotateSigner) {"
  says: the vault rotates a signer through its own two-of-three operation
  for: [justification, action]
- id: eip
  ref: https://github.com/ethereum/EIPs/blob/8194528a2ee9a4893a398a5871c470ab0ac3b09a/EIPS/eip-8151.md
  says: ecrecover returns nothing for an account with real code; an EIP-7702 delegation still recovers
  for: [what]
sources:
- who: "skylenet:T-01a25f62-47ed-75c4-8250-1a50dd6b1c07"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
- who: "CPerezz:01a257fe (post-snapshot scan, #465)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This single-owner vault holds ETH and tokens and spends only on two of its three stored signers' signatures. A signer whose account takes real code is no longer recovered, so their slot stops counting; the other two can still spend, but a second migrated signer locks the funds until a RotateSigner operation — which itself needs two live signers — replaces one.

## Evidence

- [queue](https://etherscan.io/address/0x4d447c132881477350e526fc5b4d7cd4ca1dbf0f#code) requires two of three approvers; [_isValid](https://etherscan.io/address/0x4d447c132881477350e526fc5b4d7cd4ca1dbf0f#code) recovers each slot's signature against its stored signer; the vault's own [RotateSigner](https://etherscan.io/address/0x4d447c132881477350e526fc5b4d7cd4ca1dbf0f#code) operation replaces one.

## Reviewer notes

### Mechanism

queue and queueBatch take up to three signatures over the operation hash, one per slot: slots 0 and 2 check against signerA and signerC, slot 1 against signerB (or WebAuthn.verify against its stored coordinates when signerBy is set), each through SignatureCheckerLib.isValidSignatureNowCalldata — a code-bearing signer is asked by ERC-1271, a plain key recovered with ecrecover. The approver mask must be exactly two of the three; a signer whose account has real code fails its slot, so one migration is tolerated and two lock the vault's spending (the recovery-style delay applies when signer C takes part). A RotateSigner operation, itself needing two approvers, replaces a signer. Under EIP-8151 each migrated signer stops counting until rotation; an EIP-7702 delegation still recovers.

### Checks

- Header facts at block 26,590,000; row 388 of the post-snapshot rows (#465 scan, #527 file, task #535), family `0x4d677d78`, 1 address of the sweep runs this code.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the verified source (task #535).
