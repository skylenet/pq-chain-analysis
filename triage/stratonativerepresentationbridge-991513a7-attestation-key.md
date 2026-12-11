---
id: stratonativerepresentationbridge-991513a7-attestation-key
format: 2
title: Representation bridge mints tokens on one attester's ECDSA signature
status: candidate
severity: MEDIUM
justification: A forged attester key, with the executor Safe's owner keys, mints unbacked tokens; an upgrade can fix it.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x991513a7fb8793fc75955821bbef488f0aa0712f"
  name: "StratoNativeRepresentationBridge"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x991513a7fb8793fc75955821bbef488f0aa0712f#code
  proxy_of: "0x92008b210e3d5e03370e5d372843a6439196d37f"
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
impact: funds-loss
action: Upgrade the bridge to check post-quantum attestation signatures before minting.
evidence_level: source
checks:
- id: recover
  source: "0x92008b210e3d5e03370e5d372843a6439196d37f"
  file: contracts/bridge/StratoNativeRepresentationBridge.sol
  line: 260
  has: "address signer = digest.recover(signatures[i]);"
  says: each attestation signature is recovered with ECDSA and must come from an enabled signer
  for: [what, evidence-1, justification]
  for:
  - what
  - evidence-1
  - justification
- id: mint-guard
  source: "0x92008b210e3d5e03370e5d372843a6439196d37f"
  file: contracts/bridge/StratoNativeRepresentationBridge.sol
  line: 170
  has: ") external onlyRole(MINT_EXECUTOR_ROLE) whenNotPaused whenMintsNotPaused {"
  says: the mint path is callable only by a mint executor
  for: [what, evidence-1]
  for:
  - what
  - evidence-2
- id: mint
  source: "0x92008b210e3d5e03370e5d372843a6439196d37f"
  file: contracts/bridge/StratoNativeRepresentationBridge.sol
  line: 177
  has: "StratoNativeRepresentationToken(attestation.representationToken).mint("
  says: the path mints representation tokens to the attestation's recipient
  for: [what]
  for:
  - what
  - evidence-2
  - justification
- id: rotate
  source: "0x92008b210e3d5e03370e5d372843a6439196d37f"
  file: contracts/bridge/StratoNativeRepresentationBridge.sol
  lines: [374, 378]
  has: "function setAttestationSigner("
  says: setAttestationSigner enables or disables a signer key
  for: [evidence-2, justification, action]
  for:
  - notes
- id: rotate-role
  call: "0x991513a7fb8793fc75955821bbef488f0aa0712f"
  fn: hasRole(bytes32,address)(bool)
  args: ["0x4110599d2acaa482abb1463b9950b5376506e9043f0ab8ec962aec422695559f", "0x95b47c329286128d9ee628770b13dd4d795cbf55"]
  is: true
  says: Safe 0x95b4…bf55 holds the attestation admin role that setAttestationSigner needs
  for: [evidence-2, action, admin]
  for:
  - notes
- id: upgrade
  source: "0x92008b210e3d5e03370e5d372843a6439196d37f"
  file: contracts/bridge/StratoNativeRepresentationBridge.sol
  line: 446
  has: "function _authorizeUpgrade(address) internal override onlyRole(UPGRADER_ROLE) {}"
  says: upgrades need the upgrader role, so the implementation is upgradeable
  for: [upgradeable, notes]
  for:
  - evidence-3
  - justification
  - action
- id: threshold
  call: "0x991513a7fb8793fc75955821bbef488f0aa0712f"
  fn: attestationThreshold()(uint8)
  is: 1
  says: one attestation signature is enough
  for: [what, evidence-3]
  for:
  - what
  - evidence-1
- id: signer-set
  call: "0x991513a7fb8793fc75955821bbef488f0aa0712f"
  fn: attestationSigners(address)(bool)
  args: ["0x0a4d939b37502cfbef11dca592c005b9753515a1"]
  is: true
  says: the signer list holds one enabled key, 0x0a4d…15a1
  for: [what, evidence-3, justification]
  for:
  - what
  - evidence-1
- id: mint-role
  call: "0x991513a7fb8793fc75955821bbef488f0aa0712f"
  fn: hasRole(bytes32,address)(bool)
  args: ["0x0e2c8d3d0c799879e89202bcf76344a42c099a15051a57a3db48ed0284ab6517", "0x8c458f866e603335ef179a63a2528f357732f5d5"]
  is: true
  says: Safe 0x8c45…f5d5 holds the mint executor role, so the path is live
  for: [what]
  for:
  - evidence-2
  - notes
sources:
- who: "parithosh:01a257ba-645f"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

This bridge mints representation tokens of assets on another chain to a recipient when its mint executor, a Safe, submits an attestation that one enabled signer signed with ECDSA. A quantum attacker who derives the signer key and the Safe's owner keys can mint any amount of those tokens.

## Evidence

- [_verifyAttestationSignatures](https://etherscan.io/address/0x92008b210e3d5e03370e5d372843a6439196d37f#code) recovers each signature with ECDSA; one enabled signer is enough.
- [mintRepresentationWithAttestation](https://etherscan.io/address/0x92008b210e3d5e03370e5d372843a6439196d37f#code), callable by the executor Safe, then mints to the attestation's recipient.
- [_authorizeUpgrade](https://etherscan.io/address/0x92008b210e3d5e03370e5d372843a6439196d37f#code) needs the upgrader role, held by a Safe, so the bridge can change its verification.

## Reviewer notes

### Mechanism

Proxy 0x991513a7 runs StratoNativeRepresentationBridge 0x92008b21. mintRepresentationWithAttestation (170-177) is onlyRole(MINT_EXECUTOR_ROLE), held by Safe 0x8c458f86, and when not paused validates the route and deadline, then _verifyAttestationSignatures recovers each signature with ECDSA (260) and needs attestationThreshold (1) enabled signers; it mints the representation token to the recipient (177). The executor Safe's owners are ECDSA keys too, so forging needs both. setAttestationSigner is ATTESTATION_ADMIN_ROLE; _authorizeUpgrade (446) needs UPGRADER_ROLE, held by Safe 0x95b47c32. Rated MEDIUM (exposure rubric, step 3): the fix is an upgrade.

### Checks

- eth_getCode at block 26,600,000: 170 bytes
- EIP-1967 implementation slot at block 26,600,000: 0x92008b210e3d5e03370e5d372843a6439196d37f
- EIP-1967 admin slot empty; the implementation has an upgrade function; owner() at block 26,600,000: no answer
- Sourcify/Blockscout for 0x991513a7fb8793fc75955821bbef488f0aa0712f: verified, name ERC1967Proxy
- Sourcify/Blockscout for 0x92008b210e3d5e03370e5d372843a6439196d37f: verified, name StratoNativeRepresentationBridge
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Checks taken over from the migration notice on the same address, re-read at block 26,600,000.
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
