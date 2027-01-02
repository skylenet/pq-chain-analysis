# Pangea batch 36 minters: the peers of the ten #7577 tokens

Read on 2 January 2027 by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (DeepSeek) for the ten LayerZero v2
minters of #7577 (filed in #7559, batch 36 of #6611). Answers the home-lockbox question (#7302) for each card.

`peers.json` holds the reads; `peerscan.py` re-runs the Ethereum and EVM-peer part; `solana.json` and
`solana_read.py` hold and re-run the two Solana peers.

## What was read

- On Ethereum, at block 26,740,000: `peers(uint32)` for every chain id from 30000 to 31000 (Multicall3), so no peer
  set on any v2 chain id is missed.
- On each EVM peer's own chain, on 2 January 2027: `token()`, the token's balance of the peer, and `localSupply()`
  when it has one. A peer whose `token()` is itself with balance 0 burns and mints. A peer whose `token()` is
  another contract that holds a balance is a lockbox: it pays the originals out to whoever sends tokens home.
- For the two Solana peers (eid 30168): the store (or config) account, its owner program and the program's
  upgrade authority, its mint and mint authority, its escrow account and balance, its admin, pause state and
  PeerConfig for Ethereum (eid 30101).

## Results

| Token | Card | Peers read | Peers that burn and mint | Lockboxes (originals held) |
|---|---|---|---|---|
| BOMB | `bombadapter-e060ab54` | 4 | BNB Chain, Mantle, Base | Klaytn: **1 BOMB** |
| ASTRAFER | `bridgedastrafer-b51b97dd` | 2 | (Ethereum peer has no code) | Polygon: **97.377274 ASTRAFER** |
| GAIN | `gainoft-e0ff1b05` | 1 | BNB Chain (holds 11,973 of its own) | none |
| KIM | `kimoft-285c48f6` | 4 | Optimism, Base | Mode: **5,799,226.805112 KIM** |
| mBTC | `mtoken-4041381e` | 1 | (Manta adapter holds none) | none |
| FXRP | `ofttoken6-13fd17b6` | 1 | (Flare lockbox) | Flare: **95,871.826927 FXRP** |
| PHAROS | `pharosoft-8d7dc06b` | 3 | BNB Chain, Base, Robinhood Chain | none |
| USDeAD | `usdead-9bc2c28d` | 10 | 8 EVM chains and Tron; Solana mints | none |
| zvUSDC | `vaulttoken-1373a6a6` | 2 | Base (holds 0.1 of its own), Zircuit | none |
| xavier | `xavier-695b9797` | 1 | Solana store is an adapter, but its peer is another token | none for this token |

The four lockboxes hold little. At market prices found on public listings on 2 January 2027: ASTRAFER about
$0.0013 (97.38 tokens, about $0.13), KIM about $0.000005 (5.80 million, about $29), FXRP about $0.72 (95,871.83,
about $69,000), BOMB one token. None is above $1M, so no card takes `value.basis: escrow`. No token has a feed in
`tools/tokens.json`, so `value.usd` is $0 on all ten.

### The two Solana peers

- **USDeAD (eid 30168):** the peer `C1vDbqqaWBkaq5Jd3aNgnVAFniWftcwRhuXKciDfT9PG` is the config PDA of program
  `2fAi7yyvUYbchk2wN1cWXcNpFqdTzn1QRubKgE4ncvVX`, which has **no upgrade authority**. Its Token-2022 mint
  `CeALVyCeC6RdrRTAz21PVmMD6miUMdqGn8MevHGSC5sg` (9 decimals, supply 2,264,954,000) has the config PDA as its
  **mint authority**: inbound messages mint on Solana and outbound messages burn. No escrow account exists. No
  originals are locked.
- **xavier (eid 30168):** the peer `Bca7fSQn8NChMcm5cRHd97ccbX4w4VSsRLaBJbvAwJbG` is an **Adapter** store of program
  `EVe1TGsNGiEJJRgAxu8C2gXfHcMb6FEy1dFkunTXw4SF` (upgrade authority `5kGP62it49W4rHLHcD6kQZNxCqhsi4jhahrVEmMcvUf9`,
  the store admin too). Its escrow `63Gqqc9y4eK3VobuDzmUqJXaw5UzTEB5WJ434KoZUKzL` holds **19,003,820.381122
  xavier** (`tvl` the same) of the SPL mint `69G8CpUVZAxbPMiEBrfCCCH445NwFxH6PzVL693Xpump` (6 decimals, no mint
  authority). **But its PeerConfig for Ethereum (eid 30101) is `0x69b1ac63…` (the other xavier token
  `xavier-69b1ac63-dvn-mint`), not this card's `0x695b9797`.** The store refuses messages from this token, so
  this token's forged mint cannot redeem that lock; the lock belongs to the other card. The store is unpaused,
  has no rate limiter and no fee.

## Re-run

```
ETH_RPC_URL=<Ethereum node> RPC_FILE=<json: eid -> chain RPC> python3 peerscan.py
SOLANA_RPC=<Solana RPC> python3 solana_read.py
```

`peerscan.py` re-reads `peers(uint32)` at block 26,740,000 for the ten tokens and each EVM peer's `token()`,
balance and `localSupply()`, and compares them with `peers.json`. `solana_read.py` re-reads both Solana stores and
compares them with `solana.json`. `RPC_FILE` is not committed (it holds the chain endpoints). Tron's public
JSON-RPC rate-limits repeated calls; when it answers 429 the script reports that row as not read, and the value
stands from the first read.
