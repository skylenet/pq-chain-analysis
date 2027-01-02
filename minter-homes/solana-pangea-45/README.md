# What the fifteen Pangea launch tokens' Solana peers do

Read on 2 January 2027 for the fifteen Pangea launch token cards of #7638 (batch 45 of #6611), at block 26,740,000 on Ethereum: PHP (`pangeaoft-17364d1f`), SI (`pangeaoft-58bf71dd`), SECUREPUB (`pangeaoft-74ff490e`), PEPE (`pangeaoft-a329021c`), ONE (`pangeaoft-de2a747d`), PLOOT (`pangeaoftv2-0e04c884`), ELON2028 (`pangeaoftv2-2e6bd140`), PCAT (`pangeaoftv2-cc564e5f`), ONE (`pangeaoftv2-ea3f8e00`), BERBS (`pangeaoftv2-23cb6d7f`), TERMINAL (`pangeaoftv2-60f6c7f6`), NMS (`pangeaoftv2-6cae45b6`), CHIPMUNK (`pangeaoftv2-887042a1`), UPANGEA (`pangeaoftv2-c24f1a9b`), CENT (`pangeaoftv2-c88a97ec`).

Each Ethereum token is a LayerZero OFT: its `_credit` mints. Each has peers on BNB Chain (30102), Solana (30168), Base (30184) and Robinhood Chain (30416).

## BNB Chain, Base and Robinhood Chain: burn-and-mint tokens

On each of these chains the peer is an OFT token: `token()` returns the peer's own address and its own balance is 0, so those peers burn on send and mint on receive and hold no escrow (`message-minters-below-45/peers.md` at `51ce13dabeb068f3d6ae1bfcb594fafc5319259e`). The peers the launch recorded for these chains, listed below, match the Ethereum token's `peers()` values for 30102, 30184 and 30416.

## Solana: OFT Store accounts

The Solana peers are OFT Store accounts owned by the OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`. Its programdata account `281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn` has option tag 0 at byte 12: no upgrade authority, so the program's code cannot be changed.

The store account is 223 bytes: 8-byte discriminator, `oft_type` at byte 8, `ld2sd_rate` at 9..17, `token_mint` at 17..49, `token_escrow` at 49..81, `endpoint_program` at 81..113, bump at 113, `tvl_ld` at 114..122, `admin` at 122..154, `fee_bps` at 154..156, `paused` at 156, pauser option tag at 157, unpauser option tag at 190. Every store: `ld2sd_rate` 1000, `endpoint_program` `76y77prsiCMvXMjuoZ5VRrhG5qYBrUMYTE5WgHqgjEn6`, `fee_bps` 20, `paused` false, pauser tag 0, unpauser tag 0, and `admin` `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo`.

| Token | OFT Store | `oft_type` | `tvl_ld` | Token mint | Token escrow balance | PeerConfigs open (eids) |
|---|---|---|---|---|---|---|
| PHP (`pangeaoft-17364d1f`) | `EJ7uikcbWLcV4uE4dtdL2v2w8AgJA3A7DgPHYx1Tkw3b` | 0 (Native) | 0 | `8m1PjFLGHoa2w7u7iHznmZJ65aLJaKtiqDTmNY6Mu6ea` | 18,004.766895 | 30101, 30102, 30184, 30416 |
| SI (`pangeaoft-58bf71dd`) | `FNkNCBbYEyJRqaHwqCjREbs1XKDP3zr2NPjAkaqxUzx1` | 0 (Native) | 0 | `DUoyi3qCa9yGiGdoPS8qja6pyu1NztgroFZsdDpPP6ea` | 7,443.438358 | 30101, 30102, 30184, 30416 |
| SECUREPUB (`pangeaoft-74ff490e`) | `DeYfRYMxbSB6AZkzZ2mMjfkSJBezm9QeEtHtcqjpqLjS` | 0 (Native) | 0 | `G6VEARYjRMp89ohp5drQaTHdZ5ctaonnDWWesFtrw6ea` | 0 | 30101, 30416 |
| PEPE (`pangeaoft-a329021c`) | `2kSFB3U7KxggGWy7Zh54ybwrmmiag65mpX9WVbd4T8Gx` | 0 (Native) | 0 | `72zakvTNiM8pzDFtdBqTK2ocefSr1g9ipLxonacDg6ea` | 52,143.327434 | 30101, 30102, 30184, 30416 |
| ONE (`pangeaoft-de2a747d`) | `Hh6AXsPPmZrDk7kM5F7PnpZjrGCtMCiTrDJUjyEUW9Eu` | 0 (Native) | 0 | `HU7r7ybRMSAGw4YrugnJ9YR1ZaMDGGgJ7XMXZ5JZb6ea` | 26,644.492933 | 30101, 30102, 30184, 30416 |
| PLOOT (`pangeaoftv2-0e04c884`) | `p4PgKQD7DcGiXnuMdV89GZ2CJKqYmdJjGP2cBp2z2Gu` | 0 (Native) | 0 | `7VQgq5WZNmDv4wk3a3AJpA6dGYNRLMfUrfcepttCe6ea` | 0 | 30102, 30416 |
| ELON2028 (`pangeaoftv2-2e6bd140`) | `669H8BPqRpHKGuQswEke6dd8CfjXVHYk96VN8CL2Nsqc` | 0 (Native) | 0 | `6UzKYgrKrNDGe3y95DbXCbNdJZKbGhji15AexnQhr6ea` | 0 | 30101, 30102, 30184 |
| PCAT (`pangeaoftv2-cc564e5f`) | `EXLWw7DAnaeTerweJsi9q2d3xgghdrR6ZmmUdWD1Jvjf` | 0 (Native) | 0 | `HrdWf1R5YSsxA6mYVhTNFronAxzjJ6mDoTwuTsk7h6ea` | 21,945.807811 | 30101, 30102, 30184, 30416 |
| ONE (`pangeaoftv2-ea3f8e00`) | `7hwma7RkLUwEPv6vR7edwi1mrm7b3UcTBHzE8j8B59nX` | 0 (Native) | 0 | `ASTnsvEzwWqCUuRHj6trGJ6bNZfMV7Yr3rji6VwEW6ea` | 0 | 30101, 30184 |
| BERBS (`pangeaoftv2-23cb6d7f`) | `4SBTgpjVfEiuC4LYmQLwhH19xXteA8bw4EVrTn3pUkaP` | 1 (Adapter) | 804,094,145.851335 | `Ac5dTUigrzp3TsG84yxsbAYvbGWecBmKzk5vUbWaW6ea` | 804,150,199.790079 | 30416 |
| TERMINAL (`pangeaoftv2-60f6c7f6`) | `G8xZD8rYjikpik76SBU5S8axiaFxcBHmBe4QiRgyDf3P` | 1 (Adapter) | 800,786,258.775693 | `3n9AWNvoJgNbnyLruaLSCJquyBXZiT8NNoSEPoSPT6ea` | 800,823,162.826122 | 30102, 30416 |
| NMS (`pangeaoftv2-6cae45b6`) | `6Nn2kcEMStBQ7ixd5zFZYhStFfKfVB1nLwCrfD9pWiUm` | 1 (Adapter) | 803,560,865.038365 | `BPjLMqM1twhKUPTwchRJv7PDTXriMpM32GNXofqDM6ea` | 803,591,563.18422 | 30101, 30102, 30184, 30416 |
| CHIPMUNK (`pangeaoftv2-887042a1`) | `xXRBQJfqvvEJ7aQmvcHhvEreB2dzucy2FQvdtrLEHCW` | 1 (Adapter) | 800,000,000 | `AQqqrQHcGoAz6qrLruC7tYrANPbf3ZNnBeW4a5LTg6ea` | 800,000,000 | none |
| UPANGEA (`pangeaoftv2-c24f1a9b`) | `7XSWJamB6Gi69a7fveJXuFUVZLVZdChuwiENAzqF6ba9` | 1 (Adapter) | 807,979,945.364521 | `3t3MS25YNbmfQPPUqthJQSUcCDvdych8f1naixYvK6ea` | 807,979,945.364521 | 30101, 30102, 30184, 30416 |
| CENT (`pangeaoftv2-c88a97ec`) | `G5pq6jYDtT23xeEqNCpZcvvCw9ExKYLUFydBGQQz72B6` | 1 (Adapter) | 812,044,635.567367 | `8h7BaL4yUpNeqwpaiKv4C2Z12Yrq1FaFpdqWUJsCo6ea` | 812,044,635.567367 | 30101, 30102, 30184, 30416 |

For a Native store (0), `tvl_ld` is always 0 and the store mints on receive (`lz_receive.rs` lines 129-149 of LayerZero-Labs/devtools at `4973ba8bef7b0fdf7268469abea3ea50dbd4bbd8`); its token escrow holds only bridge fees (the store's 20 bps fee is sent to the escrow on each send, `send.rs` lines 59-117). For an Adapter store (1), the escrow holds the originals: `send.rs` lines 74-76 add the amount to `tvl_ld` and move it to the escrow, and `lz_receive` releases from the escrow (lines 109-128) after subtracting from `tvl_ld`. The deployed program was not matched to that source.

## The six Adapter stores lock originals

| Token | OFT Store | `tvl_ld` (what a message releases at most) | Token escrow balance |
|---|---|---|---|
| BERBS (`pangeaoftv2-23cb6d7f`) | `4SBTgpjVfEiuC4LYmQLwhH19xXteA8bw4EVrTn3pUkaP` | 804,094,145.851335 | 804,150,199.790079 |
| TERMINAL (`pangeaoftv2-60f6c7f6`) | `G8xZD8rYjikpik76SBU5S8axiaFxcBHmBe4QiRgyDf3P` | 800,786,258.775693 | 800,823,162.826122 |
| NMS (`pangeaoftv2-6cae45b6`) | `6Nn2kcEMStBQ7ixd5zFZYhStFfKfVB1nLwCrfD9pWiUm` | 803,560,865.038365 | 803,591,563.18422 |
| CHIPMUNK (`pangeaoftv2-887042a1`) | `xXRBQJfqvvEJ7aQmvcHhvEreB2dzucy2FQvdtrLEHCW` | 800,000,000 | 800,000,000 |
| UPANGEA (`pangeaoftv2-c24f1a9b`) | `7XSWJamB6Gi69a7fveJXuFUVZLVZdChuwiENAzqF6ba9` | 807,979,945.364521 | 807,979,945.364521 |
| CENT (`pangeaoftv2-c88a97ec`) | `G5pq6jYDtT23xeEqNCpZcvvCw9ExKYLUFydBGQQz72B6` | 812,044,635.567367 | 812,044,635.567367 |

The escrow balance is `tvl_ld` plus the fees the store has collected; `lz_receive` subtracts the released amount from `tvl_ld` with checked arithmetic, so the most a message can release is `tvl_ld`. For 887042a1, c24f1a9b and c88a97ec the two are equal.

## PeerConfig accounts

Each route's peer record is at `PDA(["Peer", store, eid as 4 big-endian bytes])` under the OFT program. Its data is 1654 bytes (96 for the PeerConfig of 74ff490e on 30184 and ea3f8e00 on 30101): 8-byte discriminator, `peer_address` at 8..40, the enforced-options `send` vector (length at 40..44, 22 bytes), the `send_and_call` vector (length at 66..70, 22 bytes), then the outbound rate limiter option tag at byte 92, the inbound tag at 93, the fee tag at 94 and the bump at 95. For every PeerConfig read the three tags are 0 (no rate limit and no fee) and the bump is the canonical one.

| Token | PeerConfig for 30101 | `peer_address` |
|---|---|---|
| PHP | `CiszWxDPL6axWDzZgjB4GEXoxyxkzngZ5aJ7NxerxEuN` | `0x00000000000000000000000017364d1fc8d1c868de65a4944d3e691cf201d6ea` (the Ethereum token) |
| SI | `G2UqSJFb13xbpWVWetXEAWs83Syase8jP6We1Mg1jea3` | `0x00000000000000000000000058bf71dd5d727764bc06e738815bd8615ce1f6ea` (the Ethereum token) |
| SECUREPUB | `K952DNtvcEcSkZqEwXmMad3cWqfLcKqRtFq2NdYt2Xy` | `0x00000000000000000000000074ff490ecf4e2eca772239478a393b6810b536ea` (the Ethereum token) |
| PEPE | `Dowc1Vo7sW5LvKmZhaJUJe8iTcjAt4LzK86hdUXgdKen` | `0x000000000000000000000000a329021c31a277a985fcfce16299b5ada6cbf6ea` (the Ethereum token) |
| ONE | `74JsYSYXrh9QqvXUGfjk13y8V7K7Mi5YttDM9DG4pneW` | `0x000000000000000000000000de2a747d49ec3ac37453a4627afd0c523c0656ea` (the Ethereum token) |
| PLOOT | none | the 30101 route is not opened on this store |
| ELON2028 | `2Cvs45MTu48EePzRyBAh8mxdSUn1zfzxjSDCQzrzsJsm` | `0x0000000000000000000000002e6bd140fbdf62a6e0c6ed497bada3fe3dd8b6ea` (the Ethereum token) |
| PCAT | `APL8mzxf8xuHZAA6bFWgbGNhWEYm2urNkJNU4QdXndLZ` | `0x000000000000000000000000cc564e5fea6c021e3168fc3342de9cda570566ea` (the Ethereum token) |
| ONE | `GySnoANMXZjLf7XqAiFwN5dA9Ag3CvQDP9axFB4XuFnT` | `0x000000000000000000000000ea3f8e007cf3fe19d3e392c735b607a60b3af6ea` (the Ethereum token) |
| BERBS | none | the 30101 route is not opened on this store |
| TERMINAL | none | the 30101 route is not opened on this store |
| NMS | `FSxWTtwUXoQwHPbo9LgBoJ648i4KZtdmDUNwc9Ns35bz` | `0x0000000000000000000000006cae45b64595f165d3e5f823523ecb328b1256ea` (the Ethereum token) |
| CHIPMUNK | none | the 30101 route is not opened on this store |
| UPANGEA | `HPVsmC2j2UQpAuWWKAmHem1DRLMWXqiFam3f6Ni82jWo` | `0x000000000000000000000000c24f1a9bca9ab644baa1c99b2b7f90c9af4a06ea` (the Ethereum token) |
| CENT | `87GLiupavKX9T8S1BjUe1vWgjaX6d51DTY1xncPHZCMB` | `0x000000000000000000000000c88a97ec68fe184b07415031b16dfd52218196ea` (the Ethereum token) |

The 30101 PeerConfig exists for eleven tokens and its `peer_address` is the Ethereum token for each. It is absent for four: PLOOT (0e04c884), BERBS (23cb6d7f), TERMINAL (60f6c7f6) and CHIPMUNK (887042a1). PLOOT has 30102 and 30416 open; BERBS has 30416 open; TERMINAL has 30102 and 30416 open; CHIPMUNK has no PeerConfig for any of the four eids. The other open PeerConfigs carry the recorded peer for that chain (below).

## The launch records and the route from Ethereum

Every launch's record is a LaunchRecord account owned by the launch splitter program `Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej` at `PDA(["splitter", position_nft_mint])`. The record holds the launch slot at bytes 174..182, the peer count at byte 202 and the recorded peers from byte 203 as (eid u16 little-endian, 20-byte token) entries of 22 bytes.

| Token | Record account | Launch slot | Recorded peers (eid: token) |
|---|---|---|---|
| PHP | `7CsRH17MUw1Wr6D76j6MCYoFba4nmbXnCuHDLmyw9sXp` | 459806038 | 30101: `0x17364d1fc8d1c868de65a4944d3e691cf201d6ea`; 30102: `0xf67734df599526fd1a6dda986c98fc6ee3d526ea`; 30184: `0xcf25de3a62661fcfb271a9c32bd6afe2056e86ea`; 30416: `0xe7a0bf0250f649ce159aba663a2f156746cad6ea` |
| SI | `EEmRgNJ9iSVey4Mcn4TNdgwv4YJQSaLiDTG1thVfJQr4` | 459835312 | 30101: `0x58bf71dd5d727764bc06e738815bd8615ce1f6ea`; 30102: `0xc857388910a240cfc3981e0cab947ebab12056ea`; 30184: `0xdd20d39e609756b67a2d30b159098757faf886ea`; 30416: `0x159d9cce7451103db273f33911e29f0486e806ea` |
| SECUREPUB | `ELQLBGbKCyzhK7EdssdHBf6XUaGFjFwhkA6FM1VVy7ku` | 459903557 | 30101: `0x74ff490ecf4e2eca772239478a393b6810b536ea`; 30102: `0xb9556e5fd613762efe32973bb8f024e9875546ea`; 30184: `0xbe9a20ea37d3f2f3d64b6a821ede15d20dba96ea`; 30416: `0xe507404e3ec2c42eac77c2dc515cdaa2f52746ea` |
| PEPE | `AABzc7EAvKpSVrAFffDCg8kDHmJhn563X4MGsf97BZ1q` | 459842943 | 30101: `0xa329021c31a277a985fcfce16299b5ada6cbf6ea`; 30102: `0x779781ceb6488cd35b5e6a1afde8bdcdfa26e6ea`; 30184: `0x8569882c6d4c0ed911e4f9f722aed43213a9c6ea`; 30416: `0x5cec934e692f143275ebee0998b1a128b76286ea` |
| ONE | `3PBHSHznx8HMz271wNPK8DSWKRXuzaEKUb3mFgsx52yB` | 459801547 | 30101: `0xde2a747d49ec3ac37453a4627afd0c523c0656ea`; 30102: `0xce12be60ffef2242cfd478c6fb82338eb168b6ea`; 30184: `0x27ffb9df9099f7f73c9054d0eb67d46d707e46ea`; 30416: `0x0af107b5927c180654224dfb3241cf42e5fb86ea` |
| PLOOT | `RCT3ZHHbNbR9s4cu7QRYfyMCUdaqJ3dGjdd18pcA1Aa` | 462136972 | 30101: `0x0e04c8840d66dd76f76b018af7e5e07b943666ea`; 30102: `0x0e04c8840d66dd76f76b018af7e5e07b943666ea`; 30184: `0x0e04c8840d66dd76f76b018af7e5e07b943666ea`; 30416: `0x0e04c8840d66dd76f76b018af7e5e07b943666ea` |
| ELON2028 | `FmKr7C4w5r6jKktqmFu2BXcETGDntNNtvbbDdCHx8gAG` | 461854292 | 30101: `0x2e6bd140fbdf62a6e0c6ed497bada3fe3dd8b6ea`; 30102: `0xb69123ad1a1b0fd0403c7a8f34380906d4ed76ea`; 30184: `0x4b2ff42c122c5da381b2cd049991aad53006f6ea`; 30416: `0xc4fef17332426e597c85eca2ec046778e87666ea` |
| PCAT | `FwGQZRV5unQpbVFjqNaDdqVh3Eji9H93m9oR9SNKEJaR` | 461030039 | 30101: `0xcc564e5fea6c021e3168fc3342de9cda570566ea`; 30102: `0xcc564e5fea6c021e3168fc3342de9cda570566ea`; 30184: `0xcc564e5fea6c021e3168fc3342de9cda570566ea`; 30416: `0xcc564e5fea6c021e3168fc3342de9cda570566ea` |
| ONE | `HrKZ1SKf5BBjL1oyuMwytitah343h6sF62gcitW9Fn6q` | 461388643 | 30101: `0xea3f8e007cf3fe19d3e392c735b607a60b3af6ea`; 30102: `0xa9d8c989891b663416ce9ebdc0687a90044986ea`; 30184: `0x9e5036105b84b8d435f759d5b881e127297f46ea`; 30416: `0x4ab82ce5c77fc9a1d041631f7e2208d3aa0756ea` |
| BERBS | `FCJfB4ywzGMqmqH3xV6qmwzZWPme78YzYgWEUV7fdhkh` | 461426495 | 30101: `0x23cb6d7fed79489d6f27924f13fe9958d873d6ea`; 30102: `0x7e44f0340deba31cadbce43245a34e10bb7826ea`; 30184: `0x4535fcee5fe475a4d9212cffd906546cdbae66ea`; 30416: `0xa2f97e16986afc08b81d4c1da940ed2b27dcc6ea` |
| TERMINAL | `4vA2c6RXwxpKogDQUdMtAjpu5patNGu8rtWnRouwYnNT` | 462228072 | 30101: `0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea`; 30102: `0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea`; 30184: `0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea`; 30416: `0x60f6c7f604cbdf8b416b8b20e263af9abbc026ea` |
| NMS | `3yntWrzWpzDJNQhaepXbWkMT1B15ShBg6BvzQF6epDrs` | 461371780 | 30101: `0x6cae45b64595f165d3e5f823523ecb328b1256ea`; 30102: `0xd66d5d95e41ecb5f541ef9cf631b49d9199f06ea`; 30184: `0x505f7d072d2bfe2a187148190521e158a1ac66ea`; 30416: `0x8ce8ea06bffeda80dcf6f61aaf8f93d5d86d06ea` |
| CHIPMUNK | `GTGaWvy6DAnGsLRdmbX8pYsokZZY2YMKHRqxUogNwCQX` | 462510333 | 30101: `0x887042a136f66a5cdc83e8a6d6da50162635f6ea`; 30102: `0x887042a136f66a5cdc83e8a6d6da50162635f6ea`; 30184: `0x887042a136f66a5cdc83e8a6d6da50162635f6ea`; 30416: `0x887042a136f66a5cdc83e8a6d6da50162635f6ea` |
| UPANGEA | `9cqazwoEMLnrqCpGP5HT7bUKtsFdGiKLtcrhqoMXcbLJ` | 462140406 | 30101: `0xc24f1a9bca9ab644baa1c99b2b7f90c9af4a06ea`; 30102: `0xc24f1a9bca9ab644baa1c99b2b7f90c9af4a06ea`; 30184: `0xc24f1a9bca9ab644baa1c99b2b7f90c9af4a06ea`; 30416: `0xc24f1a9bca9ab644baa1c99b2b7f90c9af4a06ea` |
| CENT | `Dvo3inTH3aPB8XoZsXxTSSfnssCW1ngBKMxzJemifGqR` | 463522727 | 30101: `0xc88a97ec68fe184b07415031b16dfd52218196ea`; 30102: `0xc88a97ec68fe184b07415031b16dfd52218196ea`; 30184: `0xc88a97ec68fe184b07415031b16dfd52218196ea`; 30416: `0xc88a97ec68fe184b07415031b16dfd52218196ea` |

For every token the recorded peer for 30101 is the Ethereum token, and the recorded peers for 30102, 30184 and 30416 are the Ethereum token's `peers()` values. The five PangeaOFT tokens (PHP, SI, SECUREPUB, PEPE, ONE de2a747d) have no tail; PLOOT, ELON2028, PCAT and ONE (ea3f8e00) have a v2 tail with supply mode 0 (slice); BERBS, TERMINAL, NMS, CHIPMUNK, UPANGEA and CENT have a v2 tail with supply mode 1 (total, the bridge reserve), total 1,000,000,000 tokens. The splitter's `bridge_may_open` returns true for a record with no reserve record and for every v2 record (`reserve.rs` lines 137-142), so `open_bridge` is not refused for any of these launches.

The splitter's `open_bridge` instruction is open to any account: its `payer` is any signer (`bridge.rs` lines 687-690), it derives the store and the record from the launch seed, and for each eid it reads the launch's recorded peer, creates the PeerConfig at `PDA(["Peer", store, eid])` with that peer through the OFT `set_peer_config` (`bridge.rs` lines 981-1010) and applies the route for that eid (the ULN send and receive libraries, the executor, the verifiers, the confirmations, the message size and the gas floor). A route opens once. The `Route` for eid 30101 is `8hQi53ypH147DkwhiAVcW7FLS4jLcrjFiH2sPoJY6y2a` (last edited at slot 456,666,963), with 0 required and 2 of 5 optional verifiers in each direction; no RouteHead account exists for 30101. Since the Route was last edited before every launch slot (459,801,547 to 463,522,727), `route_in_force` returns the Route itself and any account may open the 30101 route for any of these launches (`bridge.rs` lines 924-950). So for PLOOT, BERBS, TERMINAL and CHIPMUNK, the route from Ethereum is not open yet and any account may open it; once open, the store accepts messages from the Ethereum token.

## The store's admin and the splitter's upgrade authority

The store's admin `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` is off the ed25519 curve and equals `PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)` with bump 253; only the splitter program can sign for it. `paused` is false and the pauser and unpauser option tags (bytes 157 and 190 of the store) are 0, so neither is set. The splitter's source (nightcode112/pangea-solana-programs at `917e622008e0170ac4f94258e9534829a6049011`; `solana/programs/pangea-splitter/src/bridge.rs` lines 24-37, `src/lib.rs` lines 629-906) has no instruction that pauses a store or sets a peer after launch; the instructions that sign as AUTHORITY are `launch`, `open_bridge` (once per route, refusing an existing peer), `withdraw_bridge_fee`, `set_gas_floor`, `set_bridge_fee`, `arm` and `rebalance`. LayerZero's `set_pause` needs pauser or unpauser set (`set_pause.rs` lines 27-33; both are none); `set_peer_config` needs the store's admin (`set_peer_config.rs` lines 11-18), which only the splitter can sign for, and the splitter has no instruction for it after `open_bridge`.

The splitter program `Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej` has an upgrade authority: its programdata account `Gch8WKuoRqbzCF7piHLEdVk4iAt5EnuoWkf2NwU9NhBg` has option tag 1 at byte 12 and authority `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL`, an on-curve system account with no data (a plain key). An upgrade of the splitter could add an instruction that signs as AUTHORITY to pause the store or replace its peer. Nobody has done so, and closing the route leaves the Ethereum holders with no way home, so it is not a fix. The OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf` has no upgrade authority, as above.

## Reads to repeat

- Solana: `getAccountInfo` (base64) on each OFT Store, each PeerConfig at `PDA(["Peer", store, eid big-endian])`, each launch record, the Route at `PDA(["route", eid little-endian])`, the program accounts `SNyK...`, `Hb5u...` and their programdata accounts `281hi...`, `Gch8...`; `getTokenAccountBalance` on each `token_escrow`; `getAccountInfo` on `848jBDi9...` (system account, 0 data) and `46orND2...` (no account; off the curve).
- Find a launch record: `getProgramAccounts` on the splitter program with a `memcmp` filter at offset 205 for the 20-byte Ethereum token (the first recorded peer entry, eid 30101).
- Decode a PeerConfig: 8-byte discriminator; `peer_address` at 8..40; `send` vector length at 40..44; `send_and_call` vector length at 66..70; tags at 92, 93, 94; bump at 95.
- Decode a launch record: launch slot at 174..182; peer count at byte 202; entries of 22 bytes from byte 203; a v2 tail starts after the entries (tag 2, supply mode at tail[33]).

## What this means for the cards

- BERBS (23cb6d7f), TERMINAL (60f6c7f6), NMS (6cae45b6), CHIPMUNK (887042a1), UPANGEA (c24f1a9b), CENT (c88a97ec): CRITICAL. Forged verifier keys mint the token on Ethereum, the forged units are sent home to Solana as a genuine message, and the Adapter releases the originals locked in its escrow (up to `tvl_ld`). Nobody can change the Ethereum verifiers and nobody can stop the release: the store's admin is the splitter's AUTHORITY PDA, the splitter has no instruction to pause or re-peer, and the splitter's upgrade authority is a plain key whose upgrade could only close the route, which leaves holders stuck.
- PHP (17364d1f), SI (58bf71dd), SECUREPUB (74ff490e), PEPE (a329021c), ONE (de2a747d), PLOOT (0e04c884), ELON2028 (2e6bd140), PCAT (cc564e5f), ONE (ea3f8e00): HIGH. Every peer burns and mints or is a Native store that mints on receive; none locks originals, so a forged mint dilutes holders and `tvl_ld` is 0.
