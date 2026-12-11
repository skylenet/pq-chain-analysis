---
id: fluidvaultt4-469d8c79-oracle-committee-price
format: 2
title: "Fluid's USDC / ETH vault lends on reports a quantum computer could forge"
status: candidate
severity: MEDIUM
justification: "A forged USDC / ETH report sets the price, letting a borrower take more debt; a governance vote can switch the oracle."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0x469d8c7990b9072eef05d6349224621a71176213"
  name: "FluidVaultT4"
  project: fluid
  label:
  code: verified
  code_url: https://etherscan.io/address/0x469d8c7990b9072eef05d6349224621a71176213#code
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
  source: "0x5d37e6556837a99a0a319088f028e97a3e53d6ef"
  file: "contracts/protocols/vault/vaultTypesCommon/coreModule/mainOperate.sol"
  line: 400
  has: "AddressCalcs.addressCalc(DEPLOYER_CONTRACT, ((o_.vaultVariables2 >> 92) & X30))"
  says: "a borrow reads the price from the oracle derived from the deployer and the vault's 30-bit nonce"
  for: [what, evidence-1, notes]
- id: vault-cf
  source: "0x5d37e6556837a99a0a319088f028e97a3e53d6ef"
  file: "contracts/protocols/vault/vaultTypesCommon/coreModule/mainOperate.sol"
  line: 434
  has: "revert FluidVaultError(ErrorTypes.Vault__PositionAboveCF);"
  says: "a position above the collateral factor at that price is refused, and one below it goes through"
  for: [what, evidence-1, notes]
- id: vault-borrow
  source: "0x5d37e6556837a99a0a319088f028e97a3e53d6ef"
  file: "contracts/protocols/vault/vaultT4/coreModule/mainOperate.sol"
  line: 59
  has: "BORROW.borrow(uint(newDebtToken0_)"
  says: "the borrowed tokens are paid out of the debt pool"
  for: [what, notes]
- id: project
  source: "0x469d8c7990b9072eef05d6349224621a71176213"
  file: "contracts/protocols/vault/vaultT4/coreModule/main.sol"
  line: 7
  has: "Fluid \"VaultT4\" (Vault Type 4). Fluid vault protocol main contract."
  says: "the verified source names Fluid"
  for: [project]
- id: vault-config
  call: "0x469d8c7990b9072eef05d6349224621a71176213"
  fn: "constantsView()(address,address,address,address,address,address,address,address,address,address,address,address,uint256,uint256,bytes32,bytes32,bytes32,bytes32)"
  is: ["0x52aa899454998be5b000ad077a46bbe360f4e497", "0x324c5dc1fc42c7a4d43d92df1eba58a54d13bf2d", "0x5d37e6556837a99a0a319088f028e97a3e53d6ef", "0x644e0b92ef00847184acb0679d2f116d1fa66659", "0xf38478d055020bbc173734dc62d88b749eb99b59", "0x4ec7b668baf70d4a4b0fc7941a7708a07b6d45be", "0x836951eb21f3df98273517b7249dceff270d34bf", "0x836951eb21f3df98273517b7249dceff270d34bf", "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48", "0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee", "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48", "0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee", 77, 40000, "0x0000000000000000000000000000000000000000000000000000000000000000", "0x0000000000000000000000000000000000000000000000000000000000000000", "0x44e95af1a4b80e1d0a41945b4164bfd12931b0aedd85fff5741a218060df10e2", "0x629925fe56d781484b8bd1bcdd221b1ac6971f8ce2bbf1b574d486128e8558bb"]
  says: "the vault's deployer is FluidContractFactory 0x4ec7b668 and its operate implementation is 0x5d37e655"
  for: [what, evidence-1, notes]
- id: vault-slot1
  call: "0x469d8c7990b9072eef05d6349224621a71176213"
  fn: "readFromStorage(bytes32)(uint256)"
  args: ["0x0000000000000000000000000000000000000000000000000000000000000001"]
  is: 9548951456804551114503406384363387731591626753
  says: "the configuration word holds oracle nonce 410 in bits 92-121"
  for: [what, evidence-1, notes]
- id: oracle-name
  call: "0x317155c3eddb9ae57097d98b2954cb6cc7f38f6d"
  fn: "infoName()(string)"
  is: "USDC/ETH dbtSh. per 1 colSh."
  says: "the derived oracle names this vault's pair"
  for: [what, evidence-1, notes]
- id: oracle-cl
  call: "0x317155c3eddb9ae57097d98b2954cb6cc7f38f6d"
  fn: "chainlinkOracleData()(uint256,address,bool,uint256,address,bool,uint256,address,bool,uint256)"
  is: [677328446135702000000000000000000000, "0x986b5e1e1755e3c2440e960477f25201b0a8bbd4", false, 677328446135702000000000000000000000, "0x0000000000000000000000000000000000000000", false, 0, "0x0000000000000000000000000000000000000000", false, 0]
  says: "the oracle's conversion price comes from these Chainlink proxies"
  for: [what, evidence-2, notes]
- id: feed1-desc
  call: "0x986b5e1e1755e3c2440e960477f25201b0a8bbd4"
  fn: "description()(string)"
  is: "USDC / ETH"
  says: "the proxy names itself USDC / ETH"
  for: [evidence-2, notes]
- id: feed1-agg
  call: "0x986b5e1e1755e3c2440e960477f25201b0a8bbd4"
  fn: "aggregator()(address)"
  is: "0x26ae9b951f84e6c28f58a92133c30e312d42e0fe"
  says: "the proxy reads the OCR aggregator 0x26ae9b95"
  for: [evidence-2]
- id: agg1-sig
  source: "0x26ae9b951f84e6c28f58a92133c30e312d42e0fe"
  file: "src/OCR2Aggregator.sol"
  line: 677
  has: "address signerAddress = ecrecover(h, uint8(rawVs[i])+27, rs[i], ss[i]);"
  says: "each node signature on a report is checked with ECDSA recovery"
  for: [what, evidence-2]
- id: agg1-count
  source: "0x26ae9b951f84e6c28f58a92133c30e312d42e0fe"
  file: "src/OCR2Aggregator.sol"
  line: 665
  has: "require(rs.length == hotVars.f + 1, \"wrong number of signatures\");"
  says: "a report needs f + 1 signatures"
  for: [notes]
- id: oracle-read
  source: "0x317155c3eddb9ae57097d98b2954cb6cc7f38f6d"
  file: "contracts/oracleV1_DEPRECATED/implementations/chainlinkOracleImpl.sol"
  line: 150
  has: "try feed_.latestRoundData()"
  says: "the oracle reads each feed with latestRoundData and no bound of its own"
  for: [what, notes]
- id: vault-auth
  source: "0x469d8c7990b9072eef05d6349224621a71176213"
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

Fluid's USDC / ETH vault lends a debt position against a USDC / ETH collateral position at its oracle's price. The oracle converts the pool's reserves with Chainlink's USDC / ETH report, signed by node keys with ECDSA; a forged report lets a borrower over-borrow.

## Evidence

- The [vault](https://etherscan.io/address/0x469d8c7990b9072eef05d6349224621a71176213#code) derives its oracle from the factory and a nonce, and refuses a position above its collateral factor.
- The [oracle](https://etherscan.io/address/0x317155c3eddb9ae57097d98b2954cb6cc7f38f6d#code) converts the pool's reserves with Chainlink's USDC / ETH report.
- Each proxy reads an [OCR aggregator](https://etherscan.io/address/0x26ae9b951f84e6c28f58a92133c30e312d42e0fe#code) that recovers every node signature with ecrecover; a report needs f + 1 keys.

## Reviewer notes

### Mechanism

The vault is a FluidVaultT4: its collateral and debt are both positions in the USDC / ETH DEX pool (0x836951eb21f3df98273517b7249dceff270d34bf). The oracle is not stored: vaultVariables2 bits 92-121 hold a 30-bit nonce (readFromStorage(1)), and the operate implementation 0x5d37e6556837a99a0a319088f028e97a3e53d6ef computes the oracle with AddressCalcs.addressCalc(DEPLOYER_CONTRACT, nonce) at mainOperate.sol line 400. The deployer is FluidContractFactory 0x4ec7b668baf70d4a4b0fc7941a7708a07b6d45be; nonce 410 gives 0x317155c3eddb9ae57097d98b2954cb6cc7f38f6d, whose infoName is USDC/ETH dbtSh. per 1 colSh. The collateral-factor check is line 434; the borrow is paid out of the debt pool at vaultT4/mainOperate.sol line 59. The oracle is DexSmartT4CLOracle: its conversion price is _getChainlinkExchangeRate() (conversionPriceCL.sol line 33) over USDC / ETH 0x986b5e1e1755e3c2440e960477f25201b0a8bbd4 (aggregator 0x26ae9b951f84e6c28f58a92133c30e312d42e0fe), each read with latestRoundData and no bound of its own (chainlinkOracleImpl.sol line 150). Each aggregator needs f + 1 signatures (OCR2Aggregator.sol line 665), recovered with ecrecover (line 677). The admin module 0x644e0b92ef00847184acb0679d2f116d1fa66659 can set another nonce through updateOracle (adminModule line 162), reached only through the factory's global auth, the InstaTimelock 0x2386dc45added673317ef068992f19421b481f4c (isGlobalAuth true).

### Checks

- The oracle address is not stored: it was derived from the deployer and the 30-bit nonce, and the derived address's infoName names this vault's pair. No check binds the vault to it directly.
- The vault holds $0 at block 26,600,000; deposits sit in the DEX and the Liquidity layer, so the exposure is what it has lent out.
- Who can fix it: the admin module sets another nonce through updateOracle (line 162), reached only through the factory's global auth, Fluid's InstaTimelock 0x2386dc45added673317ef068992f19421b481f4c. Rated MEDIUM: the fix is a governance vote.
- eth_getCode at block 26,600,000: 23,001 bytes
- EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; not an EIP-1167 clone. The vault delegatecalls its operate and admin implementations, so the tool left upgradeable empty; config-only is stated with the updateOracle and factory-auth checks. owner() and admin() gave no answer.
- Sourcify for 0x469d8c7990b9072eef05d6349224621a71176213: verified, name FluidVaultT4. value: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
- 2026-12-10: judgment written for issue #1276; proposed MEDIUM (a governance timelock changes the oracle).
