# Remote peers of the two HIGH minters (#7502)

Read 2027-01-02 at block 26,740,000 on Ethereum. Both apps are OFTV2 tokens: `_creditTo` mints and `_debitFrom` burns. This
records whether any peer locks originals that a genuine return message would release (census, #7302: originals locked
at home that a genuine return message releases are pooled value; a market pool is not).

## NFTE 0x8c223a82e07fecb49d602150d7c2b3a4c9630310 (owner renounced)

`trustedRemoteLookup(eid)` by `eth_call` at block 26,740,000:

| eid | chain | remote sender |
|---|---|---|
| 101 | Ethereum | 0x8c223a82e07fecb49d602150d7c2b3a4c9630310 (itself) |
| 109 | Polygon | 0x492fa53b88614923937b7197c87e0f7f8eeb7b20 |
| 110 | Arbitrum | 0x51b902f19a56f0c8e409a34a215ad2673edf3284 |
| 111 | Optimism | 0x8637725ada78db0674a679cea2a5e0a0869ef4a1 |
| 183 | Linea | 0x2140ea50bc3b6ac3971f9e9ea93a1442665670e4 |
| 184 | Base | 0xc2106ca72996e49bbadcb836eec52b765977fd20 |

Sourcify's verified source (exact match) names every peer on 109, 110, 111, 183 and 184 `NFTEarthOFT`
(`contracts/examples/NFTEarthOFT.sol`, an OFTV2 token). Route 101 is this contract. None is a lockbox: a genuine return
message burns NFTE here and mints it there.

Re-run: `https://sourcify.dev/server/v2/contract/{137,42161,10,59144,8453}/<peer>?fields=compilation`

## OMNI2 0xe76b4bd9b889e34c4b7d9ce888ec2c3954f980c9 (owner renounced)

`trustedRemoteLookup(eid)` by `eth_call` at block 26,740,000:

| eid | chain | remote sender |
|---|---|---|
| 102 | BNB Chain | 0xb259b03faa5ce9cb26ccee0c56171bdb6fe51d00 |
| 109 | Polygon | 0xe76b4bd9b889e34c4b7d9ce888ec2c3954f980c9 (itself) |
| 111 | Optimism | 0xe76b4bd9b889e34c4b7d9ce888ec2c3954f980c9 (itself) |

Sourcify names 0xe76b4bd9 on Polygon (137) and Optimism (10) `OMNI2` (OFTV2, mint and burn).

On BNB Chain, 0xb259b03faa5ce9cb26ccee0c56171bdb6fe51d00 (chain 56, read at its latest block on 2027-01-02):
- `token()` (0xfc0c546a) returns 0xb259b03faa5ce9cb26ccee0c56171bdb6fe51d00, itself (an OFT that mints and burns; an
  adapter returns the underlying token);
- `name()` (0x06fdde03) "Test", `symbol()` (0x95d89b41) "Test";
- `totalSupply()` (0x18160ddd) 999,000e18;
- `balanceOf(0xb259b03faa5ce9cb26ccee0c56171bdb6fe51d00)` (0x70a08231) 0;
- `owner()` (0x8da5cb5b) 0xf89c72cfdfff0e3ce41d0875e854d3c5919ad209, the account that deployed OMNI2 on Ethereum.

No peer locks originals. A forged mint creates new units only; what they sell for in a market pool is not pooled value
(census, #7302, 8285960463).
