---
id: fluidvaultt1-6388eefd-oracle-committee-price
format: 2
title: "Fluid's LBTC / GHO vault lends on reports a quantum computer could forge"
status: candidate
severity: MEDIUM
justification: "Forged Chainlink reports set the price, letting a borrower take GHO; a governance vote can switch the oracle."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x6388eefd6b462662ac295d7b436cbca8651beaf4"
  name: "FluidVaultT1"
  project: fluid
  label:
  code: verified
  code_url: https://etherscan.io/address/0x6388eefd6b462662ac295d7b436cbca8651beaf4#code
  proxy_of:
  copies: 1
  family:
  upgradeable: config-only
  admin: "0x2386dc45added673317ef068992f19421b481f4c"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Switch the vault's oracle to one that no ECDSA-signed report can override, through a governance vote."
evidence_level: source
checks:
- id: vault-oracle-read
  source: "0x6388eefd6b462662ac295d7b436cbca8651beaf4"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 422
  has: "temp_ = IFluidOracle(address(uint160(o_.vaultVariables2 >> 96))).getExchangeRateOperate();"
  says: "a borrow or withdrawal reads the price from the oracle stored in the vault"
  for: [what, evidence-1]
- id: vault-cf
  source: "0x6388eefd6b462662ac295d7b436cbca8651beaf4"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 455
  has: "revert FluidVaultError(ErrorTypes.Vault__PositionAboveCF);"
  says: "a position above the collateral factor at that price is refused, and one below it goes through"
  for: [what, evidence-1, notes]
- id: vault-borrow
  source: "0x6388eefd6b462662ac295d7b436cbca8651beaf4"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 558
  has: "LIQUIDITY.operate(BORROW_TOKEN, 0, newDebt_, address(0), to_, new bytes(0));"
  says: "the borrowed tokens are paid out of Fluid's Liquidity layer"
  for: [what, notes]
- id: project
  source: "0x6388eefd6b462662ac295d7b436cbca8651beaf4"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 18
  has: "/// @notice Fluid \"VaultT1\" (Vault Type 1). Fluid vault protocol main contract."
  says: "the verified source names Fluid"
  for: [project]
- id: vault-oracle
  call: "0x6388eefd6b462662ac295d7b436cbca8651beaf4"
  fn: "readFromStorage(bytes32)(uint256)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000001"]
  is: 29312929600286319072885746159358015656372244498553300010005079234307689555728
  says: "the vault's configuration word holds the oracle 0x40ce87bb above bit 96"
  for: [what, evidence-2, notes]
- id: vault-auth
  source: "0x6388eefd6b462662ac295d7b436cbca8651beaf4"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 1280
  has: "if (!(VAULT_FACTORY.isGlobalAuth(msg.sender) || VAULT_FACTORY.isVaultAuth(address(this), msg.sender))) {"
  says: "only an auth of the vault factory reaches the vault's admin module"
  for: [justification, action, notes, upgradeable, admin]
- id: admin-fixed
  source: "0x6388eefd6b462662ac295d7b436cbca8651beaf4"
  file: "contracts/protocols/vault/vaultT1/coreModule/constantVariables.sol"
  line: 31
  has: "address internal immutable ADMIN_IMPLEMENTATION;"
  says: "the admin module the vault delegates to is fixed in its code; only its settings change"
  for: [upgradeable]
- id: update-oracle
  source: "0x5ddf07980add152d518ae463269e1a97e93ee1a9"
  file: "contracts/protocols/vault/vaultT1/adminModule/main.sol"
  line: 237
  has: "function updateOracle(address newOracle_) public _updateExchangePrice _verifyCaller {"
  says: "the admin module replaces the vault's oracle"
  for: [justification, action, notes, upgradeable]
- id: tl-auth
  call: "0x324c5dc1fc42c7a4d43d92df1eba58a54d13bf2d"
  fn: "isGlobalAuth(address)(bool)"
  args: ["0x2386dc45added673317ef068992f19421b481f4c"]
  is: true
  says: "Fluid's governance timelock 0x2386dc45 is a global auth of the vault factory"
  for: [justification, action, notes, admin]
- id: tl-gov
  storage: "0x52aa899454998be5b000ad077a46bbe360f4e497"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x0000000000000000000000002386dc45added673317ef068992f19421b481f4c"
  says: "the Liquidity proxy's admin is that timelock"
  for: [notes]
- id: oracle-hops
  call: "0x40ce87bbae34d95717aac2bc8ca8f936c0d32aa5"
  fn: "getOracleHopSources()((address,bool,uint256,uint256,uint8)[])"
  is: 
  - ["0x5c29868c58b6e15e2b962943278969ab6a7d3212", false, 10000000000000000000, 1, 2]
  - ["0xf4030086522a5beea4988f8ca5b36dbc97bee88c", false, 100000000000000000000000000000, 1, 2]
  - ["0x0000000000000000000000000000000000000000", false, 0, 0, 0]
  - ["0x0000000000000000000000000000000000000000", false, 0, 0, 0]
  - ["0x0000000000000000000000000000000000000000", false, 0, 0, 0]
  says: "the oracle's configured hops, in the order it multiplies them"
  for: [what, evidence-2, notes]
- id: oracle-read-cl
  source: "0x40ce87bbae34d95717aac2bc8ca8f936c0d32aa5"
  file: "contracts/oracle/oracles/genericOracleBase.sol"
  line: 141
  has: "rate_ = _readChainlinkSource(source_);"
  says: "a Chainlink hop is read through the Chainlink source reader"
  for: [what, evidence-2]
- id: oracle-combine
  source: "0x40ce87bbae34d95717aac2bc8ca8f936c0d32aa5"
  file: "contracts/oracle/oracles/genericOracleBase.sol"
  line: 167
  has: "rate_ = (curHopsRate_ * rate_) / (10 ** OracleUtils.RATE_OUTPUT_DECIMALS); // combine with current hops rate"
  says: "the hop's answer is multiplied into the rate"
  for: [what, notes]
- id: oracle-operate
  source: "0x40ce87bbae34d95717aac2bc8ca8f936c0d32aa5"
  file: "contracts/oracle/oracles/genericOracle.sol"
  line: 21
  has: "exchangeRate_ = _getHopsExchangeRate(true);"
  says: "the operate rate is the combined hops"
  for: [what]
- id: feed-read
  source: "0x40ce87bbae34d95717aac2bc8ca8f936c0d32aa5"
  file: "contracts/oracle/sourceReaders/chainlinkSourceReader.sol"
  line: 8
  has: "try IChainlinkAggregatorV3(feed_).latestRoundData() returns ("
  says: "the Chainlink answer is read with no bound or age check"
  for: [what, notes]
- id: feed1-desc
  call: "0x5c29868c58b6e15e2b962943278969ab6a7d3212"
  fn: "description()(string)"
  is: "LBTC / BTC"
  says: "the proxy names itself LBTC / BTC"
  for: [evidence-2, notes]
- id: feed1-agg
  call: "0x5c29868c58b6e15e2b962943278969ab6a7d3212"
  fn: "aggregator()(address)"
  is: "0x3f6047b77131ce78ab4775fee2d38b7339471a01"
  says: "the proxy reads the OCR aggregator 0x3f6047b7"
  for: [evidence-2]
- id: agg1-sig
  source: "0x3f6047b77131ce78ab4775fee2d38b7339471a01"
  file: "src/OCR2Aggregator.sol"
  line: 677
  has: "address signerAddress = ecrecover(h, uint8(rawVs[i])+27, rs[i], ss[i]);"
  says: "each node signature on a report is checked with ECDSA recovery"
  for: [what, evidence-2]
- id: feed2-desc
  call: "0xf4030086522a5beea4988f8ca5b36dbc97bee88c"
  fn: "description()(string)"
  is: "BTC / USD"
  says: "the proxy names itself BTC / USD"
  for: [evidence-2, notes]
- id: feed2-agg
  call: "0xf4030086522a5beea4988f8ca5b36dbc97bee88c"
  fn: "aggregator()(address)"
  is: "0x4a3411ac2948b33c69666b35cc6d055b27ea84f1"
  says: "the proxy reads the OCR aggregator 0x4a3411ac"
  for: [evidence-2]
- id: agg2-sig
  source: "0x4a3411ac2948b33c69666b35cc6d055b27ea84f1"
  file: "src/OCR2Aggregator.sol"
  line: 677
  has: "address signerAddress = ecrecover(h, uint8(rawVs[i])+27, rs[i], ss[i]);"
  says: "each node signature on a report is checked with ECDSA recovery"
  for: [what, evidence-2]
sources:
- who: "skylenet:T-01a261e4-32ee-770d-bba4-cdab327ffd7d"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

Fluid's LBTC / GHO vault lends GHO against LBTC at its oracle's price. The oracle multiplies the Chainlink LBTC / BTC report and the Chainlink BTC / USD report, each Chainlink answer signed by node keys with ECDSA and read with no bound. A forged report lets a borrower take GHO.

## Evidence

- The [vault](https://etherscan.io/address/0x6388eefd6b462662ac295d7b436cbca8651beaf4#code) reads its oracle's rate on every borrow and refuses a position only above its collateral factor at that rate.
- The [oracle](https://etherscan.io/address/0x40ce87bbae34d95717aac2bc8ca8f936c0d32aa5#code) multiplies the LBTC / BTC and BTC / USD Chainlink reports.
- Each proxy reads an [OCR aggregator](https://etherscan.io/address/0x3f6047b77131ce78ab4775fee2d38b7339471a01#code) that recovers every node signature with ecrecover; a report needs f + 1 keys.

## Reviewer notes

### Mechanism

The vault's operate path reads the oracle stored in vaultVariables2 (main.sol line 422), refuses a position above the collateral factor at that rate (line 455) and pays the borrow from the Liquidity layer (line 558). The FluidGenericOracle 0x40ce87bbae34d95717aac2bc8ca8f936c0d32aa5 combines a Chainlink hop on LBTC / BTC and a Chainlink hop on BTC / USD (genericOracleBase line 162); each Chainlink answer is read with latestRoundData and no bound or age check (chainlinkSourceReader line 8). The feeds are LBTC / BTC 0x5c29868c58b6e15e2b962943278969ab6a7d3212 (aggregator 0x3f6047b77131ce78ab4775fee2d38b7339471a01), BTC / USD 0xf4030086522a5beea4988f8ca5b36dbc97bee88c (aggregator 0x4a3411ac2948b33c69666b35cc6d055b27ea84f1); each aggregator needs exactly f + 1 signatures (line 665), recovered with ecrecover (line 677). A forged report sets that rate: a borrower can take more GHO than the collateral is worth, and an answer the other way lets liquidations take healthy positions.

### Checks

- Value basis held: the vault holds no tokens itself; deposits and loans sit in the Liquidity layer 0x52aa8994. At block 26,600,000 the vault owed about 5 GHO there against a borrow limit of about 1,018,551 that expands with use (read from the Liquidity layer's user borrow slot, not a check). A forged price releases up to that limit.
- Who can fix it: an auth of the vault factory calls updateOracle through the vault (lines 1280, 237). Fluid's timelock 0x2386dc45, the Liquidity layer's admin, is a global auth. Rated MEDIUM as a governance vote; the fix needs an oracle no ECDSA-signed report can override.
- Bounded: nothing else checks the price; the vault's collateral factor is applied to the forged rate itself.
- eth_getCode at block 26,600,000: 23,761 bytes
- not a proxy: the EIP-1967 implementation slot is empty; the admin module it delegates to is fixed in its code (check admin-fixed), so upgradeable is config-only
- Sourcify/Blockscout for 0x6388eefd6b462662ac295d7b436cbca8651beaf4: verified, name FluidVaultT1
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### Questions

- Does a Fluid team multisig hold a global or vault auth on the factory? Only the timelock was read; a multisig auth would make the fix one known operator's setting (LOW).

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
- 2026-12-10: judgment written for issue #1276; proposed MEDIUM.
