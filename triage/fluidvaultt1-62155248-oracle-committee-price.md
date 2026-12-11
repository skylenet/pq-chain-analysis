---
id: fluidvaultt1-62155248-oracle-committee-price
format: 2
title: "Fluid's wstETH / USDtb vault lends on reports a quantum computer could forge"
status: candidate
severity: MEDIUM
justification: "Forged Chainlink reports set the price, letting a borrower take USDtb; a governance vote can switch the oracle."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x6215524825971dd99830a155cdad91fa2a17b88a"
  name: "FluidVaultT1"
  project: fluid
  label:
  code: verified
  code_url: https://etherscan.io/address/0x6215524825971dd99830a155cdad91fa2a17b88a#code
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
  source: "0x6215524825971dd99830a155cdad91fa2a17b88a"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 422
  has: "temp_ = IFluidOracle(address(uint160(o_.vaultVariables2 >> 96))).getExchangeRateOperate();"
  says: "a borrow or withdrawal reads the price from the oracle stored in the vault"
  for: [what, evidence-1]
- id: vault-cf
  source: "0x6215524825971dd99830a155cdad91fa2a17b88a"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 455
  has: "revert FluidVaultError(ErrorTypes.Vault__PositionAboveCF);"
  says: "a position above the collateral factor at that price is refused, and one below it goes through"
  for: [what, evidence-1, notes]
- id: vault-borrow
  source: "0x6215524825971dd99830a155cdad91fa2a17b88a"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 558
  has: "LIQUIDITY.operate(BORROW_TOKEN, 0, newDebt_, address(0), to_, new bytes(0));"
  says: "the borrowed tokens are paid out of Fluid's Liquidity layer"
  for: [what, notes]
- id: project
  source: "0x6215524825971dd99830a155cdad91fa2a17b88a"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 18
  has: "/// @notice Fluid \"VaultT1\" (Vault Type 1). Fluid vault protocol main contract."
  says: "the verified source names Fluid"
  for: [project]
- id: vault-oracle
  call: "0x6215524825971dd99830a155cdad91fa2a17b88a"
  fn: "readFromStorage(bytes32)(uint256)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000001"]
  is: 34542955540950198375598091939487923502291784757711217187315016034755726550800
  says: "the vault's configuration word holds the oracle 0x4c5e9eb7 above bit 96"
  for: [what, evidence-2, notes]
- id: vault-auth
  source: "0x6215524825971dd99830a155cdad91fa2a17b88a"
  file: "contracts/protocols/vault/vaultT1/coreModule/main.sol"
  line: 1280
  has: "if (!(VAULT_FACTORY.isGlobalAuth(msg.sender) || VAULT_FACTORY.isVaultAuth(address(this), msg.sender))) {"
  says: "only an auth of the vault factory reaches the vault's admin module"
  for: [justification, action, notes, upgradeable, admin]
- id: admin-fixed
  source: "0x6215524825971dd99830a155cdad91fa2a17b88a"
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
  call: "0x4c5e9eb78ddc8654458d71357e7883ae61e38e34"
  fn: "getOracleHopSources()((address,bool,uint256,uint256,uint8)[])"
  is: 
  - ["0x2f95631d59f564d5e2dd0c028d4daf3b876d84fd", false, 1, 1, 0]
  - ["0x86392dc19c0b719886221c78ab11eb8cf5c52812", false, 1000000000, 1, 2]
  - ["0x5f4ec3df9cbd43714fe2740f5e3616155c5b8419", false, 10000000000000000000, 1, 2]
  - ["0x0000000000000000000000000000000000000000", false, 0, 0, 0]
  - ["0x0000000000000000000000000000000000000000", false, 0, 0, 0]
  says: "the oracle's configured hops, in the order it multiplies them"
  for: [what, evidence-2, notes]
- id: oracle-read-cl
  source: "0x4c5e9eb78ddc8654458d71357e7883ae61e38e34"
  file: "contracts/oracle/oracles/genericOracleBase.sol"
  line: 142
  has: "rate_ = _readChainlinkSource(source_);"
  says: "a Chainlink hop is read through the Chainlink source reader"
  for: [what, evidence-2]
- id: oracle-combine
  source: "0x4c5e9eb78ddc8654458d71357e7883ae61e38e34"
  file: "contracts/oracle/oracles/genericOracleBase.sol"
  line: 168
  has: "rate_ = (curHopsRate_ * rate_) / (10 ** OracleUtils.RATE_OUTPUT_DECIMALS); // combine with current hops rate"
  says: "the hop's answer is multiplied into the rate"
  for: [what, notes]
- id: oracle-operate
  source: "0x4c5e9eb78ddc8654458d71357e7883ae61e38e34"
  file: "contracts/oracle/oracles/genericOracle.sol"
  line: 21
  has: "exchangeRate_ = _getHopsExchangeRate(true);"
  says: "the operate rate is the combined hops"
  for: [what]
- id: feed-read
  source: "0x4c5e9eb78ddc8654458d71357e7883ae61e38e34"
  file: "contracts/oracle/sourceReaders/chainlinkSourceReader.sol"
  line: 8
  has: "try IChainlinkAggregatorV3(feed_).latestRoundData() returns ("
  says: "the Chainlink answer is read with no bound or age check"
  for: [what, notes]
- id: feed1-desc
  call: "0x86392dc19c0b719886221c78ab11eb8cf5c52812"
  fn: "description()(string)"
  is: "STETH / ETH"
  says: "the proxy names itself STETH / ETH"
  for: [evidence-2, notes]
- id: feed1-agg
  call: "0x86392dc19c0b719886221c78ab11eb8cf5c52812"
  fn: "aggregator()(address)"
  is: "0xc9c8efa84eab332d1950e5ba0a913b090775825c"
  says: "the proxy reads the OCR aggregator 0xc9c8efa8"
  for: [evidence-2]
- id: agg1-sig
  source: "0xc9c8efa84eab332d1950e5ba0a913b090775825c"
  file: "src/OCR2Aggregator.sol"
  line: 677
  has: "address signerAddress = ecrecover(h, uint8(rawVs[i])+27, rs[i], ss[i]);"
  says: "each node signature on a report is checked with ECDSA recovery"
  for: [what, evidence-2]
- id: feed2-desc
  call: "0x5f4ec3df9cbd43714fe2740f5e3616155c5b8419"
  fn: "description()(string)"
  is: "ETH / USD"
  says: "the proxy names itself ETH / USD"
  for: [evidence-2, notes]
- id: feed2-agg
  call: "0x5f4ec3df9cbd43714fe2740f5e3616155c5b8419"
  fn: "aggregator()(address)"
  is: "0x7d4e742018fb52e48b08be73d041c18b21de6fb5"
  says: "the proxy reads the OCR aggregator 0x7d4e7420"
  for: [evidence-2]
- id: agg2-sig
  source: "0x7d4e742018fb52e48b08be73d041c18b21de6fb5"
  file: "src/OCR2Aggregator.sol"
  line: 677
  has: "address signerAddress = ecrecover(h, uint8(rawVs[i])+27, rs[i], ss[i]);"
  says: "each node signature on a report is checked with ECDSA recovery"
  for: [what, evidence-2]
- id: hop-2f95
  source: "0x2f95631d59f564d5e2dd0c028d4daf3b876d84fd"
  file: "contracts/oracle/contractRates/wsteth/main.sol"
  line: 37
  has: "contract WstETHContractRate is IWstETH, IFluidOracle, FluidCenterPrice, Variables, Events {"
  says: "the hop contract is wstETH's rate"
  for: [what, notes]
sources:
- who: "skylenet:T-01a261e4-32ee-770d-bba4-cdab327ffd7d"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

Fluid's wstETH / USDtb vault lends USDtb against wstETH at its oracle's price. The oracle multiplies wstETH's rate, the Chainlink STETH / ETH report and the Chainlink ETH / USD report, each Chainlink answer signed with ECDSA. A forged report lets a borrower take USDtb.

## Evidence

- The [vault](https://etherscan.io/address/0x6215524825971dd99830a155cdad91fa2a17b88a#code) reads its oracle's rate on every borrow and refuses a position only above its collateral factor at that rate.
- The [oracle](https://etherscan.io/address/0x4c5e9eb78ddc8654458d71357e7883ae61e38e34#code) multiplies the STETH / ETH and ETH / USD Chainlink reports.
- Each proxy reads an [OCR aggregator](https://etherscan.io/address/0xc9c8efa84eab332d1950e5ba0a913b090775825c#code) that recovers every node signature with ecrecover; a report needs f + 1 keys.

## Reviewer notes

### Mechanism

The vault's operate path reads the oracle stored in vaultVariables2 (main.sol line 422), refuses a position above the collateral factor at that rate (line 455) and pays the borrow from the Liquidity layer (line 558). The FluidGenericOracle 0x4c5e9eb78ddc8654458d71357e7883ae61e38e34 combines wstETH's rate (0x2f95631d59f564d5e2dd0c028d4daf3b876d84fd), a Chainlink hop on STETH / ETH and a Chainlink hop on ETH / USD (genericOracleBase line 162); each Chainlink answer is read with latestRoundData and no bound or age check (chainlinkSourceReader line 8). The feeds are STETH / ETH 0x86392dc19c0b719886221c78ab11eb8cf5c52812 (aggregator 0xc9c8efa84eab332d1950e5ba0a913b090775825c), ETH / USD 0x5f4ec3df9cbd43714fe2740f5e3616155c5b8419 (aggregator 0x7d4e742018fb52e48b08be73d041c18b21de6fb5); each aggregator needs exactly f + 1 signatures (line 665), recovered with ecrecover (line 677). A forged report sets that rate: a borrower can take more USDtb than the collateral is worth, and an answer the other way lets liquidations take healthy positions.

### Checks

- Value basis held: the vault holds no tokens itself; deposits and loans sit in the Liquidity layer 0x52aa8994. At block 26,600,000 the vault owed about 6,317 USDtb there against a borrow limit of about 8,487,002 that expands with use (read from the Liquidity layer's user borrow slot, not a check). A forged price releases up to that limit.
- Who can fix it: an auth of the vault factory calls updateOracle through the vault (lines 1280, 237). Fluid's timelock 0x2386dc45, the Liquidity layer's admin, is a global auth. Rated MEDIUM as a governance vote; the fix needs an oracle no ECDSA-signed report can override.
- Bounded: nothing else checks the price; the vault's collateral factor is applied to the forged rate itself.
- eth_getCode at block 26,600,000: 23,761 bytes
- not a proxy: the EIP-1967 implementation slot is empty; the admin module it delegates to is fixed in its code (check admin-fixed), so upgradeable is config-only
- Sourcify/Blockscout for 0x6215524825971dd99830a155cdad91fa2a17b88a: verified, name FluidVaultT1
- value at block 26,600,000: 0.00 ETH + 0 priced tokens = $0

### Questions

- Does a Fluid team multisig hold a global or vault auth on the factory? Only the timelock was read; a multisig auth would make the fix one known operator's setting (LOW).

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
- 2026-12-10: judgment written for issue #1276; proposed MEDIUM.
