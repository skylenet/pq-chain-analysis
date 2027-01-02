# Peers on other chains of the fourteen minters of #7555

Read on 2 January 2027 for the thirteen Pangea launch tokens of #7542 and WGC. The Ethereum state is at block 26,740,000; the peer chains are at their own state of that day.

## The Pangea launch tokens: Solana peers (eid 30168)

Each Solana peer is an OFT store account owned by the OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`. Its `PeerConfig` for eid 30101 (derived under that program with seeds `["Peer", store, 30101 big-endian]`) names the Ethereum token as `peer_address` and has no inbound or outbound rate limit. The admin of every store is `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo`, the launch splitter's AUTHORITY PDA (`PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)`, bump 253), not a plain key; no pauser or unpauser is set and none is paused. The splitter's source has no instruction that pauses a store or sets a peer after launch; the OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf` has no upgrade authority; the splitter program's upgrade authority `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL` is a plain key, so an upgrade could add an instruction that signs as AUTHORITY to pause or re-peer a store (corrected reading, #7568; `minter-homes/pangea-splitter-admin/README.md` in this fork).

| Token | Store | Type | `tvl_ld` (raw) | `tvl_ld` | Escrow | Escrow balance | Mint |
|---|---|---|---|---|---|---|---|
| ONECOIN (pangeaoft-1d8ae81c-dvn-mint) | `3yFCCA6GG6iLc2zoBG39KjUeNPdsdbcUYJM6XqdSXTev` | Native | 0 | 0 | `9cM2CscccgHibJ17T5FGVVkr6qPnJn8ysJBYWDGfDtKa` | 0 | `3anNA12zxnaN7j4DExYNje9TEwmxauvPF95jvZ7QD6ea` |
| CI (pangeaoft-2af84320-dvn-mint) | `8wbu8jnL9W1u2bkjD2NwuMoZQsNjoFvTjG7UmugzgSb7` | Native | 0 | 0 | `3FgznZtTZrNCaHYSbZcHepAgqpfCDEoKBfqpbfXvpbxL` | 18126.046953 | `GiJp3CDwjt4UzhhnRbUcUUiqB1KM2vLMgi5prj9kY6ea` |
| PDOG (pangeaoft-44489144-dvn-mint) | `62JDY1vHobEfLwRmBhUBs8fYwTH5hSk5GHMZbdg4aEYY` | Native | 0 | 0 | `64hiY8fpcUjhydCB6hPEpdXd3zWz8XKL8r8PbSF37oj1` | 0 | `6YK4r9LnknT3pRNxAiEPqwLmmG8Moa2hY63nP2Nsj6ea` |
| CUM (pangeaoft-9a1eab54-dvn-mint) | `7qg58gDQ9K6uPEDMfXSHa2NFEBPdtnyxYrMzZHLfdyEh` | Native | 0 | 0 | `E7FHxgU76Fa8Eck3RkyD3uNrKXBhY6uPSAqedLkhGchw` | 0 | `5VaS1MxRCiVAUWK2Cn3TERmHd1PgCuAWxN6SShbon6ea` |
| KERMIT (pangeaoft-a1802925-dvn-mint) | `DnpfcajLEnhJFhGiTi7LzGFsvHVMtQ2qGT4JSjz7FD8f` | Native | 0 | 0 | `A3pziaSjFqc7ptuGMEEFEtrKzMwE94ALLQkKCsbryiQg` | 12301.994397 | `7rTdmVJDhjdo9JJo9ktaBtXndJ1Cc4XJHQRSKYuSe6ea` |
| BERBS (pangeaoftv2-0e5863d8-dvn-mint) | `3FsVEZoYTAWvcyoo7o7Rzo7GKmkqKidjvounWJ8KS95W` | Adapter | 809799705755185000 | 809,799,705.755185 | `4PQKbpXtMjgCDmuPBBALJSDhbP2wrAUurXv8mTdBVWKr` | 809819610.802371 | `Ezyb4yztarEHmWprXnTH5nM2NMrxKjXmtA3txLBw96ea` |
| UNFOLD (pangeaoftv2-31a65a1a-dvn-mint) | `FmdzZeyxifw2BYe897LKLSYeoFuBsEt5LaCDWYMLMGJ8` | Native | 0 | 0 | `3Hd7djN1CRy2bF3eW92hCwFPK3WGJzqfLqWKisUKscWs` | 0 | `6fz3S5ariR3mzBfkftCZbA2F5Zc59F4aqgCi4SzN96ea` |
| LENNY (pangeaoftv2-3dfb4056-dvn-mint) | `5cmAhqs7oUUySseYbRgZ93UF3wZ3buog75KtJZsfCvty` | Native | 0 | 0 | `EuFTyP6WGiUCsiwEYPNY5kzbjAYs2sesV4Vz4XVd1yf3` | 30611.376293 | `dipU2pNEd8VNZGGJzdGCufkimFdYNmNzS8fo3huz6ea` |
| NYA (pangeaoftv2-63a2d939-dvn-mint) | `qLf4ofmLQQvZ9K9bERgWL7es2YCtyPn5KcgYjXzVnPU` | Native | 0 | 0 | `F2An96NYGkCgWMUctJMuj5z369VBjXkJkwBpDy8kqYpn` | 16840.46974 | `B3k9rNAPpSFR8BVYhCpXVQN8kHJfGJppPmroqpMsP6ea` |
| PANGR (pangeaoftv2-95420323-dvn-mint) | `7KVDZLFnW7Qz4CyYk2ucw9YdDyj6JMz2F8kKwQMGJV4M` | Adapter | 786050476073691000 | 786,050,476.073691 | `C4tGD6b7MtbfpHYbfjDJBvDfGLL9qLhaGKB11Er2oRoJ` | 786067946.205912 | `2RGVdaq7BhztbVJ1dXiiUCHjYDLFVZrNehdh59KcS6ea` |
| TRACR (pangeaoftv2-98682a50-dvn-mint) | `GKQ6F69Nth6EX7hMiCborBZQYCdAjvnzwVmGghk8b6Zo` | Adapter | 784141554933477000 | 784,141,554.933477 | `AFN13onqQActZfowYhBik38yJvN4ZYMYaAjokqcxVDtu` | 784149807.606636 | `ChYwV19NE954jgV1k8wYcMrS1TyRYkD8sAWW1Wx3k6ea` |
| BILLIONS (pangeaoftv2-ce6b1bc8-dvn-mint) | `EbWJDjVwwr5CyUBBGqKqHcbnRGwPAufLDRNjGZWapH4b` | Native | 0 | 0 | `9p8bD5SV7ZDqDZKHdZNHraLSgfTMtoQm1d5v6vTHpF6e` | 22942.599522 | `CS3dBnUtxhxq1eqHQdjA9mdTyhgbU8emcpj2mvjhT6ea` |
| GINNAN (pangeaoftv2-e66a329f-dvn-mint) | `F4Di6P2zNwN9xo7HRP5k4fWfqNJV5HBedBBCaWUkqom` | Adapter | 818440628713715000 | 818,440,628.713715 | `4rZi8earmPpWDoWdAqUzLHtg95wW5rYHANPzJeMwLR1J` | 818440628.713715 | `3U5itAmkqR5SthJswc6xcJ6Q19vG8Q9WEdbr4KeNi6ea` |

A Native store (`oft_type` 0) mints on receive (`lz_receive.rs` lines 129-149); `tvl_ld` is always 0 and its escrow holds only fees. An Adapter store (`oft_type` 1) unlocks originals from its escrow on receive (`lz_receive.rs` lines 109-128) and decrements `tvl_ld`; the source enables overflow checks, so an unlock is bounded by `tvl_ld`. The deployed program was not matched to that source.

Nine stores are Native: ONECOIN, CI, PDOG, CUM, KERMIT, UNFOLD, LENNY, NYA, BILLIONS. None locks originals.

Four stores are Adapter and lock originals: BERBS (809,799,705.755185), PANGR (786,050,476.073691), TRACR (784,141,554.933477), GINNAN (818,440,628.713715). A genuine return message from the Ethereum token unlocks from their escrow, and none has an inbound rate limit.

### Calls to repeat (Solana)

- `getAccountInfo` (base64) on each store; fields at offsets from the 8-byte discriminator: `oft_type` u8, `ld2sd_rate` u64, `token_mint` 32, `token_escrow` 32, `endpoint_program` 32, `bump` u8, `tvl_ld` u64, `admin` 32, `default_fee_bps` u16, `paused` u8, `pauser` Option<32>, `unpauser` Option<32>.
- `getTokenAccountBalance` on each `token_escrow`.
- `getAccountInfo` (base64) on each PeerConfig account: `peer_address` 32, `enforced_options` (two length-prefixed vectors), `outbound_rate_limiter` and `inbound_rate_limiter` Option<RateLimiter>, `fee_bps` Option<u16>, `bump` u8.
- The store admin and programs: `getAccountInfo(46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo)` returns no account and the address is off the ed25519 curve; `PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)` with bump 253 is that address; `getAccountInfo(Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)` has programdata `Gch8WKuoRqbzCF7piHLEdVk4iAt5EnuoWkf2NwU9NhBg`, whose byte 12 is 1 and bytes 13..45 are `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL`; `getAccountInfo(SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf)` has programdata `281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn`, whose byte 12 is 0.

## WGC: the five peers not read before

| Chain (eid) | Peer | What it is | Holds originals |
|---|---|---|---|
| Aptos (30108) | `0x6240465b51906a19860287e48cfeab0e710ba7df2b68247c501b34475e6499e1` | Aptos OFT object: `OftImpl` holds the `burn_ref` and `mint_ref` of the Wild Goat Coin fungible asset (`0xaef817092359dfa234e87490611c42aa1597371df367286b641ea5d9f7a69de9`, symbol WGC, 6 decimals); no `FungibleStore`; `OAppStore` admin and delegate `0x0`, blocklist off, fee 0 | No: mints on receive |
| Solana (30168) | `6MQ6pHGeu4GpJMBGRKHUaRKc1ARg8y6L5hCKubUqyjnT` | Native OFT store owned by the OFT program `1pxkkP66ntXRtBDt4yb92SAZofqi7ZD68VesDGSWGC3`; `tvl_ld` 0; escrow `4mvPEBbkYigrWBGZAoswpUGzk5ifd1f5m8Zb2jTyCAZ2` holds 0; admin `CJ9qJw7sLzwbswAaRvEVxuZn6LbeCpPe1XM5JL7R6kji`, paused false, no pauser or unpauser; PeerConfig for 30101 names the Ethereum token, no rate limit; the programdata account has no upgrade authority | No |
| Lyra (30311) | `0x3d63825b0d8669307366e6c8202f656b9e91d368` | `WGC_SuperchainOFT`: an OFT token (verified source); `_debit` burns, `_credit` mints; `crosschainMint`/`crosschainBurn` are callable only by the Superchain token bridge predeploy | No |
| Lisk (30321) | `0x3d63825b0d8669307366e6c8202f656b9e91d368` | `WGC_SuperchainOFT`, the same code as Lyra (verified source) | No |
| Swell (30335) | `0x3d63825b0d8669307366e6c8202f656b9e91d368` | `WGC`: `token()` is the peer itself, `symbol()` WGC, `name()` Wild Goat Coin, balance of the peer 0, `peers(30101)` the Ethereum token, `owner()` `0x0` | No |

### Calls to repeat (WGC)

- Aptos: `GET /v1/accounts/0x6240465b51906a19860287e48cfeab0e710ba7df2b68247c501b34475e6499e1/resources`; `OftImpl` and `OAppStore` as above; `GET /v1/accounts/0xaef817092359dfa234e87490611c42aa1597371df367286b641ea5d9f7a69de9/resource/0x1::fungible_asset::Metadata`.
- Solana: `getAccountInfo` (base64) on the store, on the program `1pxkkP66ntXRtBDt4yb92SAZofqi7ZD68VesDGSWGC3` and its programdata account; `getTokenAccountBalance` on the escrow; `getAccountInfo` on the PeerConfig PDA under that program for eid 30101.
- Lyra, Lisk, Swell: `eth_call` `token()`, `symbol()`, `name()`, `owner()`, `peers(30101)` and `balanceOf(peer)` on `0x3d63825b0d8669307366e6c8202f656b9e91d368`, and the verified source on each chain's explorer.
