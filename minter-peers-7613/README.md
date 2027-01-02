# Batch 41 minters: the peers of the fifteen #7613 tokens

Read on 2 January 2027 by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (DeepSeek) for the fifteen LayerZero v2
minters of #7613 (filed in #7588, batch 41 of #6611). Answers the home-lockbox question (#7302) for each card.

`peers.json` holds the reads; `peerscan.py` re-runs the Ethereum and EVM-peer part; `solana.json` and
`solana_read.py` hold and re-run the two Solana peers; `hedera.json` and `hedera_read.py` hold and re-run the Hedera
lockbox; `send-home.json` and `send_home.py` hold and re-run the Ethereum send home.

## What was read

- On Ethereum, at block 26,740,000: `peers(uint32)` for every chain id from 30000 to 31000 (Multicall3), so no peer
  set on any v2 chain id is missed.
- On each EVM peer's own chain, on 2 January 2027: `token()`, the token's balance of the peer, and `localSupply()`
  when it has one. A peer whose `token()` is itself with balance 0 burns and mints. A peer whose `token()` is another
  contract that holds a balance is a lockbox: it pays the originals out to whoever sends tokens home.
- For the two Solana peers (eid 30168): the store account, its owner program and the program's upgrade authority, its
  mint and mint authority, its escrow account and balance, its admin, pause state and PeerConfig for Ethereum
  (eid 30101), at slot 489,037,181.
- For the Hedera peer of QAIT (eid 30316): the connector, its token and balance, the token's supply, its peer for
  Ethereum, its owner and endpoint delegate, and whether it has a rate limiter.
- On Ethereum, at block 26,740,000: an ordinary OFT `send` from the Uniswap v4 PoolManager, a QAIT holder, to Hedera
  (eid 30316, 1 QAIT, no options, no state override), after `quoteSend`.

## Results

| Token | Card | Peers read | Peers that burn and mint | Lockboxes (originals held) |
|---|---|---|---|---|
| AMPED | `ampedtoken-761adda9` | 5 | Base, Lightlink, Sonic, HyperEVM, Robinhood Chain | none |
| TBLASTUP | `blastupoft-bc258826` | 1 | none | Blast: **999.86 TBLASTUP** (test token) |
| HELIO | `heliocoin-ebd757a1` | 3 | BNB Chain, Base, Robinhood Chain | none |
| KILO | `kiloextoken-fcd05460` | 4 | BNB Chain, Base, opBNB, Manta | none |
| wOP | `kingoftl2-7bfcb430` | 2 | none | Optimism: **0.02 OP**; Ethereum peer holds 0 wOP |
| ynBTCk | `l2ynoftadapterupgradeable-fd72fbb6` | 6 | Arbitrum, Optimism, Base, Taiko, Hemi (adapters, hold none) | BNB Chain: **0.000377 ynBTCk** |
| TOFT | `lzoft-719b1b64` | 4 | Arbitrum, Mantle, Base (Avalanche peer is an adapter, holds none) | none |
| lskETH-OFT | `mellowoft-552f1c7e` | 1 | not read (Lisk) | not read: the Lisk Chain closed on 2 November 2026 |
| wSOL | `ofttoken9seeded-b5ead284` | 1 | Solana: Adapter store | Solana: **140.699487 wSOL** |
| PT-thBILL-27NOV2025-(ARB) | `pendlebridgedprincipaltoken-a28b2445` | 2 | HyperEVM | Arbitrum: **8.3 PT-thBILL-27NOV2025** |
| QAIT | `qaitoft-2c9a0895` | 3 | BNB Chain, Base | Hedera: **6,595,495,719.999734 QAIT** |
| stNIBI | `stnibioft-efae23c4` | 4 | Polygon, Arbitrum, Base | Nibiru: **2,176.215128 stNIBI** |
| xEUR | `streamvault-c15697f6` | 12 | Avalanche, Polygon, Arbitrum, Linea, Base, Sei, Sonic, Berachain, HyperEVM, Plume, Katana, Plasma | none |
| zenBTC | `zenbtcoftadapter-67c4fb7c` | 1 | Solana: Native store | none (escrow holds 0) |
| zUSDC | `zerc20-eb81ab55` | 2 | Arbitrum, Base | none |

The small lockboxes hold little. At market prices found on public listings on 2 January 2027: SOL about $57.50
(140.70 wSOL, about $8,090), OP about $2 (0.02 OP), PT-thBILL about $1 (8.3 PT), TBLASTUP a test token with no
market found, and ynBTCk and stNIBI far under $1M. None of these is above $1M, so no card takes
`value.basis: escrow` for them. No token but QAIT has a lockbox above $1M.

**QAIT on Hedera is above $1M.** The connector holds 6,595,495,719.999734 QAIT; QAIT traded at about $0.00044 on
2 January 2027, so the lock is about $2.9 million. `value.basis` is `escrow` on that card; `value.usd` stays $0
because no feed in `tools/tokens.json` prices QAIT.

### The Hedera lockbox of QAIT (eid 30316)

The peer `0x00000000000000000000000000000000009c1fcc` is the QAIT HTS Connector, an OFT adapter:

- `token()` is the Hedera QAIT `0x0000000000000000000000000000000000992f8e` (symbol QAIT, 8 decimals, supply
  10,000,000,000); the connector's balance of it is **6,595,495,719.999734 QAIT**.
- `peers(30101)` is `0x2c9a0895a18c6ba7404e86bc5aec0518f859181a`, this Ethereum token, so an inbound message from this
  token releases the QAIT from the connector's balance.
- `rateLimiter()` and `getRateLimitConfig(30101)` revert: no rate limiter. It is unpaused.
- `owner()` and the endpoint delegate are `0x0000000000000000000000000000000000992f79`, a Hedera account with no
  code; it can drop the peer or set a rate limit and so close the route, leaving the lock stuck.
- **The send home** (`send-home.json`): at block 26,740,000 an ordinary `send` from the Uniswap v4 PoolManager
  (`0x000000000004444c5dc75cb358380d2e3de08a90`, a QAIT holder with ETH) to Hedera (eid 30316, 1 QAIT, no options)
  passes, with no state override. `quoteSend` asks 377,086,006,578,395 wei; the call returns 1 QAIT sent and
  1 QAIT received (outbound nonce 2). So a forged Ethereum mint sent home releases the locked QAIT.

The connector's source was not matched to deployed code (no verified source on Sourcify); the selector set in its
bytecode matches an OFT adapter (`token`, `peers`, `send`, `quoteSend`, `setPeer`, `setDelegate`, `lzReceive`), and
the 223-byte store layout of the Solana peers matches the same OFT pattern.

### The two Solana peers

- **wSOL (`ofttoken9seeded-b5ead284`, eid 30168):** the peer `9iPYJoMdWyQsYw5xB2v5heqPNZL2w13xUecaMeRpxRZJ` is an
  **Adapter** store of program `46KaqgEC2gkZPQaZF1x71z8G2SiAGyezZ5aTu1dr4tYf` (upgrade authority
  `3q6mZWhxYCSBwjJNHA5v5SuGhjAsm1Qhy498AvNc6TgE`). Its mint is the wrapped SOL mint
  `So11111111111111111111111111111111111111112` (9 decimals, no mint authority) and its escrow
  `HUGSCrLAuvHF5TTGiq4eAsPqLqerpZcVSJzQHtcwrtFQ` holds **140.699487 wSOL** (`tvl_ld` the same). Its PeerConfig for
  Ethereum (eid 30101) is this token `0xb5ead284...`, with no rate limiter and no fee, and the store is unpaused
  (pauser and unpauser not set). A genuine message from Ethereum releases that wSOL; far under $1M, so
  `value.basis` stays held. The store admin is `H4xe9o1oqyuxX3E2JNXzrouUA758ThNr5ju5yvHhvx94`.
- **zenBTC (`zenbtcoftadapter-67c4fb7c`, eid 30168):** the peer `BeHQMExMeRFoNkk1byHowSGWjSpwgRFrw9dQK9gWtTj5` is a
  **Native** store of program `GQ7Kst2CKmNjg99sGsDeFrGjpby5Avkz1PwwtRqKzD7F` (upgrade authority
  `DG5oGv3tXHWyK7WDgdw2Am51WkCNGv8hMgnqYejbpyGD`). `oft_type = 0`: it mints on inbound and burns on outbound; its
  escrow `8wTW1mJQZPwEFVHK6iDCRVvBgxBiGHuhoWB6WxfVev8C` holds 0, `tvl_ld` is 0, and its mint
  `9hX59xHHnaZXLU6quvm5uGY2iDiT3jczaReHy6A6TYKw` (8 decimals, supply 2,977,927,218 raw) has the store's authority as
  mint authority. No originals are locked.

### The Lisk peer

`mellowoft-552f1c7e`'s one peer is on Lisk (eid 30321, `0x1ddbebd9aabe4b9660d9bba5de2949da1ae4d229`). The Lisk
Chain shut down on 2 November 2026 and its public endpoints no longer answer, so that peer was not read. No peer
state is claimed for it.

## Re-run

```
ETH_RPC_URL=<Ethereum node> RPC_FILE=<json: eid -> chain RPC> python3 peerscan.py
SOLANA_RPC=<Solana RPC> python3 solana_read.py
HEDERA_RPC=<Hedera RPC> python3 hedera_read.py
ETH_RPC_URL=<Ethereum node> python3 send_home.py
```

`peerscan.py` re-reads `peers(uint32)` at block 26,740,000 for the fifteen tokens and each EVM peer's `token()`,
balance and `localSupply()`, and compares them with `peers.json`. `solana_read.py` re-reads both Solana stores and
compares them with `solana.json`. `hedera_read.py` re-reads the Hedera connector and compares it with `hedera.json`.
`send_home.py` re-runs the quote and send calls and compares them with `send-home.json`. `RPC_FILE` is not committed
(it holds the chain endpoints).
