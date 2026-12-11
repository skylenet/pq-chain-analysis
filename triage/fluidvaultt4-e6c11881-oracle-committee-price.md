---
id: fluidvaultt4-e6c11881-oracle-committee-price
format: 2
title: "Fluid's cbBTC / USDT vault lends on reports a quantum computer could forge"
status: candidate
severity: MEDIUM
justification: "A forged BTC / USD report sets the price, letting a borrower take more debt; a governance vote can switch the oracle."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xe6c11881fa562e1553ac3877d3a2306e84c237ef"
  name: "FluidVaultT4"
  project: fluid
  label:
  code: verified
  code_url: https://etherscan.io/address/0xe6c11881fa562e1553ac3877d3a2306e84c237ef#code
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
- id: vault-oracle-derive
  source: "0xa87c5bc0c948389148867bdf089792eb31e6f8c4"
  file: "contracts/protocols/vault/vaultTypesCommon/coreModule/mainOperate.sol"
  line: 400
  has: "AddressCalcs.addressCalc(DEPLOYER_CONTRACT, ((o_.vaultVariables2 >> 92) & X30))"
  says: "a borrow reads the price from the oracle derived from the deployer and the vault's 30-bit nonce"
  for: [what, evidence-1, notes]
- id: vault-cf
  source: "0xa87c5bc0c948389148867bdf089792eb31e6f8c4"
  file: "contracts/protocols/vault/vaultTypesCommon/coreModule/mainOperate.sol"
  line: 434
  has: "revert FluidVaultError(ErrorTypes.Vault__PositionAboveCF);"
  says: "a position above the collateral factor at that price is refused, and one below it goes through"
  for: [what, evidence-1, notes]
- id: vault-borrow
  source: "0xa87c5bc0c948389148867bdf089792eb31e6f8c4"
  file: "contracts/protocols/vault/vaultT4/coreModule/mainOperate.sol"
  line: 59
  has: "BORROW.borrow(uint(newDebtToken0_)"
  says: "the borrowed tokens are paid out of the debt pool"
  for: [what, notes]
- id: project
  source: "0xe6c11881fa562e1553ac3877d3a2306e84c237ef"
  file: "contracts/protocols/vault/vaultT4/coreModule/main.sol"
  line: 7
  has: "Fluid \"VaultT4\" (Vault Type 4). Fluid vault protocol main contract."
  says: "the verified source names Fluid"
  for: [project]
- id: vault-config
  call: "0xe6c11881fa562e1553ac3877d3a2306e84c237ef"
  fn: "constantsView()(address,address,address,address,address,address,address,address,address,address,address,address,uint256,uint256,bytes32,bytes32,bytes32,bytes32)"
  is: ["0x52aa899454998be5b000ad077a46bbe360f4e497", "0x324c5dc1fc42c7a4d43d92df1eba58a54d13bf2d", "0xa87c5bc0c948389148867bdf089792eb31e6f8c4", "0x644e0b92ef00847184acb0679d2f116d1fa66659", "0xb6ff36e7d04e6017e0323f1f92a8184370d48907", "0x4ec7b668baf70d4a4b0fc7941a7708a07b6d45be", "0xd0810e5cf08dcde266ecebef40cad806c7768d72", "0xd0810e5cf08dcde266ecebef40cad806c7768d72", "0xcbb7c0000ab88b473b1f5afd9ef808440eed33bf", "0xdac17f958d2ee523a2206206994597c13d831ec7", "0xcbb7c0000ab88b473b1f5afd9ef808440eed33bf", "0xdac17f958d2ee523a2206206994597c13d831ec7", 105, 40000, "0x0000000000000000000000000000000000000000000000000000000000000000", "0x0000000000000000000000000000000000000000000000000000000000000000", "0x340002154be4a6a31000a403ef6300d115671760c70e69baa7494e70bacee1f3", "0xd79f09b4bb1422f94868e09ab0cfdf97adeef50b818547c142d32e62d8b58f8c"]
  says: "the vault's deployer is FluidContractFactory 0x4ec7b668 and its operate implementation is 0xa87c5bc0"
  for: [what, evidence-1, notes]
- id: vault-slot1
  call: "0xe6c11881fa562e1553ac3877d3a2306e84c237ef"
  fn: "readFromStorage(bytes32)(uint256)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000001"]
  is: 9253540062647625867452169727574132241947754497
  says: "the configuration word holds oracle nonce 111 in bits 92-121"
  for: [what, evidence-1, notes]
- id: oracle-name
  call: "0x612d2e3198a5ce0c25094ddba59c95b770d5da86"
  fn: "infoName()(string)"
  is: "CBBTC/USDT dbtSh. per 1 colSh."
  says: "the derived oracle names this vault's pair"
  for: [what, evidence-1, notes]
- id: oracle-cl
  call: "0x612d2e3198a5ce0c25094ddba59c95b770d5da86"
  fn: "chainlinkOracleData()(uint256,address,bool,uint256,address,bool,uint256,address,bool,uint256)"
  is: [483544732961339398266393119346, "0xf4030086522a5beea4988f8ca5b36dbc97bee88c", false, 48332470560150000000000000000000, "0x3e7d1eab13ad0104d2750b8863b489d65364e32d", true, 10004552371465587986501497, "0x0000000000000000000000000000000000000000", false, 0]
  says: "the oracle's conversion price comes from these Chainlink proxies"
  for: [what, evidence-2, notes]
- id: feed1-desc
  call: "0xf4030086522a5beea4988f8ca5b36dbc97bee88c"
  fn: "description()(string)"
  is: "BTC / USD"
  says: "the proxy names itself BTC / USD"
  for: [evidence-2, notes]
- id: feed1-agg
  call: "0xf4030086522a5beea4988f8ca5b36dbc97bee88c"
  fn: "aggregator()(address)"
  is: "0x4a3411ac2948b33c69666b35cc6d055b27ea84f1"
  says: "the proxy reads the OCR aggregator 0x4a3411ac"
  for: [evidence-2]
- id: agg1-sig
  source: "0x4a3411ac2948b33c69666b35cc6d055b27ea84f1"
  file: "src/OCR2Aggregator.sol"
  line: 677
  has: "address signerAddress = ecrecover(h, uint8(rawVs[i])+27, rs[i], ss[i]);"
  says: "each node signature on a report is checked with ECDSA recovery"
  for: [what, evidence-2]
- id: agg1-count
  source: "0x4a3411ac2948b33c69666b35cc6d055b27ea84f1"
  file: "src/OCR2Aggregator.sol"
  line: 665
  has: "require(rs.length == hotVars.f + 1, \"wrong number of signatures\");"
  says: "a report needs f + 1 signatures"
  for: [notes]
- id: feed2-desc
  call: "0x3e7d1eab13ad0104d2750b8863b489d65364e32d"
  fn: "description()(string)"
  is: "USDT / USD"
  says: "the proxy names itself USDT / USD"
  for: [evidence-2, notes]
- id: feed2-agg
  call: "0x3e7d1eab13ad0104d2750b8863b489d65364e32d"
  fn: "aggregator()(address)"
  is: "0x9c41663bb8d6800c8050e2fbf98e86ad01c973e3"
  says: "the proxy reads the OCR aggregator 0x9c41663b"
  for: [evidence-2]
- id: agg2-sig
  source: "0x9c41663bb8d6800c8050e2fbf98e86ad01c973e3"
  file: "src/OCR2Aggregator.sol"
  line: 677
  has: "address signerAddress = ecrecover(h, uint8(rawVs[i])+27, rs[i], ss[i]);"
  says: "each node signature on a report is checked with ECDSA recovery"
  for: [what, evidence-2]
- id: agg2-count
  source: "0x9c41663bb8d6800c8050e2fbf98e86ad01c973e3"
  file: "src/OCR2Aggregator.sol"
  line: 665
  has: "require(rs.length == hotVars.f + 1, \"wrong number of signatures\");"
  says: "a report needs f + 1 signatures"
  for: [notes]
- id: oracle-read
  source: "0x612d2e3198a5ce0c25094ddba59c95b770d5da86"
  file: "contracts/oracle/implementations/chainlinkOracleImpl.sol"
  line: 150
  has: "try feed_.latestRoundData()"
  says: "the oracle reads each feed with latestRoundData and no bound of its own"
  for: [what, notes]
- id: vault-auth
  source: "0xe6c11881fa562e1553ac3877d3a2306e84c237ef"
  file: "contracts/protocols/vault/vaultTypesCommon/coreModule/main.sol"
  line: 805
  has: "isVaultAuth(address(this), msg.sender)"
  says: "only an auth of the vault factory reaches the vault's admin module"
  for: [justification, action, notes, upgradeable, admin]
- id: update-oracle
  source: "0x644e0b92ef00847184acb0679d2f116d1fa66659"
  file: "contracts/protocols/vault/vaultTypesCommon/adminModule/main.sol"
  line: 162
  has: "function updateOracle(uint newOracleNonce_)"
  says: "the admin module replaces the vault's oracle with another derived one"
  for: [justification, action, notes, upgradeable]
- id: factory-auth
  call: "0x324c5dc1fc42c7a4d43d92df1eba58a54d13bf2d"
  fn: "isGlobalAuth(address)(bool)"
  args: ["0x2386dc45added673317ef068992f19421b481f4c"]
  is: true
  says: "Fluid's governance timelock is a global auth of the vault factory"
  for: [justification, action, notes, admin]
- id: tl-gov
  storage: "0x52aa899454998be5b000ad077a46bbe360f4e497"
  slot: "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
  is: "0x0000000000000000000000002386dc45added673317ef068992f19421b481f4c"
  says: "the Liquidity proxy's admin is that timelock"
  for: [notes]

sources:
- who: "skylenet:T-01a26241-0c96-7246-b52e-e3d612eddbb8"
  date: 2026-12-11
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

Fluid's cbBTC / USDT vault lends a debt position against a cbBTC / USDT collateral position at its oracle's price. The oracle converts the pool's reserves with Chainlink's BTC / USD and USDT / USD reports, signed by node keys with ECDSA; a forged report lets a borrower over-borrow.

## Evidence

- The [vault](https://etherscan.io/address/0xe6c11881fa562e1553ac3877d3a2306e84c237ef#code) derives its oracle from the factory and a nonce, and refuses a position above its collateral factor.
- The [oracle](https://etherscan.io/address/0x612d2e3198a5ce0c25094ddba59c95b770d5da86#code) converts the pool's reserves with Chainlink's BTC / USD and USDT / USD report.
- Each proxy reads an [OCR aggregator](https://etherscan.io/address/0x4a3411ac2948b33c69666b35cc6d055b27ea84f1#code) that recovers every node signature with ecrecover; a report needs f + 1 keys.

## Reviewer notes

### Mechanism

The vault is a FluidVaultT4: its collateral and debt are both positions in the cbBTC / USDT DEX pool (0xd0810e5cf08dcde266ecebef40cad806c7768d72). The oracle is not stored: vaultVariables2 bits 92-121 hold a 30-bit nonce (readFromStorage(1)), and the operate implementation 0xa87c5bc0c948389148867bdf089792eb31e6f8c4 computes the oracle with AddressCalcs.addressCalc(DEPLOYER_CONTRACT, nonce) at mainOperate.sol line 400. The deployer is FluidContractFactory 0x4ec7b668baf70d4a4b0fc7941a7708a07b6d45be; nonce 111 gives 0x612d2e3198a5ce0c25094ddba59c95b770d5da86, whose infoName is CBBTC/USDT dbtSh. per 1 colSh. The collateral-factor check is line 434; the borrow is paid out of the debt pool at vaultT4/mainOperate.sol line 59. The oracle is DexSmartT4CLOracle: its conversion price is _getChainlinkExchangeRate() (conversionPriceCL.sol line 33) over BTC / USD 0xf4030086522a5beea4988f8ca5b36dbc97bee88c (aggregator 0x4a3411ac2948b33c69666b35cc6d055b27ea84f1), USDT / USD 0x3e7d1eab13ad0104d2750b8863b489d65364e32d (aggregator 0x9c41663bb8d6800c8050e2fbf98e86ad01c973e3), each read with latestRoundData and no bound of its own (chainlinkOracleImpl.sol line 150). Each aggregator needs f + 1 signatures (OCR2Aggregator.sol line 665), recovered with ecrecover (line 677). The admin module 0x644e0b92ef00847184acb0679d2f116d1fa66659 can set another nonce through updateOracle (adminModule line 162), reached only through the factory's global auth, the InstaTimelock 0x2386dc45added673317ef068992f19421b481f4c (isGlobalAuth true).

### Checks

- The oracle address is not stored: it was derived from the deployer and the 30-bit nonce, and the derived address's infoName names this vault's pair. No check binds the vault to it directly.
- The vault holds $0 at block 26,600,000; deposits sit in the DEX and the Liquidity layer, so the exposure is what it has lent out.
- Who can fix it: the admin module sets another nonce through updateOracle (line 162), reached only through the factory's global auth, Fluid's InstaTimelock 0x2386dc45added673317ef068992f19421b481f4c. Rated MEDIUM: the fix is a governance vote.
- eth_getCode at block 26,600,000: 23,008 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone. The vault delegatecalls its operate and admin implementations, so the tool left upgradeable empty; config-only is stated with the updateOracle and factory-auth checks. owner() and admin() gave no answer.
- Sourcify for 0xe6c11881fa562e1553ac3877d3a2306e84c237ef: verified, name FluidVaultT4. value: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
- 2026-12-10: judgment written for issue #1276; proposed MEDIUM (a governance timelock changes the oracle).
