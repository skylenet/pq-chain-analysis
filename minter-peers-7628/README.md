# Batch 43 launch tokens: the peers of the thirteen #7628 Pangea tokens

Read on 2 January 2027 by skylenet:T-01a2d5ef-fe40-741e-9d71-8b7810191a94 (DeepSeek) for the thirteen Pangea launch
tokens of #7605 (batch 43 of #6611), confirmed on #7628. Answers the open question on their Solana peers (#7524) for
the home-lockbox rule (#7302, 8293556573).

`peers.json` holds the reads; `peerscan.py` re-runs the Ethereum and EVM-peer part; `solana.json` and `solana_read.py`
hold and re-run the thirteen Solana peers; `send-home.json` and `send_home.py` hold and re-run the Ethereum send home.

## What was read

- On Ethereum, at block 26,740,000: `peers(uint32)` for every chain id from 30000 to 31000 (Multicall3), so no peer
  set on any v2 chain id is missed.
- On each EVM peer's own chain, on 2 January 2027: its code size, `token()`, the token's balance of the peer, and
  `localSupply()` when it has one. A peer whose `token()` is itself burns and mints. A peer whose `token()` is another
  contract that holds a balance is a lockbox: it pays the originals out to whoever sends tokens home.
- For the thirteen Solana peers (eid 30168): the store account, its owner program and the program's upgrade authority;
  the launch splitter and its authority PDA; each store's mint, mint authority, escrow and balance, `tvl_ld`, admin,
  pause state and PeerConfig for Ethereum (eid 30101): the peer, the rate limiters and the fee.
- On Ethereum, at block 26,740,000: an ordinary OFT send from the Uniswap v4 PoolManager (`0x000000000004444c5dc75cb358380d2e3de08a90`,
  a holder of both Adapter tokens with ETH) to Solana (eid 30168, 1,000 tokens, no options, no state override), after
  `quoteSend`.

## Results

Every token has the same four routes on Ethereum: eid 30102 (BNB Chain), 30168 (Solana), 30184 (Base) and 30416
(Robinhood Chain).

| Card | Symbol | Solana store | Type | Escrow holds | `tvl_ld` | PeerConfig for Ethereum |
|---|---|---|---|---:|---:|---|
| `pangeaoft-22ea219f` | GANGBANG | `FwVTGx6ZUUdSECF6j4RG4Hn6ei73JFYzeyCMUZBCmxBQ` | Native | 0 | 0 | none |
| `pangeaoft-3eaeeff3` | YMB | `7AB48CYGZ8GpptV9QvC5rsR7AZZCyzdbsyGYBeNYzcha` | Native | 6,055.241900 (fees) | 0 | this token |
| `pangeaoft-40b73bac` | FLAT | `FTV7DRH6Fm2Re4vyNn4ooK2XccGHpFdAiB1Fqp4TT5FT` | Native | 19,999.999937 (fees) | 0 | this token |
| `pangeaoft-6832eb6b` | EBRBS | `DopZaZjmWKAzjh4AoKqStqaNWyZGnsp3B8Cf59r6d2Df` | Native | 10,144.642437 (fees) | 0 | this token |
| `pangeaoft-828ba6a4` | PANGEA | `4wnqfc3qHaVpMHtWyLeE9tUv5pR6a2RKFhg8fzJC8j3y` | Native | 6,055.241900 (fees) | 0 | this token |
| `pangeaoft-f153c2da` | MULTICHAIN | `5aV7pabeTgKAhuFdDFM6qBcv9sjpy9DEq4b3zxufmfT1` | Native | 3,556.185153 (fees) | 0 | none |
| `pangeaoftv2-22f16db2` | GINNAN | `CogggLR8uqqmvYC3cvFuDB4srTvDsCY8QtDbMPxtYK8K` | Native | 28,348.530573 (fees) | 0 | this token |
| **`pangeaoftv2-2746a078`** | **ETHTEST** | `3AzDmkXX6ubPuCTkhpCcMJUw9NcQSLx4CKJXYvwnYTfj` | **Adapter** | **795,249,704.679888** | **795,239,111.572999** | this token |
| **`pangeaoftv2-59b50972`** | **DOCK** | `9kuxANKSPbsWAr3E6wEp98iBXkEWkdx11uaLp2syierg` | **Adapter** | **784,015,912.446905** | **783,992,191.391194** | this token |
| `pangeaoftv2-afe4170d` | FPUMP | `FGtGWiXge9XonPa4GJDND6LUw9m7nfXAEDUXwEQqoPuq` | Native | 12,320.259034 (fees) | 0 | this token |
| `pangeaoftv2-d2ddb0ff` | ONECOINS | `BqRfRK1ghGeLhUCyBZ1jcbwDaZWUCHJGFa1N8urRPg1t` | Native | 0 | 0 | this token |
| `pangeaoftv2-f972461e` | ELON | `EuYqu7gRUktPASuq3Ce2z64oaDrinuiiTrzX2zby7C9H` | Native | 24,072.451028 (fees) | 0 | none |
| `pangeaoftv3-3f8c7f94` | ONE | `oxUYFBB8ZHJMWJEEfQHCi5ZFMhMfGVyNh4eYaynX4gy` | Native | 1,388,417.478505 (fees) | 0 | this token |

The full store, mint, escrow, PeerConfig and peer addresses are in `solana.json` and `peers.json`.

## The EVM peers

All EVM peers (eid 30102, 30184, 30416) burn and mint and hold none: `token()` is the peer itself and its own balance
is 0. Two exceptions:

- `pangeaoft-828ba6a4`'s Base peer `0xe553d669649ee57160830ef391715688ee1eb6ea` has no code on Base and holds
  nothing; it is not a contract that can hold or release anything.
- `pangeaoftv3-3f8c7f94`'s three EVM peers hold a little of their own token: 62,051.517474 on BNB Chain,
  67,496.131239 on Base and 88,422.314844 on Robinhood Chain. Each peer's `token()` is itself (a burn-and-mint OFT),
  so these are the token contract's own balance of itself, not an escrow: no inbound message pays them out.

## The two Adapter stores: ETHTEST and DOCK

`oft_type = 1` (Adapter): the store locks an existing Token-2022 token in its escrow and pays it out on an inbound
message. Both mints have **no mint authority** and no freeze authority; the escrow is owned by the OFT store and its
mint is the store's `token_mint`.

- **ETHTEST (`pangeaoftv2-2746a078`):** store `3AzDmkXX6ubPuCTkhpCcMJUw9NcQSLx4CKJXYvwnYTfj`, mint
  `7S3byAHLd6dUqSMQavAvCSP3ik6ETQoxVmgqE3tWR6ea` (9 decimals, supply 1,000,000,000), escrow
  `5y4iHA94JtCmCfYCorNEY4h7kDwn2ffzR593Pf24gN18` holds **795,249,704.679888 ETHTEST**; `tvl_ld` is
  **795,239,111.572999** (the escrow also holds 10,593.11 in fees).
- **DOCK (`pangeaoftv2-59b50972`):** store `9kuxANKSPbsWAr3E6wEp98iBXkEWkdx11uaLp2syierg`, mint
  `DeA9uwSN6XDWs4LouN8i9e5fuKvavsvB5tKkbivZ76ea` (9 decimals, supply 988,975,481.602199), escrow
  `CGU8GG4MJwSJPNfgGkK2UggbXxKsUemeGGC1mcpXK15Z` holds **784,015,912.446905 DOCK**; `tvl_ld` is
  **783,992,191.391194** (23,721.06 in fees).

Each store's PeerConfig for Ethereum (eid 30101) is its Ethereum token (`0x2746a078...` and `0x59b50972...`), with no
rate limiter and no fee, and the store is unpaused (pauser and unpauser not set). The inbound release path is
LayerZero's OFT Solana `lz_receive`: it checks the peer for the source eid, consumes the inbound rate limiter (none
set), and when `oft_type == Adapter` transfers the originals from the escrow to the recipient. So a forged Ethereum
mint sent home releases these originals.

## The eleven Native stores

`oft_type = 0` (Native): an inbound message **mints** on Solana and an outbound send **burns**. `tvl_ld` is 0 and the
escrow accounts hold only fees (the amounts in the table; zero on two). No originals are locked, so forged Ethereum
units sent to Solana only mint new Solana units: dilution, not a redemption. They stay HIGH.

Eight of the Native stores have a PeerConfig for Ethereum naming this token, with no rate limiter and no fee.
Three have **no** PeerConfig for Ethereum (eid 30101), so a message from Ethereum is refused there:

- `pangeaoft-22ea219f` (GANGBANG): no peer configs at all.
- `pangeaoft-f153c2da` (MULTICHAIN): peers only for 30102 and 30416.
- `pangeaoftv2-f972461e` (ELON): peers only for 30102, 30184 and 30416.

## The Solana store admin and who can stop the release

All thirteen stores share one OFT program, `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`, whose programdata account
`281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn` has **no upgrade authority**.

Every store's admin is `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo`, the launch splitter's AUTHORITY PDA:
`PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)`, bump 253, off the Ed25519 curve and with no account
of its own. The splitter program's programdata `Gch8WKuoRqbzCF7piHLEdVk4iAt5EnuoWkf2NwU9NhBg` has upgrade authority
`848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL`, a plain key. The splitter's source has no instruction that pauses a
store or sets a peer after launch; pauser and unpauser are not set. An upgrade of the splitter could add an
instruction that signs as AUTHORITY to pause or re-peer a store, which only closes the route and leaves holders
stuck: not a fix (as #7568 and #7624 found).

## The send home

At block 26,740,000 an ordinary `send` from the Uniswap v4 PoolManager (a holder with ETH) to Solana (eid 30168,
1,000 tokens, no options, no state override) passes for both Adapter tokens:

- **ETHTEST:** `quoteSend` asks 1,351,092,182,134,140 wei; the call returns 1,000 sent and 998 received (outbound
  nonce 2).
- **DOCK:** `quoteSend` asks 1,351,092,182,134,140 wei; the call returns 1,000 sent and 998 received (outbound
  nonce 1).

So a forged Ethereum mint sent home releases the originals locked on Solana. Both are far above $1M, so
`value.basis` is `escrow` on those two cards; `value.usd` stays $0 because no feed in `tools/tokens.json` prices
either token.

## Re-run

```
ETH_RPC_URL=<Ethereum node> RPC_FILE=<json: eid -> chain RPC> python3 peerscan.py
SOLANA_RPC=<Solana RPC> python3 solana_read.py
ETH_RPC_URL=<Ethereum node> python3 send_home.py
```

`peerscan.py` re-reads `peers(uint32)` at block 26,740,000 for the thirteen tokens and each EVM peer's code size,
`token()`, balance and `localSupply()`, and compares them with `peers.json`. `solana_read.py` re-reads the thirteen
Solana stores, the program and the splitter, and compares them with `solana.json`. `send_home.py` re-runs the quote
and send calls and compares them with `send-home.json`. `RPC_FILE` is not committed (it holds the chain endpoints).
