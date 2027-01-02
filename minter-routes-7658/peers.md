# Peers on other chains of the eighteen LayerZero v2 minters of #7658

Read on 2 January 2027 for the eighteen cards of #7640 (batch 46 of #6611): the Ethereum state is at block 26,740,000; the peer chains are at their own state of that day. The Ethereum token's `peers(eid)` and its routes are in `routes.txt`.

Each peer below was read with `token()`, `balanceOf(peer)` and `symbol()` on the peer chain. A peer whose `token()` is itself is an OFT token that burns on send and mints on receive, so it holds nothing for the Ethereum token to release. A peer whose `token()` is another token holds that token at its own address: it is an adapter (lock/unlock), and a genuine return message from the Ethereum token unlocks its balance to the sender.

## Peers that burn and mint (`token()` is the peer itself)

| Card | eid | Chain | Peer | Own balance |
|---|---|---|---|---|
| abraoftupgradeable-3577d33f-dvn-mint | 30362 | bera-mainnet | `0xc13e0ef9ed2526d7bd03d81df72284f489962e45` | 0  |
| dcnteth-96f30519-dvn-mint | 30102 | bsc-mainnet | `0x92977dd9c96c24bb4118992e6acaa5b5fb5076b9` | 0  |
| dcnteth-96f30519-dvn-mint | 30109 | polygon-mainnet | `0x46988d12b2bde2e92a4726f1186f2a67ac00ef4a` | 0  |
| dcnteth-96f30519-dvn-mint | 30110 | arbitrum-mainnet | `0xe42e70881ee9277fa3f2dbb1f23eb38d12de2f9a` | 0  |
| dcnteth-96f30519-dvn-mint | 30111 | optimism-mainnet | `0xefa4486cf8ebae3137f1b5445808445d28a8511e` | 0  |
| dcnteth-96f30519-dvn-mint | 30145 | gnosis-mainnet | `0x1709b7dfcd7204015fb18c43efead543ade43054` | 0  |
| dcnteth-96f30519-dvn-mint | 30175 | nova-mainnet | `0x1709b7dfcd7204015fb18c43efead543ade43054` | 0  |
| dcnteth-96f30519-dvn-mint | 30181 | mantle-mainnet | `0x0852123795bc6aef3a3eb0212ded01607f9c58a5` | 0  |
| dcnteth-96f30519-dvn-mint | 30184 | base-mainnet | `0xee36f22e552182faa608443d7e9cb4bbf9f4f83a` | 0  |
| dcnteth-96f30519-dvn-mint | 30260 | mode-mainnet | `0x57cb483a4369b79eeb446487e8b36b268d9ce58b` | 0  |
| equocoin-0138f584-dvn-mint | 30102 | bsc-mainnet | `0x02372101785e4313ef2d0f382a3fffd993ba41e9` | 0  |
| equocoin-0138f584-dvn-mint | 30110 | arbitrum-mainnet | `0x02372101785e4313ef2d0f382a3fffd993ba41e9` | 0  |
| equocoin-0138f584-dvn-mint | 30184 | base-mainnet | `0x0cd2c0c39845f528cb1dc1315fcc33c458107be9` | 0  |
| equocoin-0138f584-dvn-mint | 30320 | unichain-mainnet | `0x0cc55cea0ff2bbace0fa5b71f51a151ed048d7e9` | 0  |
| equocoin-0138f584-dvn-mint | 30367 | hyperliquid-mainnet | `0x0cc55cea0ff2bbace0fa5b71f51a151ed048d7e9` | 0  |
| equocoin-0138f584-dvn-mint | 30390 | monad-mainnet | `0x0cc55cea0ff2bbace0fa5b71f51a151ed048d7e9` | 0  |
| equocoin-0138f584-dvn-mint | 30398 | megaeth-mainnet | `0x0138f584d015f4d21c9a6dd0bd7535be2de38fe9` | 0  |
| kbtc-9356f6d9-dvn-mint | 30102 | bsc-mainnet | `0x9356f6d95b8e109f4b7ce3e49d672967d3b48383` | 0  |
| kbtc-9356f6d9-dvn-mint | 30181 | mantle-mainnet | `0x9356f6d95b8e109f4b7ce3e49d672967d3b48383` | 0  |
| l7ltoken-ea46bf7f-dvn-mint | 30109 | polygon-mainnet | `0x84a431bd2c958414b2e316cedd9f85993ace5000` | 4572416718100000000000  |
| leadbtc-7cb8a5ab-dvn-mint | 30102 | bsc-mainnet | `0x7cb8a5abf019983ed053484d5ad17f96fec56f28` | 0  |
| omnidragon-69821ffa-dvn-mint | 30106 | avalanche-mainnet | `0x69821ffa2312253209fdabb3d84f034b697e7777` | 0  |
| omnidragon-69821ffa-dvn-mint | 30110 | arbitrum-mainnet | `0x69821ffa2312253209fdabb3d84f034b697e7777` | 0  |
| omnidragon-69821ffa-dvn-mint | 30184 | base-mainnet | `0x69821ffa2312253209fdabb3d84f034b697e7777` | 0  |
| omnidragon-69821ffa-dvn-mint | 30332 | sonic-mainnet | `0x69821ffa2312253209fdabb3d84f034b697e7777` | 578472803052220454231  |
| ushtokenv2-0e88d95e-dvn-mint | 30106 | avalanche-mainnet | `0x0e88d95e7fc07004d0ac8304f840b0872d432d84` | 0  |
| zerobase-4ec99446-dvn-mint | 30102 | bsc-mainnet | `0x4ec9944631961329b0590529d3c55856e8777777` | 0  |
| zerobase-4ec99446-dvn-mint | 30184 | base-mainnet | `0x4ec9944631961329b0590529d3c55856e8777777` | 0  |
| zerobase-70852402-dvn-mint | 30102 | bsc-mainnet | `0x6cafcccb66f3a643dfd9bf9408e4248633777777` | 0  |
| zerobase-70852402-dvn-mint | 30184 | base-mainnet | `0x69804fa4249e83ecb852ecf272ce666b69777777` | 0  |

The balance at a burn-and-mint peer's own address is a plain token balance the receive path does not pay out; it is not escrow (the token mints to the recipient).

## Peers that hold originals (adapters)

| Card | eid | Chain | Peer | Token held | Balance held | Adapter owner | Peer set for Ethereum (30101) |
|---|---|---|---|---|---|---|---|
| abraoftupgradeable-3577d33f-dvn-mint | 30110 | arbitrum-mainnet | `0x025b71fa801f51cfb9299886de188853b4161c21` | `0x19595e8364644f038bdda1d099820654900c3042` (bSPELL) | 103.000000 | `0xa71a021ef66b03e45e0d85590432dfcfa1b7174c` | `0x3577d33fe93befdfab0fce855784549d6b7eae43` |
| bridgedtokenoftadapter-87f7d109-dvn-mint | 30214 | scroll-mainnet | `0xceb14e3b0ba7b3a163efbf46adb44f53e5bffc21` | `0xcb14bcdf6cd483665d10dfd6f87d908996c7f922` (sUSX) | 0.100000 | `0xb6af812ee71acb24d3e2f978920517f4ae5f31b2` | `0x87f7d109664e85abc5a13aa5c748404a59753088` |
| ethereumtokenoft-49edc0fa-dvn-mint | 30102 | bsc-mainnet | `0xa4333c39b6e2779bf7ae286bc4f91e0dc6e199c3` | `0x49edc0fa13e650bc430d8bc23e4aac6323b4f235` (BBLP) | 998,640.995894 | `0x45317795a45496d6f655c950552fd5fb6c2166f1` | `0x49edc0fa13e650bc430d8bc23e4aac6323b4f235` |
| myoft-ca864370-dvn-mint | 30302 | peaq-mainnet | `0xcf426bc4fb42fe4f32e1cae104abaff3e739b558` | `0xe2544945c48da18fe7583e1cbc777749f752709a` (TKN) | 100.000000 | `0x4767158106e28985890b0556252131998d03ada5` | `0xca86437086a5bffe9ec1b5165122b4fca8735f56` |
| ofttoken18-d903ee77-dvn-mint | 30184 | base-mainnet | `0x591382db5d153be499e9b9694b4fb43530f2fee7` | `0x4200000000000000000000000000000000000006` (WETH) | 0.010000 | `0x62c004a89edbd7becbdf54e14779b7e7f5b390f7` | `0xd903ee77c30d435f0d833b084ed878ea0f85737e` |
| trustoft-07da3391-dvn-mint | 30184 | base-mainnet | `0x21b40248da8e09afe934d67671091a8bb24c56a1` | `0x6cd905df2ed214b22e0d48ff17cd4200c1c6d8a3` (TRUST) | 0.000000 | `0xa28d4aaca48be54824da53a19b05121de71ef480` | `0x0000000000000000000000000000000000000000` |
| wnapeoft-692d063a-dvn-mint | 30312 | ape-mainnet | `0x28fb83c219ecb350ddb6a745829433a3374573f8` | `0x692d063ac2daa22e4b830f62bb8f19d8be39b1b4` (wnAPE) | 11.000000 | `0xf443ee309ad0b5e02f8fa565a0f2549d0b7cbd27` | `0x692d063ac2daa22e4b830f62bb8f19d8be39b1b4` |
| zeitfishareoft-903298e3-dvn-mint | 30109 | polygon-mainnet | `0x0cf6b21c05f81f1780875930d8a3d83dd18b96f6` | `0x17a767d96f826f2e5acfa09d5280079a37618a92` (TRA) | 9.544609 | `0x7b7881a3ca9de3d8e3b618b8476fe74265525161` | `0x903298e39a68e5783fd1780470aec790a018519d` |
| zeitfishareoft-922f6a13-dvn-mint | 30109 | polygon-mainnet | `0x712af7d2635817fd1a891072da30da07ce19996f` | `0x89feb84a9e4686ec2e6cc4c779c4be6dbf0f6dbe` (ECON) | 0.000000 | `0x1edb4bdab397ae6a980a165a6790aa90755d3c7b` | `0x922f6a134af43269bd9cd43d458cac0dcbbdda80` |

Every adapter above has its `peers(30101)` set to the Ethereum token except trustoft-07da3391's Base peer `0x21b40248`, whose `peers(30101)` is zero: it accepts no message from Ethereum. Each adapter's balance is small or unpriced, under $1 million, so no card's `value.basis` is `escrow`.

## How to repeat

- Ethereum: `routes.txt` lists every route of each token; the peers here are the same peer addresses.
- Peer chains: call `token()` and `balanceOf(peer)` at the peer, and `peers(30101)` and `owner()` at the adapter. The chain ids are LayerZero's v2 ids (`eids.json`, from LayerZero's published deployments metadata).
