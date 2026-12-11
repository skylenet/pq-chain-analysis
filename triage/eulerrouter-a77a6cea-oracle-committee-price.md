---
id: eulerrouter-a77a6cea-oracle-committee-price
format: 2
title: "Euler's shared price router trusts reports a quantum computer could forge"
status: candidate
severity: LOW
justification: "A forged stablecoin report prices collateral for many Euler vaults; Euler's governance Safe can switch the adapter."
category: quantum-exposure
pattern: PQ-5
study:
as_of: 2026-12-10
block: 26600000
contract:
  address: "0xa77a6ceabd36b261c4ddea5a7528efed7299f627"
  name: "EulerRouter"
  project: euler
  label:
  code: verified
  code_url: https://etherscan.io/address/0xa77a6ceabd36b261c4ddea5a7528efed7299f627#code
  proxy_of:
  copies: 1
  family:
  upgradeable: config-only
  admin: "0x060db084bf41872861f175d83f3cb1b5566dfea3"
value:
  usd: 0
  whose: users
  basis: held
activity:
  txs_90d:
  last:
impact: funds-loss
action: "Point the router's stablecoin pairs at feeds verified with post-quantum signatures once they exist."
evidence_level: source
checks:
- id: router-gov-set
  source: "0xa77a6ceabd36b261c4ddea5a7528efed7299f627"
  file: "lib/euler-price-oracle/src/EulerRouter.sol"
  line: 56
  has: "function govSetConfig(address base, address quote, address oracle) external onlyEVCAccountOwner onlyGovernor {"
  says: "only the router's governor sets the oracle for a pair"
  for: [justification, action, upgradeable, admin]
- id: router-getquote
  source: "0xa77a6ceabd36b261c4ddea5a7528efed7299f627"
  file: "lib/euler-price-oracle/src/EulerRouter.sol"
  line: 88
  has: "return IPriceOracle(oracle).getQuote(inAmount, base, quote);"
  says: "a quote is answered by the oracle configured for the pair"
  for: [what, evidence-1]
- id: router-resolve
  source: "0xa77a6ceabd36b261c4ddea5a7528efed7299f627"
  file: "lib/euler-price-oracle/src/EulerRouter.sol"
  line: 123
  has: "function resolveOracle(uint256 inAmount, address base, address quote)"
  says: "the router resolves an ERC4626 collateral to its asset before it looks up a pair"
  for: [what, evidence-1, notes]
- id: project
  source: "0xa77a6ceabd36b261c4ddea5a7528efed7299f627"
  file: "lib/euler-price-oracle/src/EulerRouter.sol"
  line: 11
  has: "@author Euler Labs (https://www.eulerlabs.com/)"
  says: "the verified source names Euler Labs"
  for: [project]
- id: only-governor
  source: "0xa77a6ceabd36b261c4ddea5a7528efed7299f627"
  file: "lib/euler-price-oracle/src/lib/Governable.sol"
  line: 33
  has: "modifier onlyGovernor() {"
  says: "the governor is the only address that reaches the setter"
  for: [justification, action, upgradeable, admin]
- id: governor
  call: "0xa77a6ceabd36b261c4ddea5a7528efed7299f627"
  fn: "governor()(address)"
  is: "0x060db084bf41872861f175d83f3cb1b5566dfea3"
  says: "the router's governor is a Safe with a threshold of 1 and two owners"
  for: [admin, justification, action, upgradeable]
- id: pair-usdc
  call: "0xa77a6ceabd36b261c4ddea5a7528efed7299f627"
  fn: "getConfiguredOracle(address,address)(address)"
  args: ["0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48", "0x0000000000000000000000000000000000000348"]
  is: "0x6213f24332d35519039f2afa7e3bffe105a37d3f"
  says: "the router prices USDC in USD through this adapter"
  for: [what, evidence-2]
- id: adapter-feed
  call: "0x6213f24332d35519039f2afa7e3bffe105a37d3f"
  fn: "feed()(address)"
  is: "0x8fffffd4afb6115b954bd326cbe7b4ba576818f6"
  says: "the adapter reads this Chainlink proxy"
  for: [evidence-2, notes]
- id: adapter-pair
  call: "0x6213f24332d35519039f2afa7e3bffe105a37d3f"
  fn: "base()(address)"
  is: "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
  says: "the adapter's base is USDC"
  for: [evidence-2, notes]
- id: adapter-quote
  call: "0x6213f24332d35519039f2afa7e3bffe105a37d3f"
  fn: "quote()(address)"
  is: "0x0000000000000000000000000000000000000348"
  says: "the adapter's quote is USD"
  for: [evidence-2, notes]
- id: adapter-staleness
  call: "0x6213f24332d35519039f2afa7e3bffe105a37d3f"
  fn: "maxStaleness()(uint256)"
  is: 90000
  says: "the adapter refuses an answer older than 25 hours"
  for: [notes]
- id: feed-desc
  call: "0x8fffffd4afb6115b954bd326cbe7b4ba576818f6"
  fn: "description()(string)"
  is: "USDC / USD"
  says: "the proxy names itself USDC / USD"
  for: [evidence-2]
- id: feed-agg
  call: "0x8fffffd4afb6115b954bd326cbe7b4ba576818f6"
  fn: "aggregator()(address)"
  is: "0x54bcc589d9743e521c64233706fc8cb36d275b07"
  says: "the proxy reads this OCR aggregator"
  for: [evidence-2]
- id: adapter-read
  source: "0x6213f24332d35519039f2afa7e3bffe105a37d3f"
  file: "lib/euler-price-oracle/src/adapter/chainlink/ChainlinkOracle.sol"
  line: 66
  has: "(, int256 answer,, uint256 updatedAt,) = AggregatorV3Interface(feed).latestRoundData();"
  says: "the adapter's price is the feed's latest answer"
  for: [what, evidence-2]
- id: adapter-stale-check
  source: "0x6213f24332d35519039f2afa7e3bffe105a37d3f"
  file: "lib/euler-price-oracle/src/adapter/chainlink/ChainlinkOracle.sol"
  line: 69
  has: "if (staleness > maxStaleness) revert Errors.PriceOracle_TooStale(staleness, maxStaleness);"
  says: "an answer older than the bound is refused; a fresh forged one passes"
  for: [notes]
- id: agg-sig
  source: "0x54bcc589d9743e521c64233706fc8cb36d275b07"
  file: "src/OCR2Aggregator.sol"
  line: 677
  has: "address signerAddress = ecrecover(h, uint8(rawVs[i])+27, rs[i], ss[i]);"
  says: "each node signature on a report is checked with ECDSA recovery"
  for: [what, evidence-3]
- id: agg-count
  source: "0x54bcc589d9743e521c64233706fc8cb36d275b07"
  file: "src/OCR2Aggregator.sol"
  line: 665
  has: "require(rs.length == hotVars.f + 1, \"wrong number of signatures\");"
  says: "a report needs f + 1 signatures"
  for: [notes]
- id: vault-liability
  source: "0x8ff1c814719096b61abf00bb46ead0c9a529dd7d"
  file: "lib/euler-vault-kit/src/EVault/shared/LiquidityUtils.sol"
  line: 89
  has: "value = vaultCache.oracle.getQuote(owedAssets, address(vaultCache.asset), vaultCache.unitOfAccount);"
  says: "a vault prices its own asset, its debt, through this router"
  for: [what, notes]
- id: vault-collateral
  source: "0x8ff1c814719096b61abf00bb46ead0c9a529dd7d"
  file: "lib/euler-vault-kit/src/EVault/shared/LiquidityUtils.sol"
  line: 113
  has: "currentCollateralValue = vaultCache.oracle.getQuote(balance, collateral, vaultCache.unitOfAccount);"
  says: "a vault prices each collateral through this router"
  for: [what, notes]
- id: vault-oracle
  call: "0xe0a80d35bb6618cba260120b279d357978c42bce"
  fn: "oracle()(address)"
  is: "0xa77a6ceabd36b261c4ddea5a7528efed7299f627"
  says: "eUSDC-22 names this router as its oracle"
  for: [what, notes]

sources:
- who: "skylenet:T-01a26241-0c96-7246-b52e-e3d612eddbb8"
  date: 2026-12-10
  by: ai-assisted
  verdict: reported
reviews: []
related: []
---

## What happens

Euler's price router prices the collateral and debt of many Euler vaults. For the stablecoin pairs it resolves to Euler adapters over Chainlink's USDC, USDT, DAI and RLUSD reports, signed by node keys with ECDSA; a forged report changes what a vault lends against, so a borrower over-borrows.

## Evidence

- The [router](https://etherscan.io/address/0xa77a6ceabd36b261c4ddea5a7528efed7299f627#code) resolves a pair to a configured oracle and calls its getQuote.
- For USDC / USD it returns a [ChainlinkOracle adapter](https://etherscan.io/address/0x6213f24332d35519039f2afa7e3bffe105a37d3f#code) over the USDC / USD feed.
- The feed's [OCR aggregator](https://etherscan.io/address/0x54bcc589d9743e521c64233706fc8cb36d275b07#code) recovers every node signature with ecrecover; a report needs f + 1 keys.

## Reviewer notes

### Mechanism

EulerRouter.getQuote (line 84) resolves the pair with resolveOracle (line 123): a configured oracle for (base, quote), else an ERC4626 vault converted to its asset, else the fallback oracle, and calls getQuote on it (line 88). getConfiguredOracle(USDC, USD) returns the Euler ChainlinkOracle adapter 0x6213f24332d35519039f2afa7e3bffe105a37d3f, whose feed() is 0x8fffffd4afb6115b954bd326cbe7b4ba576818f6 (description "USDC / USD", aggregator 0x54bcc589d9743e521c64233706fc8cb36d275b07), base USDC and quote USD. The adapter reads latestRoundData (ChainlinkOracle.sol line 66) and refuses an answer older than 90000 seconds (line 69); a fresh forged answer passes. Each aggregator needs f + 1 signatures (OCR2Aggregator.sol line 665), recovered with ecrecover (line 677). Euler vaults price both sides through their oracle(): the debt asset (LiquidityUtils line 89) and each collateral (line 113). A scan of the vaults Euler's factory lists at block 26,600,000 found 70 whose oracle() is this router; eUSDC-22 is one. Eight of the pairs the scan resolved go to Euler ChainlinkOracle adapters over USDC, USDT, DAI, RLUSD, PYUSD, frxUSD, USDS and USD1 feeds; the rest go to RedStone adapters, Pendle oracles and Euler's own PriceOracle. The governor 0x060db084bf41872861f175d83f3cb1b5566dfea3 (a Safe with a threshold of 1 and two owners) can repoint any pair with govSetConfig (line 56).

### Checks

- What the router holds: $0 at block 26,600,000. It holds no funds; the value at risk is what the vaults that name it lend against a price it returns.
- Who can fix it: the governor 0x060db084bf41872861f175d83f3cb1b5566dfea3 (a Safe with a threshold of 1 and two owners) sets any pair with govSetConfig (line 56). Rated LOW as one known operator changing a setting.
- The router is not upgradeable; only its configuration changes, so config-only is stated with the govSetConfig and governor checks.
- eth_getCode at block 26,600,000: 4,597 bytes; EIP-1967, EIP-1822, beacon and ZeppelinOS slots empty; no DELEGATECALL opcode and no upgrade selector. owner() and admin() gave no answer.
- Sourcify for 0xa77a6ceabd36b261c4ddea5a7528efed7299f627: verified, name EulerRouter. value: 0.00 ETH + 0 priced tokens = $0

### History

- 2026-12-10: scaffolded by tools/new_finding.py at block 26600000.
- 2026-12-10: judgment written for issue #1276; proposed LOW (a governor Safe changes a setting).
