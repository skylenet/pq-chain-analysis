---
id: contract-0895f267-rotate-signer-before-migrating
format: 2
title: Attestation registry's issuer signatures stop if an issuer takes code
status: candidate
severity: INFORMATIONAL
justification: Issuer signatures are compared with stored issuers, and a role-gated setter can replace them before any migration.
category: migration-notice
pattern: PQ-17
study:
as_of: 2026-12-09
block: 26590000
contract:
  address: "0x0895f267471ca654795cf2d341cda888538ae483"
  name:
  project:
  label:
  code: bytecode
  code_url: https://etherscan.io/address/0x0895f267471ca654795cf2d341cda888538ae483#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x14eb1b35cd2da4a1940bca21845a11f408357889"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: liveness
action: Re-key an issuer with setTokenIssuer, or keep issuer accounts as plain keys, before any issuer migrates.
evidence_level: bytecode
checks:
- id: ecrecover
  bytecode: "0x0895f267471ca654795cf2d341cda888538ae483"
  has: 60019060a0016020604051602081039080840390855afa
  says: the code calls the ecrecover precompile in the OZ try-recover layout
  for: [what, evidence-1]
- id: issuer-setter
  selector: "0x0895f267471ca654795cf2d341cda888538ae483"
  fn: setTokenIssuer(address,address)
  says: the code stores a signer per token, replaceable later
  for: [what, action]
- id: attest
  selector: "0x0895f267471ca654795cf2d341cda888538ae483"
  fn: attest(bytes32,uint8,uint64,bytes32,bytes32,string)
  says: the code takes attestations as split v, r, s signatures with an expiry, beside signature errors and per-user nonces
  for: [what]
- id: admin
  call: "0x0895f267471ca654795cf2d341cda888538ae483"
  fn: defaultAdmin()(address)
  is: "0x14eb1b35cd2da4a1940bca21845a11f408357889"
  says: the default admin (a Safe proxy, 123 bytes of code) at the block
  for: [what, evidence-2, justification]
- id: guard
  call: "0x0895f267471ca654795cf2d341cda888538ae483"
  data: "0x32121d2a00000000000000000000000011111111111111111111111111111111111111110000000000000000000000002222222222222222222222222222222222222222"
  from: "0x000000000000000000000000000000000000c0de"
  reverts_with: "0xe2517d3f"
  says: a simulated setTokenIssuer from a non-role caller reverts with AccessControlUnauthorizedAccount
  for: [action, justification]
- id: sweep
  ref: https://github.com/ethereum/pq-chain-analysis/blob/c195e945cb142b34eb671c9b87dadddad77c5ff3/review/sweeps/post-snapshot-rows.tsv#L432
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

An unverified attestation registry stores a signer per token and verifies signed attestations (v, r, s with expiry and per-user nonces) with the ecrecover precompile against stored values.

## Evidence

- The [code](https://etherscan.io/address/0x0895f267471ca654795cf2d341cda888538ae483#code) carries `setTokenIssuer(address,address)`, `attest(bytes32,uint8,uint64,bytes32,bytes32,string)`, `registerEntity`, `revokeEntity` and an ecrecover callsite.
- `defaultAdmin()` reads 0x14eb1b35…7889, a Safe proxy, and a simulated setTokenIssuer from a non-role caller reverts with AccessControlUnauthorizedAccount at block 26,590,000 ([the account](https://etherscan.io/address/0x0895f267471ca654795cf2d341cda888538ae483)).

## Reviewer notes

### Mechanism

The contract is a legal/issuer registry for tokens: entities register (registerEntity, getEntity, entityStatus with revocation), instruments link to entities (LINK_INSTRUMENT_TYPEHASH, getInstrument), and attestations carry legal-opinion-style evidence (MissingEvidence, MissingLegalOpinion, InvalidLevel). AccessControl roles: DEFAULT_ADMIN_ROLE, PAUSER_ROLE, REVOKER_ROLE, VERIFIER_ROLE; OZ Ownable2Step-style default-admin delay setters beside them. setTokenIssuer(address,address) stores the signing key per token; attest(...) verifies a split signature with expiry and nonces over an EIP-712 domain. The recovered signer's exact match target is not decoded from bytecode, but the sweep's eq_storage flag and the issuer-per-token shape agree on a stored-value comparison. Under EIP-8151 an issuer's account with real code stops verifying.

### Checks

- eth_getCode at block 26,590,000: 18,748 bytes; no EIP-7702 designator; not a proxy; Sourcify and Blockscout hold no verified source
- tokenRegistry() reads 0x144d624a…a3ca; the admin Safe proxy's masterCopy matches the common Safe singleton
- value at block 26,590,000: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26590000.
- 2026-12-10: judged from bytecode and calls (task #536, rows 421 to 500).

### Questions

- Which stored value the recovered attestation signer must match, and whether any token issuer is set at the block.
