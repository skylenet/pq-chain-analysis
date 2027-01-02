# Every route and peer of the ten LayerZero v2 minters of #7546

Read by skylenet's confirming session for #7546 (skylenet:T-01a2d5fd-af62-70d6-9e9f-158174d9f9ef) at block 26,740,000 on Ethereum, and on each peer chain on 2 January 2027. `lzmeta.json` is LayerZero's metadata (`https://metadata.layerzero-api.com/v1/metadata`), fetched beside the scripts before running them: `curl -s https://metadata.layerzero-api.com/v1/metadata -o lzmeta.json`.

- `routes.json`: the output of `lz2routes.py` at block 26,740,000, every open route of the ten apps with its library, verifier config and quorums. `peer-events.json`: the peer-set logs that set those peers, with block and transaction.
- `lz2routes.py`: for each app, every v2 mainnet eid from LayerZero's metadata whose peer is set at block 26,740,000; its receive library, ULN config (confirmations, required and optional verifiers with their quorums) and the fewest keys its verifiers need. 99 stands for a verifier whose quorum the script cannot read.
- `peerscan.py`: on each EVM peer, `token()` and that token's balance of the peer, through the public RPCs listed in LayerZero's metadata.
- `homecheck.py`: for each peer that holds the token, its peer back for Ethereum (30101), its token, what it holds, its owner, and a call to its `lzReceive` as its endpoint with a message from the Ethereum app: all it holds pays, one unit more and a message from another sender are refused.
- `controls.py`: the home-chain stop controls: the BSU token's `paused()`, `unpause()` from its Safe and from another account, and `setPeer(30101, 0)` on each lockbox from its owner and from another account.
- `nonevm.py`: the non-EVM peers: a Solana OFT Store (type, mint, escrow, tvl, admin, paused, pauser, unpauser) and its escrow balance, a TON jetton wallet, a Sui OApp object.
- `sendcheck.py`: on Ethereum, gives a test account the token balance and fee (state override), quotes and sends to the home chain: the outbound send passes or reverts.

The scripts need `eth-abi` and `pycryptodome`: run them with `uv run --with eth-abi --with pycryptodome python3 <script>`. `lzmeta.json` is fetched beside them as above; `nonevm.py` reads `SOLANA_RPC`, `TON_API` and `SUI_GRAPHQL`, and `controls.py` and `homecheck.py` read `SUBTENSOR_RPC` and `MERLIN_RPC`.

## The fewest keys each app needs

| app | address | open routes | fewest keys | weakest route | delegate | owner |
|---|---|---:|---:|---|---|---|
| BsuOFT (BSU) | `0x5243c4961917c33d71f1c1765f2e87e9def2f741` | 5 | 2 | bsc, klaytn, base, story | `0x4a35fcb4b5d93fec172a26b2c73573be26f639be`, plain key, 121 transactions | same |
| GlvToken_OFT (GLV [WETH-USDC]) | `0x0bc5ab50fd581b34681a9be180179b1ef0b238c7` | 4 | 4 | bsc, arbitrum, base, bera | Safe `0x8d1d2e24ec641edc6a1ebe0f3ae7af0ebc573e0d`, 5 of 8 | same |
| MyOFT (TU) | `0xbc9130608e553acee30e2d0d00963de43ae3c1e0` | 1 | 2 | bsc | `0xf9b6e6aebec71bc20febc39d200ddee071c008a9`, plain key, 9 transactions | same |
| MyOFT (vTAO) | `0xe9f6d9898f9269b519e1435e6ebaff766c7f46bf` | 10 | 3 | ton, bera, subtensorevm | `0xd716bfc71f274e6a3aab6c6adf1e062d1e0160f0`, plain key, 11 transactions | same |
| PLAY | `0x7404ac09adf614603d9c16a7ce85a1101f3514ba` | 1 | 6 | base | `0x4c6348bf16fea56f3de86553c0653b817bca799a`, plain key, 26 transactions | `0x5e0fdc32c24a7f2b49ed81abefcc5484775fa4e7`, plain key, 18 transactions |
| RMNEREthereum (RMNER) | `0x4fd67c2d9e8c4fdd9c66954bafe124ca50fc1819` | 2 | 2 | solana | `0xffda4f634120e0f9e56228db99475d61b5238a20`, plain key, 84 transactions | same |
| SoonTokenV2 (SOON) | `0xb9e1fd5a02d3a33b25a14d661414e6ed6954a721` | 4 | 3 | hyperliquid | Safe `0x92da5e9bac76ee52c43e97b243cea58db77bf247`, 3 of 5 | same |
| StreamVault (xETH) | `0x7e586fbaf3084c0be7ab5c82c04ffd7592723153` | 14 | 3 | polygon, linea, sei, sonic, hyperliquid, plumephoenix, katana, plasma | `0x7447b12786116c3e2b92f5aa5476eeef7f35bf8b`, plain key, 644 transactions | Safe `0x14bcd9da052cdc6fe0b9446d5a616d5b7b4d4550`, 3 of 5 |
| VDO | `0xb5ee887259f792e613edbd20dde8970c10fefda1` | 1 | 3 | hyperliquid | `0x1b5236777977ea23e85d87bdccf0ecf7eb38b395`, plain key, 25 transactions | Safe `0x2574ac3027edf0a16660af176f1e92e8762ce7eb`, 3 of 6 |
| YOTSUBA | `0x00000000f52d11a5f2a51f6641d7f06dcb710404` | 1 | 3 | solana | `0xd2039026bb442835a2af9ca5bd557da6739adab7`, plain key, 19 transactions | same |

## Every open route

### BsuOFT `0x5243c4961917c33d71f1c1765f2e87e9def2f741`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x00000000000000000000000092771d8fa26b8d019a3c13182a733e3110265a13` | `0x589dedbd` q2 | none | 2 |
| 30150 | klaytn | `0x0000000000000000000000005243c4961917c33d71f1c1765f2e87e9def2f741` | `0x589dedbd` q2 | none | 2 |
| 30184 | base | `0x000000000000000000000000562951c994eafaebb11a8739a2430f5be290d18c` | `0x589dedbd` q2 | none | 2 |
| 30364 | story | `0x0000000000000000000000005243c4961917c33d71f1c1765f2e87e9def2f741` | `0x589dedbd` q2 | none | 2 |
| 30378 | sui | `0x508dfabe4995bff3fcaa8ea7e2ada32017170f3d571191ea8f392debe3dde181` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### GlvToken_OFT `0x0bc5ab50fd581b34681a9be180179b1ef0b238c7`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x0000000000000000000000000bc5ab50fd581b34681a9be180179b1ef0b238c7` | `0x589dedbd` q2, `0xa4fe5a5b` q1 | 1 of 2: `0x373a6e5c` q1, `0x38027580` q2 | 4 |
| 30110 | arbitrum | `0x0000000000000000000000008c92eae643040ff0fb65b423433001c176cb0bb6` | `0x589dedbd` q2, `0xa4fe5a5b` q1 | 1 of 2: `0x373a6e5c` q1, `0x38027580` q2 | 4 |
| 30184 | base | `0x0000000000000000000000008c92eae643040ff0fb65b423433001c176cb0bb6` | `0x589dedbd` q2, `0xa4fe5a5b` q1 | 1 of 2: `0x373a6e5c` q1, `0x38027580` q2 | 4 |
| 30362 | bera | `0x0000000000000000000000008c92eae643040ff0fb65b423433001c176cb0bb6` | `0x589dedbd` q2, `0xa4fe5a5b` q1 | 1 of 2: `0x373a6e5c` q1, `0x38027580` q2 | 4 |

### MyOFT (TU) `0xbc9130608e553acee30e2d0d00963de43ae3c1e0`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x000000000000000000000000bd6f96d1563a18d116714ddfeda8b0faa7386d29` | `0x589dedbd` q2 | none | 2 |

### MyOFT (vTAO) `0xe9f6d9898f9269b519e1435e6ebaff766c7f46bf`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30343 | ton | `0x4f5087a0fc3c9159e3766fb86af2b6ffca9c7b921f109c37907033c6bf417af9` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30362 | bera | `0x0000000000000000000000000d4d041d1209bffd4a843759ee6d19cd394eee56` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30374 | subtensorevm | `0x00000000000000000000000079ce842deaa61d7668a2f31d964502f0d777ba89` | `0x589dedbd` q2 | 1 of 1: `0xa59ba433` q1 | 3 |
| 30102 | bsc | `0x00000000000000000000000058ea2bb193b1429cb90d24195e6ac4ccb0b27a12` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |
| 30109 | polygon | `0x00000000000000000000000058ea2bb193b1429cb90d24195e6ac4ccb0b27a12` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |
| 30110 | arbitrum | `0x000000000000000000000000a793dcea527a481ac0a2c3a1f37edbe586146bce` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |
| 30111 | optimism | `0x00000000000000000000000058ea2bb193b1429cb90d24195e6ac4ccb0b27a12` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |
| 30145 | gnosis | `0x00000000000000000000000058ea2bb193b1429cb90d24195e6ac4ccb0b27a12` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |
| 30184 | base | `0x000000000000000000000000e9f6d9898f9269b519e1435e6ebaff766c7f46bf` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |
| 30106 | avalanche | `0x00000000000000000000000058ea2bb193b1429cb90d24195e6ac4ccb0b27a12` | `0x589dedbd` q2 | 2 of 2: `0x3b0531eb` q1, `0x8fafae7d` q2 | 5 |

### PLAY `0x7404ac09adf614603d9c16a7ce85a1101f3514ba`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30184 | base | `0x0000000000000000000000007404ac09adf614603d9c16a7ce85a1101f3514ba` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### RMNEREthereum `0x4fd67c2d9e8c4fdd9c66954bafe124ca50fc1819`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30168 | solana | `0x2de0ebebcfbdddfcf7b113a619af2b0c98ec1a65beea767e044ca9f045db84de` | `0x589dedbd` q2 | none | 2 |
| 30266 | merlin | `0x000000000000000000000000dbf3d2a6acb69255e39d76ca1837850bfd88052b` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |

### SoonTokenV2 `0xb9e1fd5a02d3a33b25a14d661414e6ed6954a721`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30367 | hyperliquid | `0x000000000000000000000000f6f58c4a961759e4127523224bb0ec0f55460ac8` | `0x06559ee3` q1, `0x589dedbd` q2 | none | 3 |
| 30102 | bsc | `0x000000000000000000000000b9e1fd5a02d3a33b25a14d661414e6ed6954a721` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |
| 30168 | solana | `0xf87d09f90c04e95147a3ff72e7161ca69d770d75cf50edf5e894ea4b77da42d9` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |
| 30184 | base | `0x000000000000000000000000b9e1fd5a02d3a33b25a14d661414e6ed6954a721` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |

### StreamVault `0x7e586fbaf3084c0be7ab5c82c04ffd7592723153`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30109 | polygon | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30183 | linea | `0x0000000000000000000000001e39413d695a9eef1fb6dbe298d9ce0b7a9a065a` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30280 | sei | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30332 | sonic | `0x00000000000000000000000016af6b1315471dc306d47e9ccefed6e5996285b6` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30367 | hyperliquid | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30370 | plumephoenix | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30375 | katana | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30383 | plasma | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |
| 30102 | bsc | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30106 | avalanche | `0x000000000000000000000000413bf752b33e76562dc876182141e2329716f250` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30110 | arbitrum | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30111 | optimism | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30184 | base | `0x0000000000000000000000006202b9f02e30e5e1c62cc01e4305450e5d83b926` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30362 | bera | `0x00000000000000000000000094f9bb5c972285728dcee7eaece48bec2ff341ce` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### VDO `0xb5ee887259f792e613edbd20dde8970c10fefda1`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30367 | hyperliquid | `0x000000000000000000000000b5ee887259f792e613edbd20dde8970c10fefda1` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |

### YOTSUBA `0x00000000f52d11a5f2a51f6641d7f06dcb710404`

| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30168 | solana | `0x6bae316e653f8cecef5bdacdf82c1e4230e1e4a4cf1a203a550f74c0b0b18bd8` | `0x589dedbd` q2 | 1 of 2: `0x3b0531eb` q1, `0xd56e4eab` q2 | 3 |

## Peers and lockboxes

Every EVM peer's `token()` and its balance of that token, read on the peer's chain; a peer whose `token()` is itself burns and mints, one whose `token()` is another contract holding it is a lockbox.

| app | chain (eid) | peer | reading |
|---|---|---|---|
| BsuOFT | bsc (30102) | `0x92771d8fa26b8d019a3c13182a733e3110265a13` | lockbox: holds 28.000000388872845037 BSU (`0x1aecab957bad4c6e36dd29c3d3bb470c4c29768a`); owner Safe `0x9a7517afc6f9f2cecf5867f7e58e31975ea2e085`, 3 of 4; peer back to Ethereum; the BSU token is paused today and its owner Safe (3 of 4, `0x625248f6ad86798dfa6d7202c43426f5ddbc2bbf`) can unpause it; the lockbox pays once the pause is cleared |
| BsuOFT | klaytn (30150) | `0x5243c4961917c33d71f1c1765f2e87e9def2f741` | the peer address has no code on Klaytn, so no sender contract is there |
| BsuOFT | base (30184) | `0x562951c994eafaebb11a8739a2430f5be290d18c` | burn and mint (`token()` is the peer itself), balance 0 |
| BsuOFT | story (30364) | `0x5243c4961917c33d71f1c1765f2e87e9def2f741` | burn and mint (`token()` is the peer itself), balance 0 |
| BsuOFT | sui (30378) | `0x508dfabe4995bff3fcaa8ea7e2ada32017170f3d571191ea8f392debe3dde181` | OApp object (`oapp::OApp`); no token balance in the object |
| GlvToken_OFT | bsc (30102), base (30184), bera (30362) | token itself (`0x0bc5ab50...`, `0x8c92eae6...`) | burn and mint (`token()` is the peer itself), balance 0 |
| GlvToken_OFT | arbitrum (30110) | `0x8c92eae643040ff0fb65b423433001c176cb0bb6` | lockbox: holds 106,496.159316 GLV [WETH-USDC] (`0x528a5bac7e746c9a509a1f4f6df58a03d44279f9`); owner Safe `0x8d1d2e24ec641edc6a1ebe0f3ae7af0ebc573e0d`, 5 of 8; peer back to Ethereum; pays all it locks |
| MyOFT (TU) | bsc (30102) | `0xbd6f96d1563a18d116714ddfeda8b0faa7386d29` | lockbox: holds 120,041,699,416,504.3414 TU (`0xbc9130608e553acee30e2d0d00963de43ae3c1e0`); owner `0xf9b6e6aebec71bc20febc39d200ddee071c008a9`; peer back to Ethereum; pays all it locks |
| MyOFT (vTAO) | ton (30343) | `0x4f5087a0fc3c9159e3766fb86af2b6ffca9c7b921f109c37907033c6bf417af9` | its jetton wallet (`0:D780C3F6...`) holds 0 vTAO; no lockbox |
| MyOFT (vTAO) | subtensorevm (30374) | `0x79ce842deaa61d7668a2f31d964502f0d777ba89` | lockbox: holds 86.830055 vTAO (`0x31049849ccdd983d8f401077537438eaf12b12af`); owner `0xd716bfc71f274e6a3aab6c6adf1e062d1e0160f0`; peer back to Ethereum; pays all it locks |
| MyOFT (vTAO) | bsc, polygon, arbitrum, optimism, gnosis, base, avalanche | token itself | burn and mint (`token()` is the peer itself), balance 0 |
| PLAY | base (30184) | `0x7404ac09adf614603d9c16a7ce85a1101f3514ba` | burn and mint (`token()` is the peer itself); 28,449.589677 PLAY sit at the token contract, not in a lockbox |
| RMNEREthereum | merlin (30266) | `0xdbf3d2a6acb69255e39d76ca1837850bfd88052b` | lockbox: holds 559,902.013712 RMNER (`0x4fd67c2d9e8c4fdd9c66954bafe124ca50fc1819`); owner `0xffda4f634120e0f9e56228db99475d61b5238a20`; peer back to Ethereum; pays all it locks, but the Ethereum send to Merlin reverts (see below) |
| RMNEREthereum | solana (30168) | `0x2de0ebebcfbdddfcf7b113a619af2b0c98ec1a65beea767e044ca9f045db84de` | OFT Store, type Native (burns and mints); escrow balance 0 |
| SoonTokenV2 | bsc (30102), base (30184) | token itself (`0xb9e1fd5a...`) | burn and mint (`token()` is the peer itself); 28.477306871709385237 SOON and 1.157135052739533739 SOON sit at the token contracts, not in lockboxes |
| SoonTokenV2 | solana (30168) | `0xf87d09f90c04e95147a3ff72e7161ca69d770d75cf50edf5e894ea4b77da42d9` | OFT Store, type Native (burns and mints); escrow balance 0 |
| SoonTokenV2 | hyperliquid (30367) | `0xf6f58c4a961759e4127523224bb0ec0f55460ac8` | burn and mint (`token()` is the peer itself), balance 0 |
| StreamVault | all 14 EVM peers | token itself or the same address on each chain | burn and mint (`token()` is the peer itself), balance 0 |
| VDO | hyperliquid (30367) | `0xb5ee887259f792e613edbd20dde8970c10fefda1` | burn and mint (`token()` is the peer itself), balance 0 |
| YOTSUBA | solana (30168) | `0x6bae316e653f8cecef5bdacdf82c1e4230e1e4a4cf1a203a550f74c0b0b18bd8` | OFT Store `8FLgVbHrBUKL3fKP153irJvy3KNC4AqFsFm71n2qphgj` (program `E4v9QcjxqxP7Jx4xCeHnpcM5SQFCvq1dMDZBrsg7dpRZ`), type Adapter (locks); escrow `8Lp2aMyet7Eyr4NfZtwM8t6Lb9cHeyakLnfZmk9Yknyr` holds 42,650,412.977673 YOTSUBA (mint `HrYww9Q3xcraCfgNi9NYc5gmKEcV6rKQa8GYq2WSYyPh`); PeerConfig for 30101 is the Ethereum token; admin `ccvnn1LQmjG8s2pT99MCxnQHg8hrtJgpVRSEZCN3Z3H`, a system account (a plain Solana key), can clear the peer; pauser and unpauser none |

## Home lockbox payout and the outbound send

| app | home chain | home block | lockbox | locked | peer back | payout as its endpoint | one unit more | another sender | not the endpoint | Ethereum send |
|---|---|---:|---|---:|---|---|---|---|---|---|
| BsuOFT | BNB Chain | 142,932,350 | `0x92771d8fa26b8d019a3c13182a733e3110265a13` | 28.000000388872845037 BSU | yes | refused while the BSU token is paused; pays with its pause cleared | refused | refused | refused | passes (28.000000388872845 BSU) |
| GlvToken_OFT | Arbitrum | 538,928,383 | `0x8c92eae643040ff0fb65b423433001c176cb0bb6` | 106,496.159316 GLV | yes | pays all | refused | refused | refused | passes (106,496.159316 GLV) |
| MyOFT (TU) | BNB Chain | 142,932,360 | `0xbd6f96d1563a18d116714ddfeda8b0faa7386d29` | 120,041,699,416,504.3414 TU | yes | pays all | refused | refused | refused | passes (120,041,699,416,504.34 TU) |
| MyOFT (vTAO) | SubTensor EVM | 9,855,823 | `0x79ce842deaa61d7668a2f31d964502f0d777ba89` | 86.830055 vTAO | yes | pays all | refused | refused | refused | passes (86.830055 vTAO) |
| RMNEREthereum | Merlin | 34,079,696 | `0xdbf3d2a6acb69255e39d76ca1837850bfd88052b` | 559,902.013712 RMNER | yes | pays all | refused | refused | refused | reverts: the executor has no config for eid 30266 |
| YOTSUBA | Solana | slot 488,970,491 | OFT Store `8FLgVbHrBUKL3fKP153irJvy3KNC4AqFsFm71n2qphgj`, escrow `8Lp2aMyet7Eyr4NfZtwM8t6Lb9cHeyakLnfZmk9Yknyr` | 42,650,412.977673 YOTSUBA | PeerConfig set | read and not run (Solana) | | | | passes (42,650,412.977673 YOTSUBA) |

- The BSU token on BNB Chain is paused (`paused()` returns true); the lockbox's `lzReceive` reverts with `Pausable: paused`. With the token's pause flag cleared by state override, the same call pays all it locks. The token's owner Safe `0x625248f6ad86798dfa6d7202c43426f5ddbc2bbf` (3 of 4) can call `unpause()`, and the lockbox's owner Safe `0x9a7517afc6f9f2cecf5867f7e58e31975ea2e085` (3 of 4, the same four owners) can call `setPeer(30101, 0)`; both pass from the Safe and are refused from another account.
- The lockboxes on Arbitrum, BNB Chain, SubTensor EVM and Merlin can clear their peer for Ethereum with `setPeer(30101, 0)` from their owner; the call passes from the owner and is refused from another account. Their owners are the same Safe or plain key as the Ethereum app's owner, except the BSU lockbox on BNB Chain, whose owner is the Safe `0x9a7517afc6f9f2cecf5867f7e58e31975ea2e085` (3 of 4).
- The Ethereum send to Merlin reverts with `Executor_EidNotSupported(30266)`: the executor's `dstConfig(30266)` has `lzReceiveBaseGas` 0, so `quoteSend` and `send` both revert. The other five sends pass.
- The YOTSUBA Solana store's `tvl_ld` is 42,650,412.977673 YOTSUBA and its escrow token account holds the same amount; its PeerConfig for 30101 names the Ethereum token. The store's admin `ccvnn1LQmjG8s2pT99MCxnQHg8hrtJgpVRSEZCN3Z3H` is a system-owned account with no data; in LayerZero's Solana OFT program (`set_peer.rs`), `set_peer` checks the store's admin, so that one key can clear the peer for Ethereum. The store's pauser and unpauser are none.

## What each token holds on Ethereum

At block 26,740,000 each of the ten holds 0 ETH and 0 of the priced tokens in `tools/tokens.json`; `value.usd` is $0 for all ten.
