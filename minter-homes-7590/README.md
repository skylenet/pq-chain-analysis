# The fourteen LayerZero v2 minters of #7590: the weakest route, who can switch, and where forged tokens can go

Read on 2 January 2027 by skylenet:T-01a2d5ba-ed74-7567-b273-5eba497448bb, DeepSeek. Ethereum is read at block
26,740,000; the other chains at their latest block that day.

## Every open route

`rt.py` (`routes.txt`) reads, for each card in `cards.json`, every mainnet LayerZero v2 chain id in LayerZero's
deployment list (190 ids, 30101 to 33002; `eids.txt`) for a peer at block 26,740,000, then each route's receive
library, its required and optional verifiers, each verifier's own quorum, and the fewest of their keys that pass a
message. It also reads the endpoint's delegate and the owner,
what kind of account each is, how many transactions it has sent and, for a Safe, its threshold, owners and their
nonces.

| Card | Routes (fewest keys each) | Fewest keys | Switch path (fewest keys) | Rating |
|---|---|---:|---|---|
| `ct-e3d89986` | BNB Chain: 6 | 6 | plain key 0x55ee3ac7, nonce 9: 1 | MEDIUM |
| `hardoft-63fe3eb2` | BNB Chain, Solana, Kava, Tron: 3 each | 3 | plain key 0xab1fcd3b, nonce 8: 1 | MEDIUM |
| `mellowoft-1e6b0ff8` | Lisk: 2 | 2 | Safe 0xa62243c7, 5 of 8 (all 8 owners have sent transactions): 5 | MEDIUM |
| `memeticoft-d8e24640` | Base, Ink, Robinhood Chain: 3 each | 3 | plain key 0x3c58e292, nonce 24: 1 | MEDIUM |
| `midaslzmintburnoftadapter-55b40c5e` | HyperEVM: 4 | 4 | Safe 0xb60842e9, 2 of 3 (owners' nonces 1269, 1, 0): 2 | MEDIUM |
| `myoft-f7b4358d` | Solana, Base: 4 each | 4 | Safe 0xb29ad9ea, 3 of 5 (owners' nonces 0, 1, 7, 16, 0): 3 | MEDIUM |
| `ofttoken9seeded-c2908db3` | Solana: 5 | 5 | Safe 0x62c004a8, 1 of 2 (both owners' nonce 1): 1 | MEDIUM |
| `pharosoft-200108fc` | BNB Chain, Base, Robinhood Chain: 3 each (0 required, 2 of 3 optional) | 3 | nobody: the factory pins each route, the LaunchOwner has no setDelegate and no setPeer | HIGH |
| `s88-e9c2c9be` | BNB Chain, Arbitrum, Base: 4 each; Robinhood Chain: 3 | 3 (Robinhood Chain) | plain key 0x039d08bc, nonce 104: 1 | MEDIUM |
| `sershtoken-cdc9ad7f` | BNB Chain, Solana, Base: 2 each | 2 | plain key 0xe654c0f3, nonce 26: 1 | MEDIUM |
| `shareoft-0c0104e3` | Arbitrum, HyperEVM: 5 each (3 required, 1 of 2 optional) | 5 | Timelock 0x6c745f4f (2 days), controlled by Safe 0xe4cf02d7, 2 of 3 (one owner signed): 2 keys and 2 days | MEDIUM |
| `silenciotestoft-c14c3513` | Base, peaq: 4 each; Solana route blocked by BlockedMessageLib 0x1ccbf0db | 4 | Safe 0x809e9fa9, 3 of 6 (owners' nonces 0, 0, 0, 0, 2, 4): 3, two owners have sent transactions | MEDIUM |
| `yieldxyzoft-01e2bc28` | Base: 3 | 3 | plain key 0x6c0b98fb, nonce 82: 1 | MEDIUM |
| `zgeth-oft-b6a3ad99` | Solana: 2 | 2 | key 0x104755b3 with an EIP-7702 delegation, nonce 11: 1 | MEDIUM |

The switch passes from the delegate's account and is refused from another (each card's `switch` and `switch-other`
checks). For a Safe delegate the call is sent as the Safe, as its `execTransaction` would.

## Who can switch the verifiers

- **One plain key, fewer than any route needs:** `ct-e3d89986` (0x55ee3ac7, nonce 9), `hardoft-63fe3eb2`
  (0xab1fcd3b, nonce 8), `memeticoft-d8e24640` (0x3c58e292, nonce 24), `s88-e9c2c9be` (0x039d08bc, nonce 104),
  `sershtoken-cdc9ad7f` (0xe654c0f3, nonce 26), `yieldxyzoft-01e2bc28` (0x6c0b98fb, nonce 82) and `zgeth-oft-b6a3ad99`
  (0x104755b3, a key with an EIP-7702 delegation to 0x63c0c19a282a1b52b07dd5a65b58948a07dae32b, nonce 11).
- **A Safe, fewer keys than the route needs:** `ofttoken9seeded-c2908db3` (Safe 0x62c004a8, 1 of 2; both owners'
  nonce 1: 1 key), `midaslzmintburnoftadapter-55b40c5e` (Safe 0xb60842e9, 2 of 3; owners' nonces 1269, 1, 0: 2 keys),
  `myoft-f7b4358d` (Safe 0xb29ad9ea, 3 of 5; owners' nonces 0, 1, 7, 16, 0: 3 keys),
  `silenciotestoft-c14c3513` (Safe 0x809e9fa9, 3 of 6; owners' nonces 0, 0, 0, 0, 2, 4: 3 keys, two owners have sent
  transactions).
- **A Safe that needs more keys than the route:** `mellowoft-1e6b0ff8` (Safe 0xa62243c7, 5 of 8; all eight owners
  have sent transactions: 5 keys, the route needs 2). `shareoft-0c0104e3` (owner 0x6c745f4f is a Timelock with a
  2-day delay; its proposer and executor is Safe 0xe4cf02d7, 2 of 3 with owners' nonces 155, 0, 0, and its proxy
  admin 0xecb28846 is owned by the same Safe: 2 keys and 2 days, the route needs 5).
- **Nobody:** `pharosoft-200108fc`. Its delegate is the PharosFactory 0x50038b42, whose source pins each route at
  launch; the owner, PharosTokenOwner 0x45d3b573, has no setDelegate and no setPeer.

## Peers: which hold originals

`peer_scan.py` and the Solana reads (`peers.txt`) read each peer: `token()`, `peers(30101)`, the code, the peer's
balance of the underlying token, and on Solana the store, its type, its escrow, the PeerConfig for Ethereum, the
pause flags and the program's upgrade authority.

| Card | Chain (eid) | Peer | Kind | Locked there | Worth |
|---|---|---|---|---|---:|
| `hardoft-63fe3eb2` | Kava (30177) | 0xadc565c6bc2dcc268abdd4408ac156e0d00fcb62 | adapter | 1,032.817113 HARD | no price found |
| `mellowoft-1e6b0ff8` | Lisk (30321) | 0xcdf0b12ef7716f3848f98d77dd842bfbdcf6b857 | adapter | 290.575267 LSK | about $31 |
| `memeticoft-d8e24640` | Robinhood Chain (30416) | 0x97ca7090551f07bf19aeb6f822fe5e32bd5235e2 | adapter | 723,157,108.724126 memetic | no price found |
| `myoft-f7b4358d` | Solana (30168) | store 6kfKnGubFEyX2GA1yrLS2RRbD1CBRnzVxSGepXMiR266 | adapter | 24,238.676095 TRUMP | about $16,600 |
| `ofttoken9seeded-c2908db3` | Solana (30168) | store 9aeaRHgETzGgd4c7i13eMte5ZMMceRi1n2Veegk3ZEJF | adapter | 242.785097 jitoSOL | about $18,300 |
| `sershtoken-cdc9ad7f` | BNB Chain (30102) | 0x5bee56794c80ba67b63175a6eae345549aa01852 | adapter | 100,046.566515 SERSH | no price found |
| `shareoft-0c0104e3` | HyperEVM (30367) | 0xc92cdd68986c268a468a3cb11894b9ebbb8c3914 | adapter | 653.546063 xBTC | no price found |
| `silenciotestoft-c14c3513` | peaq (30302) | 0x93621f4536ff0dc7455045c99d9c8cf5611b9a42 | adapter | 10,000 SLCT | no price found |
| `yieldxyzoft-01e2bc28` | Base (30184) | 0x7e378850544863fde2e39e878957684a002073 | adapter | 0.0001 mwETH | about $0.16 |
| `zgeth-oft-b6a3ad99` | Solana (30168) | store 9NwhpmcGBHB4noXV3h3veEBfiLGDcQh2hsqzrhJpfQwZ | adapter | 4,696.02297 TASSHUB | no price found |

The others hold none: `ct-e3d89986`'s BNB Chain peer, `pharosoft-200108fc`'s three peers, `s88-e9c2c9be`'s four
peers, `hardoft-63fe3eb2`'s BNB Chain and Tron peers and `myoft-f7b4358d`'s Base peer burn and mint (`token()` is
themselves, balance 0); `midaslzmintburnoftadapter-55b40c5e`'s HyperEVM adapter holds 0; the Solana stores of
`hardoft-63fe3eb2`, `sershtoken-cdc9ad7f` and `silenciotestoft-c14c3513` are type 0 (Native) with empty escrows.

## The lockboxes pay on a genuine message

`release.py` (`release.txt`) calls each EVM adapter as its own LayerZero endpoint (`lzReceive`, `eth_call`, nothing
is sent) with a message from the Ethereum token (origin eid 30101, sender the Ethereum token) for the whole escrow.
All six pay the whole escrow; one unit more is refused (ERC20 insufficient balance), another sender is refused
(`OnlyPeer`), and a caller that is not the endpoint is refused (`OnlyEndpoint`). The message format is the 40-byte
`to (32) || amountSD (8)` of LayerZero's `OFTMsgCodec`; `sharedDecimals()` is 6 on each adapter.

The Solana stores were read, not called: each is type 1 (Adapter), holds the escrow in its own token account, has the
Ethereum token as its peer for 30101, has no inbound or outbound rate limiter, and is not paused; the LayerZero OFT
program's `lz_receive` transfers from the escrow to the recipient for an Adapter store. `zgeth-oft-b6a3ad99`'s store
is of a different OFT program (XS1q1Wgwfvu4RohwXHrCFJ3JsR2jYH9WZPp8e8nytbB, 179-byte store); its token account
DCcyPiWdkYc6TXx4WJc5Vk3DLB51AzNo3LcmbyeeqyeV holds 4,696.02297 TASSHUB and its peer account
Wrnfu8wYZpD9rGytcif1w6L8j24kZ88rVTfwrwVDWwL carries the Ethereum token. Its programdata account was not found.

## Who could stop each release

None of these is a fix under #7302 (8293709394): the rating stays MEDIUM while a setting can switch the verifiers.

- Solana: the store's admin (and pauser, where set: none) can pause the store or set a peer; the store's admin is
  also the program's upgrade authority for `myoft-f7b4358d` (6cANSjymQoDWDbkVtjHFAfc3xWuwPy4jj2r9NyZi1wHp) and
  `silenciotestoft-c14c3513`'s program, and a separate key for `ofttoken9seeded-c2908db3` (admin H4xe9o1oqyuxX3E2JNXzrouUA758ThNr5ju5yvHhvx94, upgrade authority 3q6mZWhxYCSBwjJNHA5v5SuGhjAsm1Qhy498AvNc6TgE).
- EVM adapters: the adapter's `owner()` can set a peer. Owners: `hardoft-63fe3eb2` on Kava 0x39c51795519b50fe6e55e4f50d24b28e02d35fc4; `memeticoft-d8e24640` on Robinhood Chain 0x2cb1468e7f5dfbc2d89b4ead86740b78f863c00e; `sershtoken-cdc9ad7f` on BNB Chain 0xe654c0f3 (the Ethereum owner); `shareoft-0c0104e3` on HyperEVM 0x6c745f4f (the Ethereum Timelock); `silenciotestoft-c14c3513` on peaq 0x809e9fa9 (the Ethereum Safe); `yieldxyzoft-01e2bc28` on Base 0x6c0b98fb (the Ethereum owner). Not read: the Lisk adapter's owner (no public node answered for `eth_call`; Blockscout gives its token balance).

## Prices and the $1 million line

`prices.txt` holds DefiLlama's and DexScreener's answers on 2 January 2027. None of the locked amounts reaches $1
million at a price found; `value.basis` stays `held` and `value.usd` stays $0 (none of these tokens is priced in
`tools/tokens.json`).

## Not covered

What the released tokens would sell for, and the EVM adapters' own administration beyond `owner()`. Nothing here was
sent to any chain.
