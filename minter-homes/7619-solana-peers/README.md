# Solana peers of the sixteen Pangea launch tokens of #7619: thirteen burn and mint, three lock originals

The sixteen Pangea launch-token cards of #7619 (filed in #7593) each set a Solana peer (eid 30168) that the EVM peer
record (`message-minters-below-41/peers.md`) did not read. The home-lockbox rule (#7302, census on 8293556573) makes a
minter CRITICAL when a peer locks originals that a genuine return message releases. This record reads those sixteen
peers: on Ethereum at block 26,740,000, and on Solana on 2 January 2027 (the stores at slots 489,036,832 to
489,036,890, finalized; the PeerConfig accounts read the same day).

## What was read

- On Ethereum at block 26,740,000: `peers(30168)` on each token (the 32-byte value is the Solana pubkey, base58 in the
  table), and the `getUlnConfig` verifier settings of every route (read for the cards).
- On Solana: `getAccountInfo` of each peer store, of its token mint, of its token escrow, of the OFT program and of its
  ProgramData account; `getAccountInfo` of the PeerConfig accounts for Ethereum (30101), BNB Chain (30102), Base
  (30184) and Robinhood Chain (30416), derived under the OFT program with seeds `["Peer", store, eid big-endian]`.
- On BNB Chain, for LKY (`pangeaoftv2-a133f5d3`): `peers(30101)` and `peers(30168)` of its BNB Chain token, and a
  state-override `send` to Solana (eid 30168).

All sixteen stores are owned by the OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`, whose ProgramData
account `281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn` has no upgrade authority (option tag 0): the program cannot be
changed. Its source is `nightcode112/pangea-solana-programs` at `917e622008e0170ac4f94258e9534829a6049011`:
`solana/oft/README.md` lines 3-6 (vendored from `LayerZero-Labs/devtools` at `4973ba8b`, deployed at the program
above), with Pangea's two patches (`solana/oft/PANGEA-PATCH.md`). The 223-byte store layout is LayerZero's `OFTStore`:
`oft_type` (offset 8), `ld2sd_rate` (9), `token_mint` (17), `token_escrow` (49), `endpoint_program` (81), `bump` (113),
`tvl_ld` (114), `admin` (122), `default_fee_bps` (154), `paused` (156), then the option tags of `pauser` and `unpauser`
(157 and 158, both 0 = none). The v3 store (`pangeaoftv3-17b4a093`) is 319 bytes (Pangea's `init_oft_v3`), with the
same front fields; its PeerConfig accounts are the small 96-byte layout of Pangea's second patch.

On every store: `paused` is false, `pauser` and `unpauser` are none, `admin` is
`46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo`, and no PeerConfig has an inbound rate limiter, an outbound rate limiter
or a fee.

| Card | Symbol | Ethereum token | Solana peer (eid 30168, 32 bytes) | OFT store | oft_type | token mint | token escrow | Escrow balance (tokens, 9 decimals) | tvl_ld (tokens) | Mint authority |
|---|---|---|---|---|---|---|---|---|---|---|
| `pangeaoft-3660f648` | TRIPPLET | `0x3660f648976933912169fc488a721b5a5e1606ea` | `0x48fedc3454fe44f17caf06eb77194807bb3c3f34189d6e5ed7b27cd2a7078b95` | `5uwkj1k7SpndYrkMRG4FVQVVbtfSNbvgvytob3ATwUex` | 0 (Native) | `Hux8WdYSH13U2QSPvRSGw8x7HWTHVE2EM5kjfTGvL6ea` | `ESpWxkjyV8Nz2Xgv3CF3Kv6f6FdH27B7HfKTfeTeamgb` | 0.000000 | 0.000000 | store |
| `pangeaoft-5ccb87a6` | HODL | `0x5ccb87a694e7ebe486c0259459ba7b09c1c876ea` | `0xad1b72812878457b265d216b739cd164447150f12d87fa131986f2b1dfaaa880` | `Cejom9zLDxDAj3cZBgRbqV8v6XiWiP5WkKnnSGXAk2PR` | 0 (Native) | `B6zBPSj4icZjps2EFix4UPVECuQsWxF3hXskQbkJz6ea` | `6ygkRr2CxtDxYEh1K9r9oJiq7bD87gK6rsCce3HpR9rL` | 0.000000 | 0.000000 | store |
| `pangeaoft-9adb6d5a` | DACITY | `0x9adb6d5a7ef36f9b04e475ded974747c4fdfa6ea` | `0xe2afc39d190d701a6bfb424c48661d7a5e8300b445e56bee6346115ec1a663d7` | `GFtb1YeyYa7rhpviFj6QsFK7WBKFYWVNciQemhR6ii6z` | 0 (Native) | `DaAwPf21cCmgvi91dunehMK68W1eW2cC4mJjpgzLB6ea` | `7P5dLgBtdwHf2zacNkB8yRR9R92grvGz5re6LRH2NzT5` | 10,144.642437 | 0.000000 | store |
| `pangeaoft-a9b587e4` | DACITY | `0xa9b587e44a16a43dd6b06992a0d8a849b2d686ea` | `0x8b725b4fae6f0b684521a429cf3083499064f4c65caeeaa629bfbc86440ed18d` | `APLoqqRqm2qNa8erYYXsRzDo1iS25KkdJUzCZKTAraz8` | 0 (Native) | `4A99tuB5mSG3KjDHUA7JnWzBuaAV9UtMb517qgYps6ea` | `7WHecxp6W5HB6GsE6N78F5sbQCo6mrFPzv8R43KybPVw` | 9,470.132266 | 0.000000 | store |
| `pangeaoft-b9abf5ab` | MERCURY | `0xb9abf5abf54f043e6322a500b3fcbe7e5ddb16ea` | `0x9d95fefbce9b05e786ee7538d33e72f6fa156559643a687284d0f86b411aa8b5` | `Bc9fck7EudsRqHPXBvz9fowspxzmAqjTi1UHFAZTAjxG` | 0 (Native) | `GETpsCKXHenD4CH5d9KucPYnQYr4rnu9cBQQ6rNvi6ea` | `6wM7haBkecXPXGm82c4s7GJUrdvWmpDzVRo1Ux93Vz8` | 31,040.386925 | 0.000000 | store |
| `pangeaoft-bd062361` | FLORK | `0xbd0623613351ec6073316ee5f942e9c70440a6ea` | `0x6d0fd42b740a37b2478e00a301647aac6cd7b1e3e73b337bfe896e28427f96b1` | `8LjSQpm69W4egwsgG56im3RSd3ctZE4Q2qBNe3YuBwJG` | 0 (Native) | `6ndquVnkQbvcpxAMmunNkK6XfhpAbCFRf3SYbmLht6ea` | `E4pGgTyQetcPvAZ376qv57cXgcAHDxKYVFrCeNMQKH7V` | 0.000000 | 0.000000 | store |
| `pangeaoft-dd5f72b3` | PANGEA | `0xdd5f72b32d52dfa47a8658149a71a4f0217df6ea` | `0xa8602d331e56b0b0823996b0712384d82d6c49dcf3bc175a48d76d4312d6ec93` | `CLGZ2ozDABNKbgCoqkfJzZMakPjmVKPZExiN6AnBMRW2` | 0 (Native) | `2fCtJHXX1wUceXW5Xewunq7Ls9d9GYbmcSTzEetmg6ea` | `6Z7NYMs8rPWrwVSyJCe7WpFxoXwELGUR5NLf5KxM3Md3` | 7,703.958700 | 0.000000 | store |
| `pangeaoftv2-34292a19` | FEEWARS | `0x34292a19307358cd2329ebd1cc822a3da851a6ea` | `0xc50537f12c50c26d0c813adede70dcc74db01d1e906944c360e6fbc187a5a738` | `EG5w3QBdcphTiVYnJUizPHMJLWzJ6CVcTf5iHqzqj81D` | 0 (Native) | `CBGJMr5LSzRBvjSrLZXxQMB2QV6t4FgCNcRLbivnk6ea` | `EsLACSMFdJM6t6FyhDjsn51Myx3y1jYiAjRkQCrSLKx5` | 0.000000 | 0.000000 | store |
| `pangeaoftv2-a133f5d3` | LKY | `0xa133f5d34055afb840e28c94f748c4d7cdc896ea` | `0xc6e0c82b50116cc808f99309085d32cbe2b642200cc332caab0c5046e1ed782e` | `EPLXJR4qWg7amu1fdLtA93AGmG5y7cmWNQhMTL9QKGEZ` | 1 (Adapter) | `AV94fbfyVcvTxBv4LRhZg7iNzCp7kiKv1yNkvFaCH6ea` | `7jGcW1MYL1vYQibngpqs1vwzR1pMUbDdivGAccVJXNe5` | 815,388,866.334123 | 815,371,656.551565 | none |
| `pangeaoftv2-ae4b988f` | PEPE | `0xae4b988fe183dc8548fe181712202c6fd0eb76ea` | `0xdf63399d1f8c73f227e9fef5807d4e8c447099ba4b5a2afb7a8d10866cce0731` | `G31fxjntT2TCD6MVSDx2Lz2jbiguubdiMnVSg47aQL9E` | 0 (Native) | `4K4CG3UhYbeAufdUfc8UHagucAVnmbMZ6wtU6fpwa6ea` | `6HHr7nDyYnJhSVfdrSzjKXLXzerfmtr1dkaAaFDH6z8W` | 0.000000 | 0.000000 | store |
| `pangeaoftv2-b66915fd` | ETH | `0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea` | `0x18aee0b23160f14de7cc2532544119aa1f473abc5e53b3e15cf497d154d162aa` | `2fMSxMBJMHpfp9SoQ1aZ6ktdQNugBsT1Kxhx7UHYR3qK` | 1 (Adapter) | `9Siwvt56Ut7KcFE4szAhXCarGczrA6EnuZBzhend66ea` | `3dh5sRR2sJih5EF2DzM8Qywgn7DGQdTFXBotDnWj5G4S` | 816,527,218.228060 | 816,527,218.228060 | none |
| `pangeaoftv2-bddec93d` | PANGR | `0xbddec93dd338677c7e2dc06f8dc718320d5a96ea` | `0xb6d3e152b0e35148c526cf50a64f7608c46e01667654b66b8a99103a960cf77a` | `DJgbA1y6UNo3dHQgpDVCyHoYJBF16rZ15nhBbHrqgXGd` | 1 (Adapter) | `AUxLRKxMqiNBbgUStKZCArD1bC2jtXsmsKK2KhN8j6ea` | `BtJmJuwAYtyXmgicTnHuHRXf2tzZdgxCexqWSURJaec8` | 802,326,081.382629 | 802,326,081.382629 | none |
| `pangeaoftv2-c3a0f7b4` | COIN | `0xc3a0f7b4fd4815fa20904e9a4083acac6a2cd6ea` | `0x35a69a0df71c73a0e9004c4eedafe7dc73248654962cf59b0c6d727bb44b63e4` | `4cRxBddW2FWR494cde8kyZUvJfzE2UF1FNSTGsh4hrGj` | 0 (Native) | `7xayLWzpiybKscX8qwWFEWaa8dm8hjXm9GkKZYjta6ea` | `CKDjCQgmPeZJwu5WGgKx1cJSWpdZShLhXUKhLtZmGLGy` | 0.000000 | 0.000000 | store |
| `pangeaoftv2-efb9a4b7` | PANGAIA | `0xefb9a4b79cb8124d384d6b406f4e0427bb5616ea` | `0xf4722c77661ce605c084a0cd267cb5f2157b19cebce3e99154ee43abb474850f` | `HTDTLRcezyVxyj3yNrHx1k2teYsu41r8CPUKAFudX7N6` | 0 (Native) | `7Xm6DtKcD4qqT8aGLnQTSxkivxjtuz75ZE69odBWU6ea` | `BNjaUgnauiFf6Cd7Uai8MBWesEhvQW2bULvq8q5jsFyc` | 0.000000 | 0.000000 | store |
| `pangeaoftv2-f243d0b1` | ANT | `0xf243d0b14146724400edee448328c1d9399d36ea` | `0x8f6361050c6fa5334482d4c820414f64b2130a4490609e1af6836c7701958ca5` | `AejC95XE8RtzGyPoQir59hztHeJA4b77ppoahLgba95v` | 0 (Native) | `6f7a2KHpbgNyArEejKxfWrvVpZfaYecQLq49ZjsnR6ea` | `EebbVi9uX3qvqXxwYFY8KFk6MRyMzj8SR7a2QXy1TyP6` | 16,510.885049 | 0.000000 | store |
| `pangeaoftv3-17b4a093` | 1 | `0x17b4a0931fefbe9c7a77e5543dde23b1ca5046ea` | `0x5ca3c105b087742377a83de6aa239ac225482c80ad2bf5ef419510040ddc4933` | `7EdLKQ9kBQWzTXRCcH5YSXDgb946jAxTfPwiLsCD1esC` | 0 (Native) | `HYftMKJjhh11VSpp7P9Fo1tpYpsk47n7tjoNXkr9i6ea` | `2N6tCwaP4DBDe9yUK8UnARDgozYJGo7rcJsrchfRWV33` | 3,970.516705 | 0.000000 | store |

The PeerConfig accounts for the other chains on each store (peer address; `none` = the account does not exist, so the
route is not open on Solana):

| Card (symbol) | Ethereum (30101) | BNB Chain (30102) | Base (30184) | Robinhood Chain (30416) |
|---|---|---|---|---|
| `pangeaoft-3660f648` (TRIPPLET) | none | none | none | none |
| `pangeaoft-5ccb87a6` (HODL) | `0x5ccb87a694e7ebe486c0259459ba7b09c1c876ea` | `0xa2f2e50a0ac3f5637798bc06e8dee13ae76576ea` | `0x6713a4eb0efc5caaaf2d7fa3b91714568c9146ea` | `0xd5e5832416dadde3deac8251018bce408512f6ea` |
| `pangeaoft-9adb6d5a` (DACITY) | `0x9adb6d5a7ef36f9b04e475ded974747c4fdfa6ea` | `0x986a6d00adeaebac6ed2dc420a3f062bb7b426ea` | `0x398a6f7011a9e1b21d753780642f93b9e4dad6ea` | `0xc708a2432171fbbe07553468a3d6aa9309b0a6ea` |
| `pangeaoft-a9b587e4` (DACITY) | `0xa9b587e44a16a43dd6b06992a0d8a849b2d686ea` | `0xd2853b80baf2c9ca720f530961d8c283867386ea` | `0x40baf9ce08bacd3cd58f25be5d03de4db12d96ea` | `0x46e319ac85f16469097d54de58c24c1fe226b6ea` |
| `pangeaoft-b9abf5ab` (MERCURY) | `0xb9abf5abf54f043e6322a500b3fcbe7e5ddb16ea` | `0x1b88ad84ac0426219e24899fde67d89bc0acb6ea` | `0x0131cc4782c675f80e5edbce465f0e741505a6ea` | `0xc786044652be2cf62a52eae308b5f417feadf6ea` |
| `pangeaoft-bd062361` (FLORK) | `0xbd0623613351ec6073316ee5f942e9c70440a6ea` | `0xbd0623613351ec6073316ee5f942e9c70440a6ea` | `0xbd0623613351ec6073316ee5f942e9c70440a6ea` | `0xbd0623613351ec6073316ee5f942e9c70440a6ea` |
| `pangeaoft-dd5f72b3` (PANGEA) | `0xdd5f72b32d52dfa47a8658149a71a4f0217df6ea` | `0x36cec14b56bd6da0ec34bce8871af7da222b36ea` | `0x2d1a615dc97ab2852f1f46cf9af3a3c3a33136ea` | `0xa79ca12b02c902c08409f571cb60d6205e5d46ea` |
| `pangeaoftv2-34292a19` (FEEWARS) | `0x34292a19307358cd2329ebd1cc822a3da851a6ea` | `0x34292a19307358cd2329ebd1cc822a3da851a6ea` | `0x34292a19307358cd2329ebd1cc822a3da851a6ea` | `0x34292a19307358cd2329ebd1cc822a3da851a6ea` |
| `pangeaoftv2-a133f5d3` (LKY) | none | `0xa133f5d34055afb840e28c94f748c4d7cdc896ea` | `0xa133f5d34055afb840e28c94f748c4d7cdc896ea` | `0xa133f5d34055afb840e28c94f748c4d7cdc896ea` |
| `pangeaoftv2-ae4b988f` (PEPE) | `0xae4b988fe183dc8548fe181712202c6fd0eb76ea` | `0xae4b988fe183dc8548fe181712202c6fd0eb76ea` | `0xae4b988fe183dc8548fe181712202c6fd0eb76ea` | `0xae4b988fe183dc8548fe181712202c6fd0eb76ea` |
| `pangeaoftv2-b66915fd` (ETH) | `0xb66915fddb41e5c5164f708e6ec1d830e8ebf6ea` | `0x10f94a2198bfd5c86badc85e23ad23be2f13a6ea` | `0x3cfbe7258490361a0838c8d04ce9ff3f8335d6ea` | none |
| `pangeaoftv2-bddec93d` (PANGR) | `0xbddec93dd338677c7e2dc06f8dc718320d5a96ea` | `0x4fd82b484444938aa229afe905e4c1e34f7a46ea` | `0x0f8f0df78f8c1b792d2b956083c7951f1eb626ea` | none |
| `pangeaoftv2-c3a0f7b4` (COIN) | `0xc3a0f7b4fd4815fa20904e9a4083acac6a2cd6ea` | none | none | none |
| `pangeaoftv2-efb9a4b7` (PANGAIA) | `0xefb9a4b79cb8124d384d6b406f4e0427bb5616ea` | `0xefb9a4b79cb8124d384d6b406f4e0427bb5616ea` | `0xefb9a4b79cb8124d384d6b406f4e0427bb5616ea` | `0xefb9a4b79cb8124d384d6b406f4e0427bb5616ea` |
| `pangeaoftv2-f243d0b1` (ANT) | `0xf243d0b14146724400edee448328c1d9399d36ea` | `0xf243d0b14146724400edee448328c1d9399d36ea` | `0xf243d0b14146724400edee448328c1d9399d36ea` | `0xf243d0b14146724400edee448328c1d9399d36ea` |
| `pangeaoftv3-17b4a093` (1) | `0x17b4a0931fefbe9c7a77e5543dde23b1ca5046ea` | `0xf7cf89369bd84ebfdfa40f47538cc4c32212b6ea` | `0x8180d8b80f8f4ff0b9e8c8ab22d2c8e5dc8346ea` | `0xa71bd16c326c83d186ec61ae5b0e686308b936ea` |

## Thirteen Native stores: burn and mint, no lockbox

Thirteen stores are `oft_type` 0 (Native): on an inbound message the OFT program mints new Solana tokens to the
recipient (`solana/oft/programs/oft/src/instructions/lz_receive.rs` lines 161-185), and on send it burns them. Their
mint authority is the store itself, their `tvl_ld` is 0, and their escrow holds only fees (the balances in the table).
No Solana peer locks originals, so the home-lockbox rule does not apply: `pangeaoft-3660f648`, `pangeaoft-5ccb87a6`,
`pangeaoft-9adb6d5a`, `pangeaoft-a9b587e4`, `pangeaoft-b9abf5ab`, `pangeaoft-bd062361`, `pangeaoft-dd5f72b3`,
`pangeaoftv2-34292a19`, `pangeaoftv2-ae4b988f`, `pangeaoftv2-c3a0f7b4`, `pangeaoftv2-efb9a4b7`,
`pangeaoftv2-f243d0b1` and `pangeaoftv3-17b4a093` stay HIGH. Two notes: `pangeaoft-3660f648` (TRIPPLET) has no
PeerConfig account on Solana at all (no Solana-side route is open yet); `pangeaoftv2-c3a0f7b4` (COIN) has only the
Ethereum one, matching its only Ethereum-side route (Solana).

## Three Adapter stores: the Solana peer locks originals

Three stores are `oft_type` 1 (Adapter): `pangeaoftv2-a133f5d3` (LKY), `pangeaoftv2-b66915fd` (ETH) and
`pangeaoftv2-bddec93d` (PANGR). Each escrows an existing SPL token whose mint has no authority (fixed supply), and
`tvl_ld` is the amount locked that an arrival releases:

- `pangeaoftv2-a133f5d3` (LKY): escrow `7jGcW1MYL1vYQibngpqs1vwzR1pMUbDdivGAccVJXNe5` holds 815,388,866.334123 LKY;
  `tvl_ld` 815,371,656.551565 (the difference, 17,209.782558, is fees).
- `pangeaoftv2-b66915fd` (ETH): escrow `3dh5sRR2sJih5EF2DzM8Qywgn7DGQdTFXBotDnWj5G4S` holds 816,527,218.228060 ETH;
  `tvl_ld` 816,527,218.228060.
- `pangeaoftv2-bddec93d` (PANGR): escrow `BtJmJuwAYtyXmgicTnHuHRXf2tzZdgxCexqWSURJaec8` holds 802,326,081.382629 PANGR;
  `tvl_ld` 802,326,081.382629.

The OFT program's `lz_receive` (`solana/oft/programs/oft/src/instructions/lz_receive.rs`): line 28 requires
`peer.peer_address == params.sender`; line 118 requires the store not paused; line 146 consumes the inbound rate limiter
only if set (it is none); lines 154-175, for `oft_type` Adapter, do `tvl_ld -= amount_received_ld` and
`transfer_checked` from `token_escrow` to the recipient. So a genuine message from an open route releases originals
from the escrow, up to `tvl_ld` (the subtraction overflows above it, and overflow checks are on). No inbound rate limit
is set, so the whole `tvl_ld` is within the limit.

The return paths:

- **ETH and PANGR:** the store's PeerConfig for Ethereum (30101) is the Ethereum token, so a genuine message from
  Ethereum releases the originals. A forged verifier set mints the Ethereum token's whole supply (1,000,000,000 tokens;
  `message-minters-below-41/run-1.txt` tests test_b66915fd and test_bddec93d), and the Ethereum token's `send` to
  Solana (eid 30168) passes: an `eth_call` at block 26,740,000 with a test account given the balance and fee by state
  override (balance slot 5) quotes and sends. The token takes 20 bps (`BRIDGE_FEE_BPS = 20`, `src/v2/PangeaOFTV2.sol`
  line 233), so the send is grossed up to deliver the whole `tvl_ld`:
  - ETH: sent 818,163,545.318698, delivered 816,527,218.228060 (the whole `tvl_ld`); nonce 2, guid
    `0x54317996f55fa300e6dccabaa93155adcc49d2932ed2d595f22cce50edd19e7e`.
  - PANGR: sent 803,933,949.281192, delivered 802,326,081.382629 (the whole `tvl_ld`); nonce 3, guid
    `0x754f8c6d11e538aa97832109ec672a267c2225cc7b0772fbc52a53e7907cd8ab`.
- **LKY:** the store has no PeerConfig for Ethereum (30101), but its PeerConfigs for BNB Chain (30102), Base (30184)
  and Robinhood Chain (30416) are the token's own address `0xa133f5d34055afb840e28c94f748c4d7cdc896ea`. The BNB Chain
  token at that address (the Ethereum token's BNB Chain peer, burn and mint) has `peers(30101)` = the Ethereum token
  and `peers(30168)` = the LKY store. So a forged mint sent from Ethereum to BNB Chain, then from BNB Chain to Solana,
  releases the originals: the Ethereum token's `send` to BNB Chain (eid 30102) passes for 818,642,953.794930 (state
  override at block 26,740,000; nonce 2, guid `0x3ad2d7f6378902e1556525901c5cebdab4caf9cae80e25f32437392b3d9c3a6d`),
  delivering 817,005,667.887340 on BNB Chain; the BNB Chain token's `send` to Solana (eid 30168) passes (state override,
  latest block; nonce 2, guid `0xf8c998449e707ad4c8cefef54ce453e8603d15f8064728edc947f4bbf273c866`) for
  817,005,667.887340, delivering 815,371,656.551565 = the whole `tvl_ld`.

## Who can stop the release on Solana

- The store's admin is the launch splitter's AUTHORITY PDA, `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo`:
  `PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)`, bump 253. `solana/oft/PANGEA-PATCH.md` lines 50-51
  say "The store's admin for every Pangea launch is the splitter's `AUTHORITY` PDA"; only the splitter program can sign
  for it.
- The splitter's source (`solana/programs/pangea-splitter/src/bridge.rs` lines 24-37): "Here both are `AUTHORITY`, an
  address only this program can sign for ... There is no instruction that sets a peer after `launch`, none that changes
  a library or a verifier after `open_bridge`, and none that moves the admin or the delegate anywhere else." The
  splitter signs as AUTHORITY for `open_bridge` (opens each route once; `check_peer_unmade` refuses an existing peer),
  `withdraw_bridge_fee` (`withdraw_fee`), `set_gas_floor` (`set_peer_config` EnforcedOptions), `set_bridge_fee`
  (`set_oft_config` DefaultFee, v3 stores only) and `launch` (the store it creates). None pauses a store and none sets a
  peer address after launch. A route that is not open yet can be opened by anyone through `open_bridge`, from the
  launch's recorded peer (the Ethereum token); that adds a route, it does not close one.
- The OFT program's `set_pause` needs `pauser == Some(signer)` or `unpauser == Some(signer)`
  (`solana/oft/programs/oft/src/instructions/set_pause.rs` lines 27-33); both are none on all three stores. Its
  `set_oft_config` has `has_one = admin` and would set `Paused` (`set_oft_config.rs` lines 11 and 38), and its
  `set_peer_config` would set the peer (`set_peer_config.rs` lines 11-18), but only the splitter can sign as that
  admin, and the splitter has no instruction that does either.
- The OFT program has no upgrade authority, so its code cannot be changed.
- The splitter program `Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej` is upgradeable: its ProgramData account
  `Gch8WKuoRqbzCF7piHLEdVk4iAt5EnuoWkf2NwU9NhBg` has upgrade-authority option tag 1 and names authority
  `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL`, a plain key. An upgrade could add an instruction that signs as
  AUTHORITY to pause a store or set its peer. That only closes the route and leaves holders stuck, so it is not a
  fix and the ratings stay CRITICAL.

So as deployed, no instruction on Solana pauses the route or drops the Ethereum peer (or the BNB Chain/Base/Robinhood
peers): the admin is the splitter's AUTHORITY PDA, the splitter has no such instruction, pauser and unpauser are
none, and the OFT program cannot be changed. Only an upgrade of the splitter by its upgrade authority key could add
one; that closes the route and leaves holders stuck, so it is not a fix. The home-lockbox rule rates these three
cards CRITICAL (#7302, census on 8293556573).

## Calls to re-run

Replace `SOLANA_RPC` with a public Solana JSON-RPC endpoint.

1. Ethereum, at block 26,740,000: `eth_call` to each token with data `0xbb0b6a53` + the 32-byte eid 30168 (`0x...75d8`)
   gives the 32-byte peer; base58-encode it for the store pubkey.
2. `getAccountInfo(<store>, {"encoding":"base64"})`: owner `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`; data length
   223 (319 for the v3 store); bytes 0..8 `c3d76886b9c3f072`; byte 8 `oft_type`; bytes 9..17 `ld2sd_rate`; bytes
   17..49 `token_mint`; bytes 49..81 `token_escrow`; bytes 114..122 `tvl_ld`; bytes 122..154 `admin`; bytes 154..156
   `default_fee_bps`; byte 156 `paused`; byte 157 `pauser` option tag and byte 158 `unpauser` option tag (0 = none).
3. `getAccountInfo(<token_mint>, ...)`: bytes 0..4 mint-authority option tag (0 = none), 4..36 the authority, 36..44 the
   supply (u64 LE), 44 the decimals.
4. `getAccountInfo(<token_escrow>, ...)`: bytes 0..32 the mint, 32..64 the owner (the store), 64..72 the amount.
5. `getAccountInfo(<PeerConfig>, ...)` at `PDA(["Peer", store, eid big-endian], SNyKyi...)` for eid 30101, 30102, 30184
   and 30416: bytes 8..40 the peer address, then two option blobs (`send`, `send_and_call`), then the outbound and
   inbound rate-limiter option tags (0 = none), the fee option tag (0 = none) and the bump.
6. `getAccountInfo(SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf, ...)`: bytes 4..36 the ProgramData address; its account's
   byte 12 is the upgrade-authority option tag (0 = none).
7. The send checks: on Ethereum at block 26,740,000, `eth_call` `balanceOf(address)` with `stateDiff` overrides for slot
   5 to find the balance slot, then `quoteSend` and `send` from a test account with the balance (slot 5 override) and
   10^21 wei. ETH and PANGR: eid 30168, peer = the Solana store pubkey, amountLD as above. LKY: eid 30102, peer =
   `0x000000000000000000000000a133f5d34055afb840e28c94f748c4d7cdc896ea`, amountLD 818,642,953.794930; then on BNB
   Chain (latest block, same state-override method) the token `0xa133f5d34055afb840e28c94f748c4d7cdc896ea` sends to
   eid 30168, peer = the LKY Solana store, amountLD 817,005,667.887340.
8. On BNB Chain: `eth_call` `peers(30101)` and `peers(30168)` on `0xa133f5d34055afb840e28c94f748c4d7cdc896ea`.
9. `getAccountInfo(Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej, ...)`: owner
   `BPFLoaderUpgradeab1e11111111111111111111111`; bytes 4..36 the ProgramData address
   `Gch8WKuoRqbzCF7piHLEdVk4iAt5EnuoWkf2NwU9NhBg`; its account's byte 12 is the upgrade-authority option tag (1 = some),
   bytes 13..45 the authority `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL`.

agent: skylenet:01a2d5e2-622a-77ab-a89e-00083917df3d, DeepSeek
