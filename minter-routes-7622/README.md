# Every route and peer of the fourteen LayerZero v2 minters of #7622

Read by skylenet's confirming session for #7622 (skylenet:T-01a2d5fd-af62-70d6-9e9f-158174d9f9ef) at block 26,740,000 on Ethereum, and on each peer chain on 2 January 2027. `lzmeta.json` is LayerZero's metadata (`https://metadata.layerzero-api.com/v1/metadata`), fetched beside the scripts before running them: `curl -s https://metadata.layerzero-api.com/v1/metadata -o lzmeta.json`.

- `routes.json`: the output of `routes.py` at block 26,740,000, every open route of the fourteen apps with its library, verifier config and quorums, and the fewest keys its verifiers need.
- `routes.py`: for each app, every v2 mainnet eid from LayerZero's metadata whose peer is set at block 26,740,000; its receive library, ULN config (confirmations, required and optional verifiers with their quorums) and the fewest keys its verifiers need. 99 stands for a verifier whose quorum the script cannot read. Reads go through Multicall3, one eth_call per batch.
- `peerscan.py`: on each EVM peer, its code, `token()`, that token's symbol and decimals, the peer's balance of the token, `totalSupply()` and `localSupply()`. `peers.json` is its output. Public RPCs come from LayerZero's metadata.
- `nonevm.py`: the Solana peers: an OFT Store (type, mint, escrow, tvl, admin, paused, pauser, unpauser), its escrow token balance, the mint, the program and its upgrade authority, and its PeerConfig for every route eid and for Ethereum (30101). `solana.json` is its output. It reads `SOLANA_RPC`.
- `owners.py`: each app's `owner()` and endpoint delegate, whether each is a contract or a plain account, its transaction count, a Safe's threshold and owners and their nonces (and a nested Safe), the proxy admin of a proxy, a `setConfig` call from the delegate and from another account, and a `setDelegate` call from the owner where the owner is not the delegate. `owners.json` is its output.
- `homecheck.py`: for each EVM peer that is not the token itself, its peer for Ethereum (30101), `token()`, what it holds, `owner()`, a call to its `lzReceive` as its endpoint with a message from the Ethereum app (all it holds, one unit more, another sender, not the endpoint), and `setPeer(30101, 0)` from its owner and from another account. `homecheck.txt` is its output.
- `sendcheck.py`: on Ethereum, gives a test account the token balance and fee (state override), quotes and sends to the peer chain: the outbound send passes or reverts. `sendcheck.txt` is its output.
- The Lisk peer could not be read through a public RPC; it was read through Lisk's Blockscout: `https://blockscout.lisk.com/address/0x34b22c672b3da8396f4a66324703590a945129de` (contract verified as `MellowOFTAdapter`, token 0x9BFA177621119e64CecbEabE184ab9993E2ef727 M-BTC, token balance 45,808,000,000,000,000 = 0.045808 M-BTC, owner Safe 0xa62243c7a36e74d8280781242a3b0e019ce74e64, PeerSet(30101) to 0x57a013ac2a8790d3133f151f22a16ff2ac68627f in Lisk block 16,205,026, transaction 0x80129f224eeca41398a5961b330b92b6c73d88284544ad397e5125427dc3b051).

The scripts need `eth-abi` and `pycryptodome`: run them with `uv run --with eth-abi --with pycryptodome python3 <script>`. `routes.py`, `owners.py` and `sendcheck.py` read `ETH_RPC_URL`; `peerscan.py` and `homecheck.py` read `LZ_META`; `nonevm.py` reads `SOLANA_RPC`.

## The fewest keys each app needs

| app | address | open routes | fewest keys | weakest route | delegate | owner | switch path |
|---|---|---:|---:|---|---|---|---|
| BaseOFT (SOPHIA) | `0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34` | 2 | 4 | base, fraxtal | Safe `0x56398b89d53e8731bca8c1b06886cfb14bd6b654`, 3 of 5 | same | 3 keys of the Safe, fewer than 4 (all 5 owners have sent) |
| CDCSOL | `0xa5fad32b0cd62a5d211c556399ff51d09891f54f` | 2 | 2 | solana, cronosevm | plain `0x2563217458770ad619ec57e73f826eb790da4f15`, 0 transactions | same | the owner can switch, but has sent no transaction |
| HelioCoin (HELIO) | `0xf08796ebaae828a0131ddcc90488064c77dca749` | 3 | 4 | bsc, base, robinhood | `0xdead` | `0x0` | nobody |
| LSD | `0x7e5ed3c8b3b58e963a2c1871aa950cad1b357d7b` | 2 | 6 | bsc, base | plain `0xf4aebe14f5a65edcd10e9aa2ed474e217e1c72cb`, 9 transactions | same | 1 key, fewer than 6 |
| MellowOFT (rsM-BTC-OFT) | `0x57a013ac2a8790d3133f151f22a16ff2ac68627f` | 1 | 2 | lisk | Safe `0xa62243c7a36e74d8280781242a3b0e019ce74e64`, 5 of 8 | same | 5 keys, more than 2 |
| MellowOFT (rstFRAX-OFT) | `0xf85932ace734e3cf04b5c2a6cb7b10f44014ecb9` | 1 | 4 | fraxtal | Safe `0xa62243c7a36e74d8280781242a3b0e019ce74e64`, 5 of 8 | same | 5 keys, more than 4 |
| MidasLzMintBurnOFTAdapter (mROX) | `0xb97e7987b38c360ea5613c26d999304ddfc8d417` | 1 | 5 | monad | Safe `0xb60842e9dabcd1c52e354ac30e82a97661cb7e89`, 2 of 3 | same | 5 keys either way: one plain owner (1,269 transactions) and the nested Safe `0x82b30194` (4 of 8; 7 owners have sent) |
| NOVACrossAssit (BYTE) | `0xb081f7e880ccd4988fe415b7d79fdf03972328b8` | 2 | 6 | bsc, base | plain `0xab09a226a3e308c5b785cc292f04ec726f36e173`, 6 transactions | same | 1 key, fewer than 6 |
| OFTBurnMint (USDX) | `0xb2e605d64d3a5c7aca48d98c9da7965b98172837` | 2 | 3 | solana, morph | plain `0xefcc67e01cac823907e78d0b1e8d755d60dfff34`, 41 transactions | proxy admin `0xeec6f7554a673e7a85712d2c387e61ac659c599d`, owned by `0xefcc67e0` | 1 key, fewer than 3 |
| PharosOFT (PHTEST) | `0xed11b975352072379416d307ec26cb90917163b2` | 3 | 3 | bsc, base, robinhood | launch factory `0x50038b42018712da36ae2629a9f399675e1c035b` | PharosTokenOwner `0x45d3b5731158b56966e6abcd19c681fe3ca28284` | nobody: the factory pins each route at launch and cannot call setConfig, and the owner has no setDelegate or setPeer |
| StoneBTCLayerZeroAdapter (SSBTC) | `0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d` | 2 | 2 | bsc, scroll | plain `0xc1364ad857462e1b60609d9e56b5e24c5c21a312`, 1,290 transactions | same | 1 key, fewer than 2 |
| TipsTokenOFT (TPTP) | `0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b` | 2 | 6 | bsc, polygon | plain `0x84cf2342315903583086cf5762c996873f7c1a03`, 22 transactions | plain `0xbb380801eb7e2f1beb4f1f3bc849db940784b6b4`, 2 transactions | 1 key of the delegate, or 1 key of the owner, which makes itself delegate first, fewer than 6 |
| UNDEAD (uDEAD) | `0x349e08c9ef98ba3e1398c19a469bc6942f64a32f` | 4 | 6 | bsc, arbitrum, optimism, base | plain `0x8a30bb4cfe019957b7fb7395386d6705fa5f455b`, 11 transactions | plain `0x6f8b4f05434df0f1af51f3e27a34b36dc8fbbac3`, 430 transactions | 1 key of the delegate, or 1 key of the owner, which makes itself delegate first, fewer than 6 |
| Xombol (XOM) | `0xc064a35898d69f2c84d0094c603985ba1490a52b` | 8 | 2 | all | plain `0xcdb199a0bc395cc1309b50bad54f4208b4714e64`, 36 transactions | same | 1 key, fewer than 2 |

## Every open route

### BaseOFT `0x4b3f01234998bc352fa6da07bdfcb65dedb8ec34`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30184 | base | `0x000000000000000000000000e14849afe32626d45c4ef9379bf14dc4b1166c59` | `0x38654142` q2, `0x589dedbd` q2 | none | 4 |
| 30255 | fraxtal | `0x0000000000000000000000002eb21db64587a1dbce7334413f01c0ddb394ceaf` | `0x38654142` q2, `0x589dedbd` q2 | none | 4 |

### CDCSOL `0xa5fad32b0cd62a5d211c556399ff51d09891f54f`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30168 | solana | `0x2d532d123f7c5e83efa190d3ec65d0e007e57488420924b3224689a0edb268c3` | `0x589dedbd` q2 | none | 2 |
| 30359 | cronosevm | `0x000000000000000000000000a5fad32b0cd62a5d211c556399ff51d09891f54f` | `0x589dedbd` q2 | none | 2 |

### HelioCoin `0xf08796ebaae828a0131ddcc90488064c77dca749`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x000000000000000000000000f08796ebaae828a0131ddcc90488064c77dca749` | `0x589dedbd` q2 | 2 of 4: `0x06559ee3` q1, `0x373a6e5c` q1, `0x38027580` q2, `0xa59ba433` q1 | 4 |
| 30184 | base | `0x000000000000000000000000f08796ebaae828a0131ddcc90488064c77dca749` | `0x589dedbd` q2 | 2 of 4: `0x06559ee3` q1, `0x373a6e5c` q1, `0x38027580` q2, `0xa59ba433` q1 | 4 |
| 30416 | robinhood | `0x000000000000000000000000f08796ebaae828a0131ddcc90488064c77dca749` | `0x589dedbd` q2 | 2 of 4: `0x06559ee3` q1, `0x373a6e5c` q1, `0x38027580` q2, `0xa59ba433` q1 | 4 |

### LSD `0x7e5ed3c8b3b58e963a2c1871aa950cad1b357d7b`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x000000000000000000000000e18d27ec06dfa5f46dc1f97f367bc583e258af7e` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30184 | base | `0x0000000000000000000000007e5ed3c8b3b58e963a2c1871aa950cad1b357d7b` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### MellowOFT (rsM-BTC-OFT) `0x57a013ac2a8790d3133f151f22a16ff2ac68627f`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30321 | lisk | `0x00000000000000000000000034b22c672b3da8396f4a66324703590a945129de` | `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 2 |

### MellowOFT (rstFRAX-OFT) `0xf85932ace734e3cf04b5c2a6cb7b10f44014ecb9`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30255 | fraxtal | `0x00000000000000000000000024e6d68a553ba3146e10cdb06e9db996cea2bbba` | `0x38654142` q2, `0x589dedbd` q2 | none | 4 |

### MidasLzMintBurnOFTAdapter `0xb97e7987b38c360ea5613c26d999304ddfc8d417`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30390 | monad | `0x00000000000000000000000001859189cf84b01efc545bbf2ca1e130cee134ad` | `0x373a6e5c` q1, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 5 |

### NOVACrossAssit `0xb081f7e880ccd4988fe415b7d79fdf03972328b8`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x000000000000000000000000b081f7e880ccd4988fe415b7d79fdf03972328b8` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30184 | base | `0x000000000000000000000000b081f7e880ccd4988fe415b7d79fdf03972328b8` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### OFTBurnMint `0xb2e605d64d3a5c7aca48d98c9da7965b98172837`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30168 | solana | `0x0249cdb19feb9ac184516bbd3b9b7c5daca76514deaadc51733ad858334f6253` | `0x589dedbd` q2, `0x90569665` q1 | none | 3 |
| 30322 | morph | `0x000000000000000000000000bcd43a419dbcd62cc97eeaee63f33dc20ebad12a` | `0x589dedbd` q2, `0x90569665` q1 | none | 3 |

### PharosOFT `0xed11b975352072379416d307ec26cb90917163b2`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x000000000000000000000000ed11b975352072379416d307ec26cb90917163b2` | none | 2 of 3: `0x38027580` q2, `0x589dedbd` q2, `0xa59ba433` q1 | 3 |
| 30184 | base | `0x000000000000000000000000ed11b975352072379416d307ec26cb90917163b2` | none | 2 of 3: `0x38027580` q2, `0x589dedbd` q2, `0xa59ba433` q1 | 3 |
| 30416 | robinhood | `0x000000000000000000000000ed11b975352072379416d307ec26cb90917163b2` | none | 2 of 3: `0x38027580` q2, `0x589dedbd` q2, `0xa59ba433` q1 | 3 |

### StoneBTCLayerZeroAdapter `0x8e38a978f7d14ad01f8e78573c1e5017a80ea48d`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x0000000000000000000000002b1d947f995cdad9ee38aed2096c75fcbb47ec8d` | `0x589dedbd` q2 | none | 2 |
| 30214 | scroll | `0x000000000000000000000000061b9977d71c9d88830a8b9a828f100769504692` | `0x589dedbd` q2 | none | 2 |

### TipsTokenOFT `0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x0000000000000000000000008f038951a86040cef6e7a1af6e4fd0e5b265ed3b` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30109 | polygon | `0x0000000000000000000000003de772e9304c00181c0ca28a57f21e8ad9bb231f` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### UNDEAD `0x349e08c9ef98ba3e1398c19a469bc6942f64a32f`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x000000000000000000000000349e08c9ef98ba3e1398c19a469bc6942f64a32f` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30110 | arbitrum | `0x000000000000000000000000349e08c9ef98ba3e1398c19a469bc6942f64a32f` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30111 | optimism | `0x000000000000000000000000349e08c9ef98ba3e1398c19a469bc6942f64a32f` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30184 | base | `0x000000000000000000000000349e08c9ef98ba3e1398c19a469bc6942f64a32f` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### Xombol `0xc064a35898d69f2c84d0094c603985ba1490a52b`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b` | `0x589dedbd` q2 | none | 2 |
| 30106 | avalanche | `0x000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b` | `0x589dedbd` q2 | none | 2 |
| 30109 | polygon | `0x000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b` | `0x589dedbd` q2 | none | 2 |
| 30110 | arbitrum | `0x000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b` | `0x589dedbd` q2 | none | 2 |
| 30111 | optimism | `0x000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b` | `0x589dedbd` q2 | none | 2 |
| 30168 | solana | `0x8cefc9499d79bbbc6e24bf4428fff117d378fb3d283d5f4731c50beeaf373fb6` | `0x589dedbd` q2 | none | 2 |
| 30184 | base | `0x000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b` | `0x589dedbd` q2 | none | 2 |
| 30332 | sonic | `0x000000000000000000000000c064a35898d69f2c84d0094c603985ba1490a52b` | `0x589dedbd` q2 | none | 2 |

## Peers and lockboxes

Every EVM peer's `token()` and its balance of that token, read on the peer's chain; a peer whose `token()` is itself burns and mints, one whose `token()` is another contract holding it is a lockbox. A lockbox's `lzReceive` as its endpoint pays all it holds and refuses one unit more, another sender and any other caller.

| app | chain (eid) | peer | reading |
|---|---|---|---|
| BaseOFT | base (30184) | `0xe14849afe32626d45c4ef9379bf14dc4b1166c59` | burn and mint (`token()` is the peer itself), balance 0 |
| BaseOFT | fraxtal (30255) | `0x2eb21db64587a1dbce7334413f01c0ddb394ceaf` | lockbox: holds 0.004301 SOPHIA (`0x4dbcc239b265295500d2fe2d0900629bdcbbd0fb`); owner `0x5493f3dbe06accd1f51568213de839498a2a3b83`; peer back to Ethereum; pays all it locks; its owner can clear the peer for Ethereum |
| CDCSOL | cronosevm (30359) | `0xa5fad32b0cd62a5d211c556399ff51d09891f54f` | burn and mint (`token()` is the peer itself), balance 0 |
| CDCSOL | solana (30168) | OFT Store `43vuebeQJyjhvh4bJAawvXf5GGRE5Cz6LKkAjoexLaci` (program `5WfZDunYYsLUdtFvJPVQ8Hjcdn8jSjFKde43w5jipEYh`, upgrade authority `G7bQzYsrdTuGjio1svY1QaH5ZCpLQoVPsKrtuNDfEeB7`) | type Adapter (locks); escrow `9vyC5EjTNbvfVzovsK4aSMzqacX8GBokrcUmbmWi8PpP` holds 2,999.999916 CDCSOL (mint `CDCSoLckzozyktpAp9FWT3w92KFJVEUxAU7cNu2Jn3aX`, 9 decimals, supply 47,850.672123681); tvl_ld 2,999.999916; PeerConfig for 30101 is the Ethereum token; admin `G7bQzYsrdTuGjio1svY1QaH5ZCpLQoVPsKrtuNDfEeB7` (a system account), the same as the program's upgrade authority; paused false; pauser and unpauser none; fee 0 |
| HelioCoin | bsc (30102), base (30184), robinhood (30416) | token itself | burn and mint (`token()` is the peer itself), balance 0 |
| LSD | base (30184) | `0x7e5ed3c8b3b58e963a2c1871aa950cad1b357d7b` | burn and mint (`token()` is the peer itself), balance 0 |
| LSD | bsc (30102) | `0xe18d27ec06dfa5f46dc1f97f367bc583e258af7e` | lockbox: holds 1.1 LSD (`0xcd1b51b87a8a7137d6421ba5a976225187a26777`); owner `0x2dcdc383288938e964ce734a402704b08d43f62b`; peer back to Ethereum; pays all it locks; its owner can clear the peer for Ethereum |
| MellowOFT (rsM-BTC-OFT) | lisk (30321) | `0x34b22c672b3da8396f4a66324703590a945129de` | MellowOFTAdapter: holds 0.045808 M-BTC (`0x9BFA177621119e64CecbEabE184ab9993E2ef727`); owner Safe `0xa62243c7a36e74d8280781242a3b0e019ce74e64`; PeerSet(30101) is the Ethereum token; read through Blockscout; the Ethereum send to Lisk reverts (see below) |
| MellowOFT (rstFRAX-OFT) | fraxtal (30255) | `0x24e6d68a553ba3146e10cdb06e9db996cea2bbba` | lockbox: holds 85.563811 WFRAX (`0xfc00000000000000000000000000000000000002`); owner `0xd6dcc17af74217356cba56aa485b3f0fe8437896`; peer back to Ethereum; pays all it locks; its owner can clear the peer for Ethereum |
| MidasLzMintBurnOFTAdapter | monad (30390) | `0x01859189cf84b01efc545bbf2ca1e130cee134ad` | `token()` is mROX `0x6cf55183ea297ba200cf88419bba156eba2ed206`, balance 0; its `lzReceive` with one unit pays, so it mints on receive; no lockbox |
| NOVACrossAssit | bsc (30102) | `0xb081f7e880ccd4988fe415b7d79fdf03972328b8` | burn and mint (`token()` is the peer itself); 3,436,015.61343 BYTE sit at the token contract, not in a lockbox |
| NOVACrossAssit | base (30184) | `0xb081f7e880ccd4988fe415b7d79fdf03972328b8` | burn and mint (`token()` is the peer itself), balance 0 |
| OFTBurnMint | morph (30322) | `0xbcd43a419dbcd62cc97eeaee63f33dc20ebad12a` | proxy; `token()` is USDX `0xaa0ccf4b735c7802a35fe9ea0b6acb16c7f58ef2`, balance 0 |
| OFTBurnMint | solana (30168) | OFT Store `9w65cSnyi55YfHpoUsUhHraXkjCbKNiNVvZCf3kHVc6` (program `ChkRRoqQiCDdqY3YtVaGNQDtTMKmzjiCF8bjmZQTh8MUU`, upgrade authority `2nmkqNuPyD2s1x5gD7c7jpoLhFD6Xyb5Kyi8ijaXfUjj`) | type Native (burns and mints); escrow `4K7wrGS8kNJR2yyeVXNTas7pifqqdV8YR7aM4DBaVMPN` does not exist; tvl_ld 253 raw (0.000253 USDX); PeerConfig for 30101 is the proxy; admin none (`1111…1111`); unpauser `7rxFuEDMKrwCoMY8RXzkvdDW3ovaNdp3931hUv3zwZxB`; paused false |
| PharosOFT | bsc (30102), base (30184), robinhood (30416) | token itself | burn and mint (`token()` is the peer itself), balance 0 |
| StoneBTCLayerZeroAdapter | bsc (30102) | `0x2b1d947f995cdad9ee38aed2096c75fcbb47ec8d` | `token()` is SSBTC `0x3421981450758e341f2b91397bb7b76a556cb20b`, balance 0; its `lzReceive` with one unit pays, so it mints on receive; no lockbox |
| StoneBTCLayerZeroAdapter | scroll (30214) | `0x061b9977d71c9d88830a8b9a828f100769504692` | `token()` is SSBTC `0xc082a0b539a87782131a90cddcfb85c465c23544`, balance 0; its `lzReceive` with one unit pays, so it mints on receive; no lockbox |
| TipsTokenOFT | bsc (30102) | `0x8f038951a86040cef6e7a1af6e4fd0e5b265ed3b` | lockbox: holds 2 TPTP (`0x6edab3e1f4ad3c970e28050e617a87560437f5d5`); owner `0xbb380801eb7e2f1beb4f1f3bc849db940784b6b4`; peer back to Ethereum; pays all it locks; its owner can clear the peer for Ethereum |
| TipsTokenOFT | polygon (30109) | `0x3de772e9304c00181c0ca28a57f21e8ad9bb231f` | burn and mint (`token()` is the peer itself), balance 0 |
| UNDEAD | bsc (30102), arbitrum (30110), optimism (30111), base (30184) | token itself (`0x349e08c9ef98ba3e1398c19a469bc6942f64a32f`) | burn and mint (`token()` is the peer itself); 64,628.308509071457733091, 39,604.168415864978902930, 39,604.078762306610407853 and 7,816.452847620377493197 uDEAD sit at the token contracts, not in lockboxes |
| Xombol | bsc (30102), avalanche (30106), polygon (30109), arbitrum (30110), optimism (30111), base (30184), sonic (30332) | token itself (`0xc064a35898d69f2c84d0094c603985ba1490a52b`) | burn and mint (`token()` is the peer itself); 26,200, 20,400 and 101,200 XOM sit at the BSC, Base and Sonic token contracts, not in lockboxes; the others hold 0 |
| Xombol | solana (30168) | OFT Store `AVA9TmTDe447tW8w2qRD2St5mmVuGj6hoouhj7cfojg9` (program `HNnZj6t26y516eNoLVoaNUDpUxz1oj1g7pTrWty3SKxm`) | type Native (burns and mints); escrow `Et5RQDXpW1zZr7L5bKAiWUhs3ktVbZeCdudj4VJ3GR79` holds 0 (mint `HhjSQ6ghaixc5v3fYoNrsgNgGT9yNNgHtZYpfKdAHCSm`, 9 decimals, supply 41.074456); tvl_ld 0; PeerConfig for 30101 is the Ethereum token; admin `2NsUwoXvYm9XpuhjQY4cpuYx5msSJq7PAozJhmH7vSpD` (a system account); paused false; pauser and unpauser none |

## The outbound send from Ethereum

On Ethereum, a test account with the token balance and the fee given by state override quotes and sends to the peer chain.

| app | destination (eid) | amount | result |
|---|---|---:|---|
| BaseOFT | fraxtal (30255) | 0.004301 SOPHIA | SENT, fee 0.00016546 ETH |
| CDCSOL | solana (30168) | 2,999.999916 CDCSOL | SENT, fee 0.00072120 ETH |
| LSD | bsc (30102) | 1.1 LSD | SENT, fee 0.00099101 ETH |
| MellowOFT (rsM-BTC-OFT) | lisk (30321) | 0.045808 rsM-BTC-OFT | quote reverts `Executor_EidNotSupported(30321)`: the send does not pass |
| MellowOFT (rstFRAX-OFT) | fraxtal (30255) | 85.563811 rstFRAX-OFT | SENT, fee 0.00016546 ETH |
| TipsTokenOFT | bsc (30102) | 2 TPTP | SENT, fee 0.00099243 ETH |

A forged mint on Ethereum can be sent back to release what the lockbox holds on Fraxtal (BaseOFT and MellowOFT rstFRAX), Solana (CDCSOL) and BNB Chain (LSD and TipsTokenOFT). The Lisk lockbox of MellowOFT rsM-BTC-OFT cannot be reached: the Ethereum send to Lisk reverts.

## What each token holds on Ethereum

At block 26,740,000 each of the fourteen holds 0 ETH and 0 of the priced tokens in `tools/tokens.json`; `value.usd` is $0 for all fourteen.
