---
id: fluidvaultt1-e6214008-oracle-committee-price
format: 2
title: "Fluid's sUSDai / GHO vault lends on reports a quantum computer could forge"
status: candidate
severity: MEDIUM
justification: "Forged Chainlink reports set the price, letting a borrower take GHO; a governance vote can switch the oracle."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xe6214008ab48e27c7289c7a8a9844ca49314d05c"
  name: "FluidVaultT1"
  project: fluid
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe6214008ab48e27c7289c7a8a9844ca49314d05c#code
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
  source: "0xe6214008ab48e27c7289c7a8a9844ca49314d05c"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 422
  has: "temp_ = IFluidOracle(address(uint160(o_.vaultVariables2 >> 96))).getExchangeRateOperate();"
  says: "a borrow or withdrawal reads the price from the oracle stored in the vault"
  for: [what, evidence-1]
- id: vault-cf
  source: "0xe6214008ab48e27c7289c7a8a9844ca49314d05c"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 455
  has: "revert FluidVaultError(ErrorTypes.Vault__PositionAboveCF);"
  says: "a position above the collateral factor at that price is refused, and one below it goes through"
  for: [what, evidence-1, notes]
- id: vault-borrow
  source: "0xe6214008ab48e27c7289c7a8a9844ca49314d05c"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 558
  has: "LIQUIDITY.operate(BORROW_TOKEN, 0, newDebt_, address(0), to_, new bytes(0));"
  says: "the borrowed tokens are paid out of Fluid's Liquidity layer"
  for: [what, notes]
- id: project
  source: "0xe6214008ab48e27c7289c7a8a9844ca49314d05c"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 18
  has: "/// @notice Fluid \"VaultT1\" (Vault Type 1). Fluid vault protocol main contract."
  says: "the verified source names Fluid"
  for: [project]
- id: vault-oracle
  call: "0xe6214008ab48e27c7289c7a8a9844ca49314d05c"
  fn: "readFromStorage(bytes32)(uint256)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000001"]
  is: 1427251703963272847165755529526698386039566650056610125699596327181561636624
  says: "the vault's configuration word holds the oracle 0x0327cbbb above bit 96"
  for: [what, evidence-2, notes]
- id: vault-auth
  source: "0xe6214008ab48e27c7289c7a8a9844ca49314d05c"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 1280
  has: "if (!(VAULT_FACTORY.isGlobalAuth(msg.sender) || VAULT_FACTORY.isVaultAuth(address(this), msg.sender))) {"
  says: "only an auth of the vault factory reaches the vault's admin module"
  for: [justification, action, notes, upgradeable, admin]
- id: admin-fixed
  source: "0xe6214008ab48e27c7289c7a8a9844ca49314d05c"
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
  call: "0x0327cbbbfd3bff6f32eb0a832f00c7b382b863b4"
  fn: "getOracleHopSources()((address,bool,uint256,uint256,uint8)[])"
  is: 
  - ["0xc5d27c5d356479b681328351f1583c63051e76a0", false, 1, 1, 0]
  - ["0x0000000000000000000000000000000000000000", false, 0, 0, 0]
  - ["0x0000000000000000000000000000000000000000", false, 0, 0, 0]
  - ["0x0000000000000000000000000000000000000000", false, 0, 0, 0]
  - ["0x0000000000000000000000000000000000000000", false, 0, 0, 0]
  says: "the oracle's configured hops, in the order it multiplies them"
  for: [what, evidence-2, notes]
- id: hop-capped
  source: "0xc5d27c5d356479b681328351f1583c63051e76a0"
  file: "contracts/oracleV2/cappedRates/implementations/chainlinkCappedRate.sol"
  line: 12
  has: "return ChainlinkRateRead.positiveRateFromLatestRound(_RATE_SOURCE);"
  says: "the capped rate's new rate is the Chainlink answer"
  for: [what, evidence-2]
- id: capped-operate
  source: "0xc5d27c5d356479b681328351f1583c63051e76a0"
  file: "contracts/oracleV2/cappedRates/fluidCappedRate.sol"
  line: 550
  has: "// for col -> up APR capped (avoid overpricing exploit), down no cap"
  says: "on the operate path the cap limits increases only, so a low answer passes"
  for: [what, notes]
- id: capped-read
  source: "0xc5d27c5d356479b681328351f1583c63051e76a0"
  file: "contracts/oracleV2/cappedRates/chainlinkRateRead.sol"
  line: 12
  has: "(, answer_, , , ) = IChainlinkAggregatorV3(feed_).latestRoundData();"
  says: "the capped rate reads its feed with no age or bound check"
  for: [what, notes]
- id: capped-config
  call: "0xc5d27c5d356479b681328351f1583c63051e76a0"
  fn: "configData()(address,uint16,uint24,uint40,address,bool,bool,bool,uint256,uint24,uint24,uint256)"
  is: ["0x52aa899454998be5b000ad077a46bbe360f4e497", 5, 90000, 1796879711, "0x0fbe44b96320ebd455ff9cce0781fa9a83ddee7a", false, false, false, 400000, 1000000, 10000, 10000]
  says: "the capped rate reads the SUSDAI / USDAI feed and refreshes at most every 25 hours"
  for: [what, evidence-2, notes]
- id: oracle-combine
  source: "0x0327cbbbfd3bff6f32eb0a832f00c7b382b863b4"
  file: "contracts/oracle/oracles/genericOracleBase.sol"
  line: 168
  has: "rate_ = (curHopsRate_ * rate_) / (10 ** OracleUtils.RATE_OUTPUT_DECIMALS); // combine with current hops rate"
  says: "the hop's answer is the rate"
  for: [what, notes]
- id: oracle-operate
  source: "0x0327cbbbfd3bff6f32eb0a832f00c7b382b863b4"
  file: "contracts/oracle/oracles/genericOracle.sol"
  line: 21
  has: "exchangeRate_ = _getHopsExchangeRate(true);"
  says: "the operate rate is the combined hops"
  for: [what]
sources:
- who: "skylenet:T-01a261e4-32ee-770d-bba4-cdab327ffd7d"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

Fluid's sUSDai / GHO vault lends GHO against sUSDai at its oracle's price. The oracle reads a capped Chainlink SUSDAI / USDAI rate; the cap limits upward moves only, so a forged low report passes and a borrower can take GHO.

## Evidence

- The [vault](https://etherscan.io/address/0xe6214008ab48e27c7289c7a8a9844ca49314d05c#code) reads its oracle's rate on every borrow and refuses a position only above its collateral factor at that rate.
- The [oracle](https://etherscan.io/address/0x0327cbbbfd3bff6f32eb0a832f00c7b382b863b4#code) reads the SUSDAI / USDAI Chainlink report through a capped rate.
- Each proxy reads an [OCR aggregator](https://etherscan.io/address/0x718681ac045c42f1839f914b7afe9cac93f50de0#code) that recovers every node signature with ecrecover; a report needs f + 1 keys.

## Reviewer notes

### Mechanism

The vault's operate path reads the oracle stored in vaultVariables2 (main.sol line 422), refuses a position above the collateral factor at that rate (line 455) and pays the borrow from the Liquidity layer (line 558). The oracle's only hop is the FluidChainlinkCappedRate 0xc5d27c5d356479b681328351f1583c63051e76a0, whose rate comes from the SUSDAI / USDAI Chainlink proxy 0x0fbe44b96320ebd455ff9cce0781fa9a83ddee7a (aggregator 0x718681ac045c42f1839f914b7afe9cac93f50de0) read with latestRoundData and no age check (chainlinkRateRead line 12). On the operate path the rate is capped upwards by an APR limit and not downwards (fluidCappedRate line 550), so a forged low answer passes in full; the stored rate refreshes at most every 25 hours (minHeartbeat 90,000 seconds). The aggregator needs f + 1 signatures (line 665), recovered with ecrecover (line 677).

### Checks

- Value basis held: the vault holds no tokens itself; deposits and loans sit in the Liquidity layer 0x52aa8994. At block 26,600,000 the vault owed about 10 GHO there against a borrow limit of about 8,236,622 that expands with use (read from the Liquidity layer's user borrow slot, not a check). A forged price releases up to that limit.
- Who can fix it: an auth of the vault factory calls updateOracle through the vault (lines 1280, 237). Fluid's timelock 0x2386dc45, the Liquidity layer's admin, is a global auth. Rated MEDIUM as a governance vote; the fix needs an oracle no ECDSA-signed report can override.
- Bounded: the capped rate limits upward moves only; on the operate path a low answer passes uncapped.
- eth_getCode at block 26,600,000: 23,761 bytes
- not a proxy: the EIP-1967 implementation slot is empty; the admin module it delegates to is fixed in its code (check admin-fixed), so upgradeable is config-only
- Sourcify/Blockscout for 0xe6214008ab48e27c7289c7a8a9844ca49314d05c: verified, name FluidVaultT1
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### Questions

- Does a Fluid team multisig hold a global or vault auth on the factory? Only the timelock was read; a multisig auth would make the fix one known operator's setting (LOW).

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
- 2026-12-10: judgment written for issue #1276; proposed MEDIUM.
