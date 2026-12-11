---
id: notfungibleavatars-f658cfa5-rotate-signer-before-migrating
format: 2
title: "Ticket moves stop if the ticket signer key takes real code"
status: candidate
severity: INFORMATIONAL
justification: Breaks only if the ticket signer's account takes real code; the owner can set another signer.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0xf658cfa510d8daa57179347770f3b7901af1199d"
  name: "NotFungibleAvatars"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xf658cfa510d8daa57179347770f3b7901af1199d#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0xb9151912e5235bfcd6a84bad91602b1d689e7f22"
value:
  usd: 0
  whose:
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: "Set a fresh ticket signer with setSigner before the current signer key's account takes real code."
evidence_level: source
sources:
- who: "CPerezz:01a257fe (post-snapshot scan, #465)"
  date: 2026-12-09
  by: ai-assisted
  verdict: reported
  rating: INFORMATIONAL
- who: "skylenet:T-01a261d8-cdfb-7694-8f39-e9ea814d49bd"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This avatar contract moves waiting tickets between wallets only with a signature from its signer key, recovered with ECDSA. If that key's account takes real code, ticket moves stop until the owner sets another signer.

## Evidence

- [the move](https://etherscan.io/address/0xf658cfa510d8daa57179347770f3b7901af1199d#code) recovers the signer with ECDSA and requires it to equal the stored signer (line 204).
- [the contract](https://etherscan.io/address/0xf658cfa510d8daa57179347770f3b7901af1199d#readContract) names its signer, a plain key, and an owner who alone can replace it.

## Reviewer notes

### Mechanism

moveTickets (NotFungibleAvatars.sol, line 199) recovers at line 203 and requires the result to equal signer (line 204); a second signed route checks the same signer at line 243. setSigner (line 389) is onlyOwner. signer() is 0x6047...6597. Under EIP-8151 a signer whose account has real code is not recovered, so ticket moves revert BadSignature.

### Checks

- Header facts at block 26,590,000; row 665 of the post-snapshot rows (#465, task #1437), family 0xd3d46922.
- signer() is 0x6047...6597, a plain key.
- Not read here: whether tickets are waiting to move.

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from the source source (task #1437).

