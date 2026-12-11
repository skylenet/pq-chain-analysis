---
id: savantbridgevault-b9638440-release-signer
format: 2
title: Savant bridge vault would release locked NFTs on one ECDSA signer key
status: candidate
severity: MEDIUM
justification: Once a signer is set, one forged key releases every locked Savant; no upgrade, so a new vault is the fix.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xb96384401cf0493f5280a8b1f1d76935b0111000"
  name: "SavantBridgeVault"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0xb96384401cf0493f5280a8b1f1d76935b0111000#code
  proxy_of:
  copies: 1
  family:
  upgradeable: "no"
  admin: "0x0c4d5b52d118796b53cdd4f80d8697a788e96b07"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: Do not set an ECDSA release signer; release through a vault that checks post-quantum signatures.
evidence_level: source
checks:
- id: recover
  source: '0xb96384401cf0493f5280a8b1f1d76935b0111000'
  file: src/SavantBridgeVault.sol
  line: 119
  has: if (ECDSA.recover(digest, signature) != signer) revert InvalidVoucher();
  says: release recovers the voucher signature with ECDSA and requires the release signer
  for:
  - what
  - evidence-1
  - justification
- id: disabled
  source: '0xb96384401cf0493f5280a8b1f1d76935b0111000'
  file: src/SavantBridgeVault.sol
  line: 105
  has: if (signer == address(0)) revert ReleasesDisabled();
  says: release is off while no signer is set
  for:
  - what
  - evidence-1
- id: signer
  call: '0xb96384401cf0493f5280a8b1f1d76935b0111000'
  fn: releaseSigner()(address)
  is: '0x0000000000000000000000000000000000000000'
  says: no release signer is set at the block
  for:
  - what
  - evidence-1
- id: release
  source: '0xb96384401cf0493f5280a8b1f1d76935b0111000'
  file: src/SavantBridgeVault.sol
  line: 126
  has: savants.transferFrom(address(this), to, id);
  says: a signed voucher sends each named NFT to the recipient
  for:
  - what
  - evidence-2
  - justification
- id: lock
  source: '0xb96384401cf0493f5280a8b1f1d76935b0111000'
  file: src/SavantBridgeVault.sol
  line: 84
  has: savants.transferFrom(msg.sender, address(this), id);
  says: users lock their Savants in the vault with bridgeIn
  for:
  - whose
  - evidence-2
- id: setter
  source: '0xb96384401cf0493f5280a8b1f1d76935b0111000'
  file: src/SavantBridgeVault.sol
  line: 186
  has: function setReleaseSigner(address signer) external onlyOwner {
  says: the owner sets the release signer at any time
  for:
  - what
  - evidence-3
  - notes
- id: owner
  call: '0xb96384401cf0493f5280a8b1f1d76935b0111000'
  fn: owner()(address)
  is: '0x0C4D5B52D118796B53Cdd4f80d8697a788e96b07'
  says: the owner, an account that has sent 194 transactions
  for:
  - evidence-3
  - notes
- id: noupgrade
  source: '0xb96384401cf0493f5280a8b1f1d76935b0111000'
  file: src/SavantBridgeVault.sol
  line: 24
  has: contract SavantBridgeVault is Ownable, EIP712 {
  says: the vault inherits no upgrade mechanism
  for:
  - evidence-3
  - justification
sources:
- who: "parithosh:01a257ba-645f"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

Users lock Savant NFTs in this vault to bridge them, and release sends locked NFTs to a recipient on a voucher signed with ECDSA by the release signer. No signer is set today, so release is off until the owner sets one; from then a quantum attacker with that key could release every locked NFT.

## Evidence

- [release](https://etherscan.io/address/0xb96384401cf0493f5280a8b1f1d76935b0111000#code) recovers the voucher signature with ECDSA and requires the stored release signer; with none set, it reverts.
- A signed voucher [sends each locked NFT](https://etherscan.io/address/0xb96384401cf0493f5280a8b1f1d76935b0111000#code) to its recipient; bridgeIn locks users' Savants here.
- The [owner](https://etherscan.io/address/0xb96384401cf0493f5280a8b1f1d76935b0111000#readContract) can set the signer at any time, and the vault has no upgrade.

## Reviewer notes

### Mechanism

release (SavantBridgeVault.sol 98-131) reverts while releaseSigner is zero (105); otherwise it hashes recipient, ids and deadline (EIP-712), requires ECDSA.recover to equal the signer (119), and transfers each bridged id to the recipient (126). bridgeIn (74-89) locks users' NFTs while the bridge is open. releaseSigner is zero at the block, so the path is dormant; setReleaseSigner (186) is onlyOwner, and the owner 0x0c4d5b52 is a live account (nonce 194). adminRescue and adminReturnToBridger let the owner move NFTs without a signature. The contract inherits Ownable and EIP712, with no upgrade. Rated MEDIUM (exposure rubric, step 3): no upgrade; the fix is a vault with a post-quantum signer.

### Checks

- eth_getCode at block 26,600,000: 5,232 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone
- not a proxy: no DELEGATECALL opcode and no upgradeTo, upgradeToAndCall or upgrade selector
- owner() at block 26,600,000: 0x0c4d5b52d118796b53cdd4f80d8697a788e96b07
- Sourcify/Blockscout for 0xb96384401cf0493f5280a8b1f1d76935b0111000: verified, name SavantBridgeVault
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Project left empty: no check names the team.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
