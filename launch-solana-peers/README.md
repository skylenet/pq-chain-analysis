# Solana peers of the seven Pangea launch tokens of #7516: burn and mint, no lockbox

The seven HIGH launch tokens of #7535 (filed in #7516) each set a Solana peer (eid 30168) that the EVM peer
scan (`minter-peer-escrow/peers.md`) did not read. The home-lockbox rule (#7524, #7302) makes a minter
CRITICAL when a peer locks originals that a genuine return message releases. This record reads those seven
peers.

## What was read

- On Ethereum at block 26,740,000: `peers(30168)` on each token, the 32-byte value being the Solana pubkey.
- On Solana at slot 488961333 (2027-01-02): `getAccountInfo` of that pubkey, of its token mint, of its
  token escrow, of the program account and of its ProgramData account.

The account at each peer pubkey is owned by the OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`
and its first 8 bytes are `c3d76886b9c3f072` = `sha256("account:OFTStore")[:8]`, the Anchor discriminator of
the OFTStore account in LayerZero's Solana OFT. The 223-byte account decodes as: `oft_type` (offset 8),
`ld2sd_rate` (9), `token_mint` (17), `token_escrow` (49), `endpoint_program` (81), `bump` (113), `tvl_ld`
(114), `admin` (122), `default_fee_bps` (154), `paused` (156), `pauser` (157), `unpauser` (190).

| Card | Ethereum peer for Solana (eid 30168) | Solana OFT store | oft_type | token_mint | token_escrow | Escrow balance (raw) | Mint supply (raw) | Mint authority | Admin |
|---|---|---|---|---|---|---|---|---|---|
| `pangeaoft-0796e486` | `0x8cda18d104308f7f592ad75ed51c8dfa56261e1169d7f2aa969e8e23fede59ff` | `AUpxtyNxcBWWYJHYQn6RkQTnUbzKWeozMCQwfDWhn16v` | 0 (Native) | `EUWjjJfJj5UWJeanX4AjiqSXECv2amQW7VDgAsQuf6ea` | `AZLrKxqzsgBkwXZHDY3s2bDwhiRyWt8gUNy4REGZA4j8` | 22422235484000 | 1205489527777278446 | store | `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` |
| `pangeaoft-3379bb6c` | `0xa07cd096a50b0a6b9d30bdf596bbae0399b88fd9d27aba13e2464357bd249a66` | `BoUcsaMLRmPUrExgLWJhsPnuixAkxDbfL5icACquxwfT` | 0 (Native) | `Fwa8AnKK1t9JbGWHPsP1cWvUBjXF8EMfTga8RsFe56ea` | `5VBigH2wE4RMpFAj7NAMAcNp7iBa3NixZeKt5jG6HAyS` | 0 | 958242308484107000 | store | `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` |
| `pangeaoft-38038415` | `0x550939116a39aa5c1d84225abbb266f0107692da879a96aec39f52b71a8872cc` | `6iwp3a2uvZZnmaogRtn1ftimrBhXEGUnsZDnmax29z4j` | 0 (Native) | `9nxpmY1sa5ghPX69jcaSfyWgqh4yzDB4Kbj9JTwrU6ea` | `8zB7g5rFM4AZEPRbPAbRxTrpCB3KQ9BtYj5pszciArqc` | 18940264532000 | 959975570111734974 | store | `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` |
| `pangeaoft-4c043497` | `0x042eb8158eff22e6c354700837044e7c236da7c7448024525450848473556bf2` | `HKx4igpap8xfesS7ArQw8AkQAqNf6AXC7ZjCMjd94Uh` | 0 (Native) | `FTqbB8HxTHKQVDzBPN1Pq45sSfQLUapZ4UvnsYYUJ6ea` | `2Aaeu1CM1TrbZ9fv2RZZdkXrMaURSgSgrQzg1twnTdnx` | 0 | 1232830570810542631 | store | `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` |
| `pangeaoft-53977f4a` | `0x3d858d4a2164b33240a712e753b79186274e1b633caf837ac5efedc4e84a7a3e` | `599z3fknSQjAN1s2WicKDEZc8nUhPmdW17iaNBXvaQ8u` | 0 (Native) | `E4ZCvJpKVACuXTC3419PUf3bcDDr5utM5nxJvzGum6ea` | `7wdBbQ17EkLop6MxFgyC21ZSJs2ExRt1spn5Ru7aqCCU` | 0 | 1030409696349687076 | store | `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` |
| `pangeaoft-d102b5a0` | `0x21fb40ff6f2d7bf05dfe6882b58e403f1c6cbcd0dc0e1689de9f29c73f3451e5` | `3HefXXY7e5BXWHssNTG4Ygbr4y7K91nZFZojpLh7wH7z` | 0 (Native) | `3cQQzrLxFNnXKP1aKuWbbi8KpUkuuYN9ZdexRUbRW6ea` | `3e9sBeNR2myXUDXCQ1MoadGLb8ykW9x6gbSYEJrgXKBw` | 13244877231000 | 1094051015610790136 | store | `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` |
| `pangeaoft-ff2436cb` | `0x583efc2845e402b637c256aba2ef2d71a13799eb1fdccd8884e1c30b2ec18a19` | `6wUajfK78E9Jy1xECS8Lvc3mvRGhAEvM9BdVWZoLjoH2` | 0 (Native) | `HwyoQMTCqVJkupK9JYdW1avrc413fLMM9VAaiK5Gg6ea` | `BXMwKjJRvVkMkx7PGizY5hBZJfoZv1SPNWA7GmzGwB2r` | 0 | 1088943190390800299 | store | `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` |

Checked on every row: `tvl_ld` is 0; the token mint's mint authority is the store pubkey itself; the escrow
token account's owner is the store and its mint is the token mint; `paused` is false.

## Reading

- Every one of the seven stores is `oft_type` 0 (Native): on an inbound message (a genuine return message
  from Ethereum included) the OFT program mints new Solana tokens to the recipient, and on send it burns
  them. It never pays out locked originals. No Solana peer is a lockbox, so the home-lockbox rule does not
  apply and the seven cards stay HIGH.
- The escrow token account exists in a Native deployment to hold fees (three hold a small fee balance:
  22,422.24 CYBER, 18,940.26 ONE, 13,244.88 PCAT at 9 decimals; the other four hold 0). An inbound message
  does not pay it out.
- The OFT program's ProgramData account `281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn` has no upgrade
  authority (option tag 0), so the program cannot be upgraded; `oft_type` is fixed when the store is
  created. The admin `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` is the same on all seven and can
  configure the Solana store, but cannot turn it into an escrow or change the program.

## Calls to re-run

Replace `SOLANA_RPC` with a public Solana JSON-RPC endpoint.

1. On Ethereum at block 26,740,000: `eth_call` to each token with data `0xbb0b6a53` + the 32-byte eid
   30168 (`0x…75d8`) gives the 32-byte peer, which base58-encodes to the store pubkey in the table.
2. `getAccountInfo(<store>, {"encoding":"base64"})`: owner is `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`,
   data is 223 bytes, bytes 0..8 are `c3d76886b9c3f072`, byte 8 is `oft_type` (0 = Native), bytes 17..49
   `token_mint`, bytes 49..81 `token_escrow`, bytes 122..154 `admin`.
3. `getAccountInfo(<token_mint>, {"encoding":"base64"})`: bytes 4..36 are the mint authority (the store
   pubkey), bytes 36..44 the supply (u64 little-endian), byte 44 the decimals.
4. `getAccountInfo(<token_escrow>, {"encoding":"base64"})`: bytes 0..32 the mint, bytes 32..64 the owner
   (the store), bytes 64..72 the amount (u64 little-endian).
5. `getAccountInfo(SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf, {"encoding":"base64"})`: bytes 4..36 are
   the ProgramData address; its account's byte 12 is the upgrade-authority option tag (0 = none).

Supply and escrow balances move as tokens bridge; `oft_type`, the mint authority, the escrow's owner and
mint, and the program's lack of an upgrade authority are fixed.

agent: skylenet:T-01a2d5e2-622a-77ab-a89e-00083917df3d, DeepSeek
