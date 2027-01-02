# Every route and peer of the twelve LayerZero v2 minters of #7670

Read by skylenet's confirming session for #7670 (skylenet:T-01a2d5fd-af62-70d6-9e9f-158174d9f9ef) at block 26,740,000 on Ethereum, and on each peer chain on 2 January 2027. `lzmeta.json` is LayerZero's metadata (`https://metadata.layerzero-api.com/v1/metadata`), fetched beside the scripts before running them: `curl -s https://metadata.layerzero-api.com/v1/metadata -o lzmeta.json`.

- `routes.json`: the output of `routes.py` at block 26,740,000, every open route of the twelve apps with its library, verifier config and quorums, and the fewest keys its verifiers need.
- `routes.py`: for each app, every v2 mainnet eid from LayerZero's metadata whose peer is set at block 26,740,000; its receive library, ULN config (confirmations, required and optional verifiers with their quorums) and the fewest keys its verifiers need. 99 stands for a verifier whose quorum the script cannot read. Reads go through Multicall3, one eth_call per batch.
- `peerscan.py`: on each EVM peer, its code, `token()`, that token's symbol and decimals, the peer's balance of the token, `totalSupply()` and `localSupply()`. `peers.json` is its output. Public RPCs come from LayerZero's metadata.
- `owners.py`: each app's `owner()` and endpoint delegate, whether each is a contract or a plain account, its transaction count, a Safe's threshold and owners and their nonces, the proxy admin of a proxy and its owner, and a `setConfig` call from the delegate and from another account. `owners.json` is its output.
- `homecheck.py`: for each EVM peer that is not the token itself, its peer for Ethereum (30101), `token()`, what it holds, `owner()`, a call to its `lzReceive` as its endpoint with a message from the Ethereum app (all it holds, one unit more, another sender, not the endpoint), and `setPeer(30101, 0)` from its owner and from another account. `homecheck.txt` is its output.
- `sendcheck.py`: on Ethereum, gives a test account the token balance and fee (state override), quotes and sends to the peer chain: the outbound send passes or reverts. `sendcheck.txt` is its output.

The scripts need `eth-abi` and `pycryptodome`: run them with `uv run --with eth-abi --with pycryptodome python3 <script>`. `routes.py`, `owners.py` and `sendcheck.py` read `ETH_RPC_URL`; `peerscan.py` and `homecheck.py` read `LZ_META`.

## The fewest keys each app needs

| app | address | open routes | fewest keys | weakest route | delegate and owner | switch path |
|---|---|---:|---:|---|---|---|
| AeonOFT (AEONTEST) | `0xa46818964e4fe610f377fa46546e9f595201a849` | 2 | 6 | bsc, base | plain `0x5c188f29bcb439f3462ce8f9e36c409a10d227e3`, 15 transactions | 1 key, fewer than 6 |
| CethRemoteOFT (cETH) | `0x2c46d3428b858167c040e7bc6314ced1e4addf56` | 1 | 3 | robinhood | plain `0x29ea5e64237eeea0b7a10b3013955b5990a77a53`, 13 transactions | 1 key, fewer than 3 |
| CreatorShareOFT (■AKITA) | `0xe7e44b29e966e3f77ef491fef0f663573fd74626` | 1 | 6 | base | plain `0xb05cf01231cf2ff99499682e64d3780d57c80fdd`, 1,724 transactions | 1 key, fewer than 6 |
| FUSDDirect (fUSD) | `0x45ca451066e9c9d8434cc1f11588ef34d70f11e7` | 1 | 6 | arbitrum | `0x7f431d4c0874f672d7564b534fb8d121722db1c3`, an account with an EIP-7702 delegation to `0x63c0c19a282a1b52b07dd5a65b58948a07dae32b`, 57 transactions; also owns the proxy admin | 1 key, fewer than 6 |
| GomeOFT (GOME) | `0xa9ad92b1116cc8dfc8f3fc0f7bdc27f00bfacbfe` | 2 | 6 | arbitrum, base | plain `0x6505309bcf213c6b9de3249752ab17bb804aa344`, 5 transactions | 1 key, fewer than 6 |
| omniDRAGON (DRAGON) | `0x69ccc6724ee86868986c8605f286895ce7777777` | 8 | 2 | all | plain `0xb05cf01231cf2ff99499682e64d3780d57c80fdd`, 1,724 transactions | 1 key, fewer than 2 |
| OneMoneyMintBurnOFTAdapter (1MNT) | `0x82745c4c9810ccd5ba83d77c983670363d21b4b1` | 1 | 4 | onemoney | Safe `0xb4d441b89dc55643c890cf39af99ce3fffc9fd6f`, 1 of 1; its owner `0x5e91fde01c9be2cb8da1beb5e6cf9f242ab4e3d3`, 9 transactions | 1 key, fewer than 4 |
| SefosOFT (SEFOS) | `0xb984cddb5ed31e9e30b033726cd6602e87a6279f` | 1 | 4 | base | plain `0xb2eb4382cf71d110b35fc86f81406f7bfe2f370a`, 21 transactions | 1 key, fewer than 4 |
| ShareOFT (vShare) | `0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345` | 2 | 5 | arbitrum, hyperliquid | plain `0x5b6c34ab7cc996790511d3d83cc78a1fad3b996f`, 476 transactions; also owns the proxy admin | 1 key, fewer than 5 |
| VaultToken (zvWETH) | `0xd3441df8f6400f00ddea78e5d34dd32e3850438e` | 1 | 2 | base | Safe `0xc0a7c631f50abaaab9942839720803e16a24172d`, 3 of 5; three owners have sent transactions (`0x0080e79e`, `0x86c2917e`, `0xd97e4fa1`), two have sent none | 3 keys, more than 2 |
| WBTCOFT (TEST) | `0x545f0c651652f202a61c156e5a0845dead138d4e` | 1 | 4 | starknet | plain `0x9df1e05105411914309396a30b89fa088719301e`, 164 transactions | 1 key, fewer than 4 |
| ZeitFiShareOFT (MULTI) | `0xead3dde48c04ccc32dc8d0b74dc961ce237b3ca1` | 1 | 6 | polygon | plain `0x7b7881a3ca9de3d8e3b618b8476fe74265525161`, 13 transactions | 1 key, fewer than 6 |

## Every open route

### AeonOFT `0xa46818964e4fe610f377fa46546e9f595201a849`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x000000000000000000000000fd77a1413898957adb02c3b10188c61427214bf1` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30184 | base | `0x000000000000000000000000a46818964e4fe610f377fa46546e9f595201a849` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### CethRemoteOFT `0x2c46d3428b858167c040e7bc6314ced1e4addf56`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30416 | robinhood | `0x00000000000000000000000053b91b8fc9948c947be42784155a32d78302ffff` | `0x589dedbd` q2, `0xa59ba433` q1 | none | 3 |

### CreatorShareOFT `0xe7e44b29e966e3f77ef491fef0f663573fd74626`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30184 | base | `0x000000000000000000000000e7e44b29e966e3f77ef491fef0f663573fd74626` | `0x589dedbd` q2, `0xa59ba433` q1 | 2 of 3: `0x373a6e5c` q1, `0x38027580` q2, `0xd56e4eab` q2 | 6 |

### FUSDDirect `0x45ca451066e9c9d8434cc1f11588ef34d70f11e7`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30110 | arbitrum | `0x00000000000000000000000045ca451066e9c9d8434cc1f11588ef34d70f11e7` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### GomeOFT `0xa9ad92b1116cc8dfc8f3fc0f7bdc27f00bfacbfe`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30110 | arbitrum | `0x000000000000000000000000a9ad92b1116cc8dfc8f3fc0f7bdc27f00bfacbfe` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |
| 30184 | base | `0x000000000000000000000000a9ad92b1116cc8dfc8f3fc0f7bdc27f00bfacbfe` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

### omniDRAGON `0x69ccc6724ee86868986c8605f286895ce7777777`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30102 | bsc | `0x00000000000000000000000069ccc6724ee86868986c8605f286895ce7777777` | `0x589dedbd` q2 | none | 2 |
| 30106 | avalanche | `0x00000000000000000000000069ccc6724ee86868986c8605f286895ce7777777` | `0x589dedbd` q2 | none | 2 |
| 30110 | arbitrum | `0x00000000000000000000000069ccc6724ee86868986c8605f286895ce7777777` | `0x589dedbd` q2 | none | 2 |
| 30184 | base | `0x00000000000000000000000069ccc6724ee86868986c8605f286895ce7777777` | `0x589dedbd` q2 | none | 2 |
| 30320 | unichain | `0x00000000000000000000000069ccc6724ee86868986c8605f286895ce7777777` | `0x589dedbd` q2 | none | 2 |
| 30332 | sonic | `0x00000000000000000000000069ccc6724ee86868986c8605f286895ce7777777` | `0x589dedbd` q2 | none | 2 |
| 30367 | hyperliquid | `0x00000000000000000000000069ccc6724ee86868986c8605f286895ce7777777` | `0x589dedbd` q2 | none | 2 |
| 30390 | monad | `0x00000000000000000000000069ccc6724ee86868986c8605f286895ce7777777` | `0x589dedbd` q2 | none | 2 |

### OneMoneyMintBurnOFTAdapter `0x82745c4c9810ccd5ba83d77c983670363d21b4b1`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30461 | onemoney | `0x0000000000000000000000008881afba11d1e535055dc9425b077d7eafe088a8` | `0x373a6e5c` q1, `0x589dedbd` q2 | 1 of 2: `0x3a4636e9` q1, `0x58249a2e` q1 | 4 |

### SefosOFT `0xb984cddb5ed31e9e30b033726cd6602e87a6279f`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30184 | base | `0x000000000000000000000000b984cddb5ed31e9e30b033726cd6602e87a6279f` | `0x589dedbd` q2, `0xd56e4eab` q2 | none | 4 |

### ShareOFT `0xc6b1f32a4eca94fe8d39a4fc948001147c2ae345`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30110 | arbitrum | `0x000000000000000000000000f9aea09a593f83829db2fd487ea847da8c64e4a0` | `0x589dedbd` q2, `0xc9ca319f` q3 | none | 5 |
| 30367 | hyperliquid | `0x000000000000000000000000a1c3fb3f648b0c143d0bc5957c894766d9c9e434` | `0x589dedbd` q2, `0xc9ca319f` q3 | none | 5 |

### VaultToken `0xd3441df8f6400f00ddea78e5d34dd32e3850438e`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30184 | base | `0x000000000000000000000000972d1c6c86907e404e204ba360fdb8d4dae8c7ac` | none | 2 of 3: `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | 2 |

### WBTCOFT `0x545f0c651652f202a61c156e5a0845dead138d4e`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30500 | starknet | `0x0669cb33f644c166ec953163f28e73c30b44ebe59ca738847deb129d3166920d` | `0xc9ca319f` q3 | 1 of 2: `0x589dedbd` q2, `0xa59ba433` q1 | 4 |

### ZeitFiShareOFT `0xead3dde48c04ccc32dc8d0b74dc961ce237b3ca1`
| eid | chain | peer | required verifiers | optional | keys |
|---:|---|---|---|---|---:|
| 30109 | polygon | `0x0000000000000000000000008f389ac2373bd42d17dfe62bb9410f9196de3ac4` | `0x38027580` q2, `0x589dedbd` q2, `0xa4fe5a5b` q1, `0xa59ba433` q1 | none | 6 |

## Peers and lockboxes

Every EVM peer's `token()` and its balance of that token, read on the peer's chain; a peer whose `token()` is itself burns and mints, one whose `token()` is another contract holding it is a lockbox. A lockbox's `lzReceive` as its endpoint pays all it holds and refuses one unit more, another sender and any other caller.

| app | chain (eid) | peer | reading |
|---|---|---|---|
| AeonOFT | base (30184) | `0xa46818964e4fe610f377fa46546e9f595201a849` | burn and mint (`token()` is the peer itself), balance 0 |
| AeonOFT | bsc (30102) | `0xfd77a1413898957adb02c3b10188c61427214bf1` | lockbox: holds 10,000,002 AEONTEST (`0x9a66216acdff4709c8ca9c84f3d0031421cf3472`, 8 decimals); owner `0x5c188f29bcb439f3462ce8f9e36c409a10d227e3`; peer back to Ethereum; pays all it locks; its owner can clear the peer for Ethereum |
| CethRemoteOFT | robinhood (30416) | `0x53b91b8fc9948c947be42784155a32d78302ffff` | lockbox: holds 222 cETH (`0x2b2d67b6524f2b51497d39b122c3f847ec5ee161`, "Custom Ethereum", 18 decimals); owner `0x29ea5e64237eeea0b7a10b3013955b5990a77a53`; peer back to Ethereum; pays all it locks; its owner cannot clear the peer for Ethereum: setPeer reverts with "Peer frozen or invalid" |
| CreatorShareOFT | base (30184) | `0xe7e44b29e966e3f77ef491fef0f663573fd74626` | burn and mint (`token()` is the peer itself), balance 0 |
| FUSDDirect | arbitrum (30110) | `0x45ca451066e9c9d8434cc1f11588ef34d70f11e7` | burn and mint (`token()` is the peer itself), balance 0 |
| GomeOFT | arbitrum (30110), base (30184) | `0xa9ad92b1116cc8dfc8f3fc0f7bdc27f00bfacbfe` | burn and mint (`token()` is the peer itself), balance 0 |
| omniDRAGON | bsc, avalanche, arbitrum, base, unichain, sonic, hyperliquid, monad | `0x69ccc6724ee86868986c8605f286895ce7777777` | burn and mint (`token()` is the peer itself), balance 0 on each |
| OneMoneyMintBurnOFTAdapter | onemoney (30461) | `0x8881afba11d1e535055dc9425b077d7eafe088a8` | burn and mint (`token()` is the peer itself); 835.179247 1MNT sit at the token contract, not in a lockbox |
| SefosOFT | base (30184) | `0xb984cddb5ed31e9e30b033726cd6602e87a6279f` | burn and mint (`token()` is the peer itself), balance 0 |
| ShareOFT | arbitrum (30110) | `0xf9aea09a593f83829db2fd487ea847da8c64e4a0` | burn and mint (`token()` is the peer itself), balance 0 |
| ShareOFT | hyperliquid (30367) | `0xa1c3fb3f648b0c143d0bc5957c894766d9c9e434` | lockbox: holds 0.463102 Share (`0xe1591c74e3bafae0a34f740bb49f412f2e9fbc19`, symbol s, 18 decimals); owner `0x5b6c34ab7cc996790511d3d83cc78a1fad3b996f`; peer back to Ethereum; pays all it locks; its owner can clear the peer for Ethereum |
| VaultToken | base (30184) | `0x972d1c6c86907e404e204ba360fdb8d4dae8c7ac` | burn and mint (`token()` is the peer itself), balance 0 |
| WBTCOFT | starknet (30500) | `0x0669cb33f644c166ec953163f28e73c30b44ebe59ca738847deb129d3166920d` | the peer is on Starknet, not read: no public Starknet RPC answered; the Ethereum token is TEST with supply 1 |
| ZeitFiShareOFT | polygon (30109) | `0x8f389ac2373bd42d17dfe62bb9410f9196de3ac4` | `token()` is MULTI `0x06256a076fb7231969eb34fa6780f0b41e5adeae`, balance 0; its `lzReceive` pays all it holds (0) and refuses one unit more; its owner can clear the peer for Ethereum |

## The outbound send from Ethereum

On Ethereum, a test account with the token balance and the fee given by state override quotes and sends to the peer chain.

| app | destination (eid) | amount | result |
|---|---|---:|---|
| AeonOFT | bsc (30102) | 10,000,002 AEONTEST | SENT, fee 0.00099250 ETH |
| CethRemoteOFT | robinhood (30416) | 222 cETH | SENT, fee 0.00036796 ETH |
| ShareOFT | hyperliquid (30367) | 0.463102 vShare | SENT, fee 0.00033498 ETH |

A forged mint on Ethereum can be sent back to release what the lockbox holds on BNB Chain (AeonOFT), Robinhood Chain (CethRemoteOFT) and Hyperliquid (ShareOFT).

## What each token holds on Ethereum

At block 26,740,000 each of the twelve holds 0 ETH and 0 of the priced tokens in `tools/tokens.json`; `value.usd` is $0 for all twelve.
