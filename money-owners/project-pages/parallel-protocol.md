# Parallel Protocol names USDp and paUSD on Ethereum

Parallel's documentation, <https://docs.parallel.best>, and its own repository
[parallel-protocol/parallel-docs](https://github.com/parallel-protocol/parallel-docs) at commit
`4e6700bed58d480904ad0b1ea1b7bb462b54a57c`, read on 2 January 2027, name these Ethereum contracts:

| Token | Ethereum address | Page |
|---|---|---|
| USDp | `0x9B3a8f7CEC208e247d97dEE13313690977e24459` | `src/pages/products/parallel-v3/stablecoins-and-savings/usdp-and-susdp/index.mdx` |
| paUSD | `0x571f54D23cDf2211C83E9A0CbD92AcA36c48Fa02` | `src/pages/products/parallel-v2/stablecoins/par-1/index.mdx` |

The USDp page calls USDp "the USD stablecoin of Parallel V3" and lists the address above. The paUSD page calls
paUSD the USD stablecoin of the legacy Parallel V2 and lists the address above.

The verified source of USDp's token implementation (`TokenP.sol`, line 19) calls it "Base contract for Parallel
Tokens (TokenP)" and names Cooper Labs as author (line 17). The verified source of both bridge adapters,
BridgeableToken and BridgeableTokenP, names Cooper Labs as author.

On chain the two tokens are named "USDp" (symbol USDp) and "paUSD Stablecoin" (symbol paUSD).
