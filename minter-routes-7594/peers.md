# Peers on other chains of the nineteen minters of #7594

Read on 2 January 2027 for the nineteen Pangea launch tokens of #7576 (batch 39 of #6611). The Ethereum state is at block 26,740,000; the peer chains are at their own state of that day.

## The Pangea launch tokens: Solana peers (eid 30168)

Each Solana peer is an OFT store account owned by the OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`. Its `PeerConfig` for eid 30101 (derived under that program with seeds `["Peer", store, 30101 big-endian]`) names the Ethereum token as `peer_address` where one exists, with no inbound or outbound rate limit. The admin of every store is `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo`, the launch splitter's AUTHORITY PDA (`PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)`, bump 253), not a plain key; no pauser or unpauser is set and none is paused. The splitter's source has no instruction that pauses a store or sets a peer after launch; the OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf` has no upgrade authority; the splitter program's upgrade authority `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL` is a plain key, so an upgrade could add an instruction that signs as AUTHORITY to pause or re-peer a store (corrected reading, #7568; `minter-homes/pangea-splitter-admin/README.md` in this fork).

| Token | Store | Type | `tvl_ld` (raw) | `tvl_ld` | Escrow | Escrow balance | Mint | PeerConfig 30101 |
|---|---|---|---|---|---|---|---|---|
| PINU (pangeaoft-16a02dc9-dvn-mint) | `6omv97fpGhxE6AdSxRHkDKhAkHntu3n4EMT1JAtfh9dp` | Native | 0 | 0.000000 | `7tdywAC85Q2kPoq22ByPQBCbdxyxqisKJx8KadYPdAMF` | 0 | `GV96W2REC9UQZeNnjvzTNBkQn7XHZcWfxLvjbxd7B6ea` | names the Ethereum token |
| CRYPTOBROS (pangeaoft-1fdd264f-dvn-mint) | `5LSLEBVorXF6vvuC2HMibKZ5AXfnTjLHXS43AUFqFU5A` | Native | 0 | 0.000000 | `A3RXdn1XmNCCbU8Husw4HMMDUxL9dTQbweqoF2RnEBSZ` | 0 | `H4nQ8MdL13hm2xGmL3Xcqt3djVmKfZesrCEsCm7Dx6ea` | names the Ethereum token |
| KIMCHI (pangeaoft-2719a0c3-dvn-mint) | `C7PHn2v525J8V8HQzrd6VcVnGuiHMEo1szob4YhUXD5F` | Native | 0 | 0.000000 | `5medxK6ZKQ8Tr6XphNZssaXiXmnzXqnc9FgrqnuqcVVZ` | 29390.144849 | `2gznYCHrGFZcZG9nHSBNK7ytbCJdxWgwi1hbqwhxR6ea` | names the Ethereum token |
| CI (pangeaoft-2ac3c41b-dvn-mint) | `FxiCpSGXT4eY4497Y9rug8hhdqd46VBT9U9AQktCX5V` | Native | 0 | 0.000000 | `sG486E6NKsgsY5JmbV5aoLabe6jc1SgaZAQSnyzYBYR` | 8252.673159 | `4CBUDG5zcTfhwduUw4iY7xUKjZvrUvgqSitu7TGav6ea` | names the Ethereum token |
| WORTH (pangeaoft-4bbc4044-dvn-mint) | `9J7U2DLGFfEbfHjjzwaLwDF16peVCZHNDvwDgDncnMcY` | Native | 0 | 0.000000 | `DRtXgjAUcBq1wgn5FjDaKZjBj7CW8tUEVA9F3qjEEXAN` | 26587.669752 | `EopTSJWdjRXshRCUktM5ZUncwrNzXRFRZHBET9Hic6ea` | names the Ethereum token |
| MERCURY (pangeaoft-51367eba-dvn-mint) | `GAK29RALyf49MT8fFSbemxXvf3VjS6PDawpwWCiW2Q5L` | Native | 0 | 0.000000 | `FqFpG21XcAR4p9aDF6B5UaHEoAa7M7PgasRUoHys9mEK` | 768.617927 | `4t1nkj8KDBtQTbgFGAeGkFyjStByxWuTTdCwHqJWC6ea` | names the Ethereum token |
| 0XFEARTH (pangeaoft-7650d706-dvn-mint) | `98do5mih1SPfPRmAwX3em7YynBDu7eHrpcoafD34c9BH` | Native | 0 | 0.000000 | `CqkW2Kd4SnCMcuWKPjhDmP6kYfZGynpL2VrDqv36HL7a` | 30090.87177 | `Aogd6FrH8GHr1UMftpA5PBtaix7kzFToR6jo9viBD6ea` | none for 30101 |
| PCHAN (pangeaoft-9d0fec51-dvn-mint) | `bHUpd1qyys8yTCAHvGqsivshZYTCaPArA1jYiypzvZx` | Native | 0 | 0.000000 | `C1Yvh5HwDwQ7MNANh1dUUZeAFcbjJb4vk8tMQWidvx2Y` | 10747.116701 | `5DgXhUL3jAFWvTfzhhgf9ebcuPKpBWENraFnMr9m86ea` | names the Ethereum token |
| PANSEXUAL (pangeaoft-bfc82b75-dvn-mint) | `4cJUcFFCus9AUoZhh3CctAUGDvpDY5WULxW2EVUHDCwV` | Native | 0 | 0.000000 | `2BFUDiZTt3GuQMGzAz95P1JrX6z9nhT8fcKEgPyjujtm` | 0 | `6CrGywcB81tCCzEYmh7ghKqotqGojvnnSQQTjYiao6ea` | none for 30101 |
| PANGEASTR (pangeaoft-e3c5ceda-dvn-mint) | `1gferYgaX1EnFi15ieCrosdd4tif2MTk4GRC5xFCetc` | Native | 0 | 0.000000 | `FGxqd4kdtb3mmWrqvKgtBgFbLGAFuyp3p5Y4aSXcvcyn` | 25461.48123 | `FXDrFpwTLYPSWGPZoS2bKAHjzpr8nXaZGvV1nBcE76ea` | names the Ethereum token |
| SKELLY (pangeaoftv2-070969a4-dvn-mint) | `AY4SQPXAE3ccmjfFPtSk1aajn6aqimJpL2py9WoczpuZ` | Adapter | 802945006589635000 | 802,945,006.589635 | `88WdEXafps3NB3o6WMWqXprRruu5KbTfS81a2jMoaEra` | 802976274.952494 | `BE9pZ7vQwZjjHQYPBYV17gbkKDAJNQHQahiceE9YV6ea` | names the Ethereum token |
| MARVIN (pangeaoftv2-087554b8-dvn-mint) | `Hetktg3gNzNNMgxpeyTeV3iv6ZeBphCURXLEEwcuinN3` | Native | 0 | 0.000000 | `8oFjhPNwVzHVzaqFWZBpUoLBahaDbBf5Jhe1VQPDTmJS` | 0 | `7mffZqQ8NtQZ6uahBfuJPrn44xNHc9AmiCPZqFJhc6ea` | names the Ethereum token |
| NMS (pangeaoftv2-5e6f124e-dvn-mint) | `BprEW1Q1gD1FHNW9CHYR7xEHaBbhSeVnZf3s3mVx8dRs` | Native | 0 | 0.000000 | `2fnLY2G5LxvJq7kpeczzrAD5Tm6fC3Bhmavj1GKkjrET` | 11165.74973 | `HKXrg9PXDf1Ar4xmyWvcTiXRnhbevyuKCzw5JgZqU6ea` | names the Ethereum token |
| SHITCOIN (pangeaoftv2-780c9d9a-dvn-mint) | `v34YNCWuitxXNHA5W3dnxKypsuarKPUtaaYAbNmxZJr` | Native | 0 | 0.000000 | `ExgH2bWNsrTo6DHZgz7zbc6qjohp2vQPhWCdBxbkfpAV` | 0 | `7MvfW3afeijA3DQCSNijz7NgPPzdxe5ACU15rtZNd6ea` | names the Ethereum token |
| PANGR (pangeaoftv2-e4098100-dvn-mint) | `136yEybp7kPs7rmpFVbaPUaC1QRtqSs49113KScLodPa` | Adapter | 802904580644913000 | 802,904,580.644913 | `JBhfKEfErfC2xciCNQWZ1VNp9GMkVTkkyHMvuTs5UFQ7` | 802908194.961996 | `FSDJtfDdfkLPZ8rpkVTcAaBhhKaDkmxgRDnCxhuZt6ea` | names the Ethereum token |
| ELON2028 (pangeaoftv2-ee744f84-dvn-mint) | `H4vYcbLEQcBQoj7XNXpoVWQ2Q1AUjpKbf22iTo8zsREa` | Native | 0 | 0.000000 | `5HdjNWPmHcpSryz9GFPVb9nHn8Gd27F5RTLPDSAJ7BUS` | 19999.999997 | `2UvNymWonKuh9qB5FfJ2zN3zxfJCUeSA3Ej4Xy3Aa6ea` | names the Ethereum token |
| CZ (pangeaoftv2-fb7075ec-dvn-mint) | `DhajdS9ns6TWjSqXqeSLxB73fWfZ4dhuGBzK4wMRVAsV` | Native | 0 | 0.000000 | `6STb89CuDPZaotojWjrXDwMLgdhCb7cg3KN66rYYRofS` | 10577.585743 | `5zPunw7suCKQnehn38pwsoctPmzkYJdm7R1PLGGjr6ea` | names the Ethereum token |
| SCRAT (pangeaoftv2-ff154ebc-dvn-mint) | `CtpzQ2uL5vCnivveHYt8qMiiY7FDSSM962ngWs2NP83X` | Native | 0 | 0.000000 | `E8KappPFD1LhH6moRBv1JvAoWyckE9G1QBdwmDxj42Cc` | 26937.105036 | `DKDJQpPzfhXXgqos3ZmeKsXThM44Dp6UgFTQzp8Gk6ea` | names the Ethereum token |
| GTAR (pangeaoftv3-86780db6-dvn-mint) | `3wr8ufwkfWiQwutBzrNzSmpQooWBXfCQm7seyahZ5D3k` | Native | 0 | 0.000000 | `4ddDLCCK5od15YfeE3GRXBTSFpAgCrsoWbLKeX6Dzfi4` | 19415.884353612 | `6gv2dhuNd6VeSdHLS21ZbcH8UzP4FoLwHkAN9T2mE6ea` | names the Ethereum token |

A Native store (`oft_type` 0) mints on receive and its escrow holds only fees. An Adapter store (`oft_type` 1) unlocks originals from its escrow on receive and decrements `tvl_ld`; an unlock is bounded by `tvl_ld`.

Seventeen stores are Native: none locks originals. Two stores are Adapter and lock originals: pangeaoftv2-070969a4 (802,945,006.589635, escrow 802,976,274.952494) and pangeaoftv2-e4098100 (802,904,580.644913, escrow 802,908,194.961996). A genuine return message from the Ethereum token unlocks from their escrow, and neither has an inbound rate limit. Two Native stores (pangeaoft-7650d706, pangeaoft-bfc82b75) have no PeerConfig for eid 30101; no message from Ethereum is accepted there.

## The Pangea launch tokens: EVM peers (eid 30102, 30184, 30416)

On BNB Chain, Base and Robinhood Chain, `token()` on every peer is the peer itself, so each is the OFT token and burns on send and mints on receive. `balanceOf(peer)` is 0 for the eighteen tokens built by the v1 and v2 factories. For the v3 token pangeaoftv3-86780db6 the peer is the token itself on all three chains and its own address holds a plain token balance (not an escrow): the receive path mints to the recipient and does not pay out that balance.

| Token | BNB Chain peer (balance) | Base peer (balance) | Robinhood Chain peer (balance) |
|---|---|---|---|
| PINU (pangeaoft-16a02dc9-dvn-mint) | `0x6a350101b15b52746b64bd179e6be5da76ded6ea` (0) | `0x5616ebc95056972b35e08f6d6afe9274b1cb56ea` (0) | `0x7715c51bf3c0441677858219006196b8d86756ea` (0) |
| CRYPTOBROS (pangeaoft-1fdd264f-dvn-mint) | `0x1be3f5ac4ae5dc2b0e5d8830e9b6b281cde346ea` (0) | `0xafc8d069cbe3717701fbd8018685f4656552b6ea` (0) | `0xbec894d668b9208d299c76ba7b7bebf6ab74c6ea` (0) |
| KIMCHI (pangeaoft-2719a0c3-dvn-mint) | `0x5fbf01932bcfb0c06614361f846b6fa854f416ea` (0) | `0x53a9e3c2f4964bb2c25069552926d5e600b8b6ea` (0) | `0xe7716956a19d646c82ad30cea4ab3dfdc96cb6ea` (0) |
| CI (pangeaoft-2ac3c41b-dvn-mint) | `0xee09140a8502e389b55eaad2ee9120121a4666ea` (0) | `0xc960049db5537889bb7e4883a8da507aca6ce6ea` (0) | `0xa7934cf731763b4926f95e00983eca2a413f16ea` (0) |
| WORTH (pangeaoft-4bbc4044-dvn-mint) | `0x5c06a3ec6391b377552b35df5962f6e386a306ea` (0) | `0x6cc810ef59f2c2c03d8ebdb938d62799fbb756ea` (0) | `0xe4e2bae24d5bbedb5905c824cef68724f9baa6ea` (0) |
| MERCURY (pangeaoft-51367eba-dvn-mint) | `0xb6579aa3544c6bc94ff623c70ac5177dcaebb6ea` (0) | `0x3e1882c491c2307a613245b18f84c96034f856ea` (0) | `0xb02b01794746602562b96b9c1f156216d0c0d6ea` (0) |
| 0XFEARTH (pangeaoft-7650d706-dvn-mint) | `0x48257f165cbc7f7e2f7849169d05120c0f6246ea` (0) | `0xcd472c07b7be7ff64ee9272a374645b6646396ea` (0) | `0xa6b8eb2dd297baded19ee7340f90b9e1150bd6ea` (0) |
| PCHAN (pangeaoft-9d0fec51-dvn-mint) | `0x7e91791007c9f552c79dc4148bb96629b0cf86ea` (0) | `0xebad67f03a96766aaa139c7ea2666ea4a9aaa6ea` (0) | `0x5af5d7e16f0f69956e01095a2289fadfc0b446ea` (0) |
| PANSEXUAL (pangeaoft-bfc82b75-dvn-mint) | `0x247ad9b22581e37f19b7da3147a370f8b4cfb6ea` (0) | `0x7c3f32ae5ea5337c8ddcb553428ecac8a56bb6ea` (0) | `0x4e26058f5691f684717d08c87ef843ba6172e6ea` (0) |
| PANGEASTR (pangeaoft-e3c5ceda-dvn-mint) | `0x2c7722eb18cfa1a2cf1fa4845a26e10cddd2d6ea` (0) | `0xfa467e6668f034e00ac83c3dc0a1083208aee6ea` (0) | `0x0b7f839f4030dea5f629211c89cf8fe260d756ea` (0) |
| SKELLY (pangeaoftv2-070969a4-dvn-mint) | `0x62f95a716044b8d70e67bc95bbe6dcad0564e6ea` (0) | `0xb07dcf8d791485017d364870e479a99b7fa0a6ea` (0) | `0xb6ac5ccf013bd774838a38e6da5b203e3842f6ea` (0) |
| MARVIN (pangeaoftv2-087554b8-dvn-mint) | `0xb1ed50bc2da75ad9ea2bf9a4d74186caddedf6ea` (0) | `0x3cd141948b614448a5c63f04c8725c951a91c6ea` (0) | `0xc2ec88a824de115506cc13b7132e58b9c90fc6ea` (0) |
| NMS (pangeaoftv2-5e6f124e-dvn-mint) | `0x60120468057429e7a6e9dd7643540287b388a6ea` (0) | `0xd1bcb3963b5073fa94ab2cea1e9d2bf3981706ea` (0) | `0xca283f878322c6b8f1b6949f2e0b5615e27496ea` (0) |
| SHITCOIN (pangeaoftv2-780c9d9a-dvn-mint) | `0xb88ee988df4dffba66a5b00c20728724fb3f16ea` (0) | `0x86322e58d547678b1a37e049ddd18122ff10b6ea` (0) | `0xf8e372109fc8bbb7027a3acd66017170732e56ea` (0) |
| PANGR (pangeaoftv2-e4098100-dvn-mint) | `0x341dc8c52a0c9e498c2c84f2c6dc25ca6328e6ea` (0) | `0xeb77c6538bee10edb6823b1a5e7a24691fea26ea` (0) | `0xdc9a06b25f7e650f8ec10677f2c03d2492c9c6ea` (0) |
| ELON2028 (pangeaoftv2-ee744f84-dvn-mint) | `0x2b4b7f22893ce733246bf472a26d3ff9cef806ea` (0) | `0x53e2b15a98043f18c2fe61a4f9320276c2b106ea` (0) | `0x5ef5982ec124b4bba1ecd0bdf617d869f9d8a6ea` (0) |
| CZ (pangeaoftv2-fb7075ec-dvn-mint) | `0x3c8ec09446090bcfb6877a5d8e2a250838b936ea` (0) | `0xc98aa6f84f0f363e1f1f50f96b96f2a396a5f6ea` (0) | `0xfe65e81336ff935eff9ed099001a99e6fd8dd6ea` (0) |
| SCRAT (pangeaoftv2-ff154ebc-dvn-mint) | `0xa783aa8bf1f2ad6748f09a542abc6fe59f3916ea` (0) | `0x84f48b89df99db0e750a2c2638b1d139ea8816ea` (0) | `0x8afae5ecc558dd40b569bd5b55ba73c6124666ea` (0) |
| GTAR (pangeaoftv3-86780db6-dvn-mint) | `0x86780db695dfa929a9e15780460dbaa94e6746ea` (24230879355396) | `0x86780db695dfa929a9e15780460dbaa94e6746ea` (24013591971034) | `0x86780db695dfa929a9e15780460dbaa94e6746ea` (22519183305065) |

## Calls to repeat

- Ethereum: `eth_call` at block 26,740,000 for `peers(uint32)`, `delegates(address)`, `owner()`, the endpoint's `getReceiveLibrary(address,uint32)`, the library's `getUlnConfig(address,uint32)` and each verifier's `quorum()`; see `routes.txt`.
- Solana: `getAccountInfo` (base64) on each store; fields at offsets from the 8-byte discriminator: `oft_type` u8, `ld2sd_rate` u64, `token_mint` 32, `token_escrow` 32, `endpoint_program` 32, `bump` u8, `tvl_ld` u64, `admin` 32, `default_fee_bps` u16, `paused` u8, `pauser` Option<32>, `unpauser` Option<32>. `getTokenAccountBalance` on each `token_escrow`. `getAccountInfo` (base64) on each PeerConfig account for eid 30101: `peer_address` 32, `enforced_options` (two length-prefixed vectors), `outbound_rate_limiter` and `inbound_rate_limiter` Option<RateLimiter>, `fee_bps` Option<u16>, `bump` u8.
- BNB Chain, Base, Robinhood Chain: `eth_call` `token()` and `balanceOf(peer)` on each peer at its chain's public RPC.
- The store admin and programs: `getAccountInfo(46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo)` returns no account and the address is off the ed25519 curve; `PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)` with bump 253 is that address; `getAccountInfo(Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)` has programdata `Gch8WKuoRqbzCF7piHLEdVk4iAt5EnuoWkf2NwU9NhBg`, whose byte 12 is 1 and bytes 13..45 are `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL`; `getAccountInfo(SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf)` has programdata `281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn`, whose byte 12 is 0.
