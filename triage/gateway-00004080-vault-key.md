---
id: gateway-00004080-vault-key
format: 2
title: Bridge gateway mints and pays out tokens on one vault key's ECDSA signature
status: candidate
severity: MEDIUM
justification: One forged vault key mints or pays out bridged tokens; the gateway's authority can upgrade it to another scheme.
category: quantum-exposure
pattern: PQ-4
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x00004080d86e1077ce96e67c1b167ff105025307"
  name: "Gateway"
  project:
  label:
  code: verified
  code_url: https://etherscan.io/address/0x00004080d86e1077ce96e67c1b167ff105025307#code
  proxy_of: "0xaeefd74bc036f1b94ac8c05d0410968cd874e45c"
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
action: Upgrade the gateway to verify bridge orders with a post-quantum scheme.
evidence_level: source
checks:
- id: ecdsa
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: contracts/Gateway.sol
  line: 127
  has: address signer = ECDSA.recover(hash, signature);
  says: the order signature is recovered with ECDSA
  for:
  - what
  - evidence-1
  - justification
- id: match
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: contracts/Gateway.sol
  lines:
  - 128
  - 131
  has: if (tssAddr != vaultAddr) revert invalid_vault();
  says: the recovered address must be the vault's, and the vault must be the stored active or retired one
  for:
  - what
  - evidence-1
- id: migrate
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: contracts/Gateway.sol
  lines:
  - 99
  - 100
  has: _updateTSS(txItem.orderId, bridgeItem.sequence, bridgeItem.payload);
  says: a signed MIGRATE order calls _updateTSS
  for:
  - notes
- id: update
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: contracts/Gateway.sol
  lines:
  - 109
  - 114
  has: activeTssAddress = Utils.getAddressFromPublicKey(newVault);
  says: _updateTSS installs the new vault key
  for:
  - notes
- id: vault
  call: '0x00004080d86e1077ce96e67c1b167ff105025307'
  fn: activeTssAddress()(address)
  is: '0xbd2fA76D44F1783E26115f8272dcD5f96c81b75d'
  says: the vault address set at the block
  for:
  - what
  - evidence-1
- id: active
  call: '0x00004080d86e1077ce96e67c1b167ff105025307'
  fn: paused()(bool)
  is: false
  says: the gateway is not paused
  for:
  - notes
- id: deposit
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: contracts/base/BaseGateway.sol
  line: 146
  has: address outToken = _safeReceiveToken(token, user, amount);
  says: users' tokens are taken in on deposit
  for:
  - whose
  - evidence-2
- id: payout
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: contracts/base/BaseGateway.sol
  line: 207
  has: function _bridgeTokenIn(
  says: incoming transfers pay the receiver named in the order
  for:
  - what
  - evidence-2
- id: mint
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: contracts/base/BaseGateway.sol
  line: 314
  has: IMintableToken(_token).mint(address(this), _amount);
  says: a signed transfer mints a mintable token before paying it out
  for:
  - what
  - evidence-2
  - justification
- id: transferout
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: contracts/base/BaseGateway.sol
  line: 214
  has: if (_safeTransferOut(txItem.token, to, txItem.amount, needCall)) {
  says: the order's token and amount go to the order's receiver
  for:
  - what
  - evidence-2
- id: upgrade
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: '@mapprotocol/common-contracts/contracts/base/BaseImplementation.sol'
  line: 33
  has: function _authorizeUpgrade(address newImplementation) internal virtual override restricted { }
  says: upgrades are restricted to the gateway's access manager
  for:
  - evidence-3
  - justification
  - action
- id: pubkey
  source: '0xaeefd74bc036f1b94ac8c05d0410968cd874e45c'
  file: contracts/Gateway.sol
  line: 34
  has: activeTss = _tss;
  says: the vault's full public key is stored on chain
  for:
  - evidence-3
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

This gateway pays out, or mints, bridged tokens on an incoming order only when the active vault key signs it with ECDSA and the key's public key is stored on chain. A quantum attacker who derives the vault key can sign orders that pay out or mint tokens to any address.

## Evidence

- [_checkVaultSignature](https://etherscan.io/address/0xaeefd74bc036f1b94ac8c05d0410968cd874e45c#code) recovers the order signature with ECDSA and requires the stored active vault address.
- [bridgeIn](https://etherscan.io/address/0xaeefd74bc036f1b94ac8c05d0410968cd874e45c#code) then mints a mintable token or pays the order's amount to its receiver.
- The vault's [public key](https://etherscan.io/address/0x00004080d86e1077ce96e67c1b167ff105025307#readProxyContract) is stored on chain, and the access manager can upgrade the gateway.

## Reviewer notes

### Mechanism

Proxy 0x00004080 runs Gateway 0xaeefd74b. bridgeIn (Gateway.sol 66-107, whenNotPaused, any caller) marks the order executed and calls _checkVaultSignature (119-138): ECDSA.recover of the order hash must equal the address of the vault public key in the item, which must be activeTssAddress (or the retired one for older sequences). TRANSFER and REFUND orders then mint a mintable token to the gateway (_checkAndMint, BaseGateway 312-314) and pay the receiver (_bridgeTokenIn, 207-214); a MIGRATE order signed the same way installs a new vault key. The active key is a threshold (TSS) ECDSA key, one secp256k1 key to the contract, and its public key is in storage (activeTss), so a quantum attacker needs no signature to derive it. The gateway is not paused. _authorizeUpgrade is restricted by the AccessManager authority. Rated MEDIUM (exposure rubric, step 3): the fix is an upgrade.

### Checks

- eth_getCode at block 26,600,000: 170 bytes
- EIP-1967 implementation slot at block 26,600,000: 0xaeefd74bc036f1b94ac8c05d0410968cd874e45c
- EIP-1967 admin slot empty; the implementation has an upgrade function; owner() at block 26,600,000: no answer
- the verified source of 0xaeefd74bc036f1b94ac8c05d0410968cd874e45c can upgrade: _authorizeUpgrade in BaseImplementation does not always revert
- Sourcify/Blockscout for 0x00004080d86e1077ce96e67c1b167ff105025307: verified, name ERC1967Proxy
- Sourcify/Blockscout for 0xaeefd74bc036f1b94ac8c05d0410968cd874e45c: verified, name Gateway
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0
- Checks taken over from the migration notice on the same address, re-read at block 26,600,000.
- Project left empty: no check names the team; the source imports @mapprotocol libraries, a lead only.

### History

- 2026-12-11: scaffolded by tools/new_finding.py at block 26600000.
