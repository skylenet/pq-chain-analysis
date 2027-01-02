# Solana peers of the fifteen Pangea launch tokens of #7568: twelve burn and mint, three lock originals

The fifteen Pangea launch-token cards of #7568 (filed in #7551) each set a Solana peer (eid 30168) that the EVM peer
record (`message-minters-below-34/peers.md`) did not read. The home-lockbox rule (#7302, census on 8293556573) makes a
minter CRITICAL when a peer locks originals that a genuine return message releases. This record reads those fifteen
peers: on Ethereum at block 26,740,000, and on Solana on 2 January 2027 (the stores at slots 488,998,193 to
488,998,251, finalized).

## What was read

- On Ethereum at block 26,740,000: `peers(30168)` on each token (the 32-byte value is the Solana pubkey, base58 in the
  table), and the `getUlnConfig` verifier settings of the four routes (read for the cards).
- On Solana: `getAccountInfo` of each peer store, of its token mint, of its token escrow, of the OFT program and of its
  ProgramData account; `getAccountInfo` of the PeerConfig account for Ethereum (eid 30101), derived under the OFT
  program with seeds `["Peer", store, 30101 big-endian]`.

All fifteen stores are owned by the OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`, whose ProgramData
account `281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn` has no upgrade authority (option tag 0): the program cannot be
changed. Its source is `nightcode112/pangea-solana-programs` at `917e622008e0170ac4f94258e9534829a6049011`:
`solana/oft/README.md` lines 3-6 (vendored from `LayerZero-Labs/devtools` at `4973ba8b`, deployed at the program
above), with Pangea's two patches (`solana/oft/PANGEA-PATCH.md`). The 223-byte store layout is LayerZero's `OFTStore`:
`oft_type` (offset 8), `ld2sd_rate` (9), `token_mint` (17), `token_escrow` (49), `endpoint_program` (81), `bump` (113),
`tvl_ld` (114), `admin` (122), `default_fee_bps` (154), `paused` (156), then the option tags of `pauser` and `unpauser`
(157 and 158, both 0 = none). The v3 store is 319 bytes (Pangea's `init_oft_v3`), with the same front fields.

On every store: `paused` is false, `pauser` and `unpauser` are none, `admin` is
`46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo`, and the PeerConfig for Ethereum (30101) has `peer_address` = the
Ethereum token (left-padded to 32 bytes), no inbound rate limiter, no outbound rate limiter and no fee.

| Card | Symbol | Ethereum token | Solana peer (eid 30168, 32 bytes) | OFT store | oft_type | token mint | token escrow | Escrow balance (tokens, 9 decimals) | tvl_ld (tokens) | Mint authority |
|---|---|---|---|---|---|---|---|---|---|---|
| `pangeaoft-0c550223` | DOGE | `0x0c550223aa2ad176ed8938ebf0522a5ae80926ea` | `0x119a82d05ead91036ccd90896653cb0d77d6af01ef358c69baa2dde56232e563` | `2Biai3ZYrquWerEqoegyT5PYyx6L1tzZxKomshChzANN` | 0 (Native) | `AvivwWrGwAnnTSV4L6MnpL8XKR6Su2PHubChdqe5W6ea` | `BWvZbzHEsYWQXiWN3cwpBV8e3C2AoXXHg6zrvvTDKXjq` | 19,999.999980 | 0.000000 | store |
| `pangeaoft-6983e5f1` | SHAMONDA | `0x6983e5f19ba1041b0760ef1c6b34e4217f2bb6ea` | `0xb2741dfb0d0f7b5bd950bd6b33132b4b21b3d3d1bd8823c84ecba215f56b9549` | `D1cGMfdZCHcVS9BXUJq8iHooYphVKLZ4piapkoCa9Gm6` | 0 (Native) | `5kM6isxhMgkYaTgFZ19aTCfD7qk8w1QhNHXRXmMK96ea` | `BtNpKKMSGqWLcXEgMBvh2Y3173MJFBMdZ6urypUwF7wM` | 2,157.351960 | 0.000000 | store |
| `pangeaoft-725a635c` | KIMCHI | `0x725a635c00f1303256a1c125a3776defa75496ea` | `0xca80b9ebe586cf81842154629da5d78cf81b199ad799de9543f267edb7ba8c48` | `EdVCfWCiZTLmveeuk3t35dQPKD8w6b1qmx1AAUabaCoh` | 0 (Native) | `3FBrjkYLajh2TderuSfSbm9qePtoPcVYobmJmuAXr6ea` | `Cg6XA47xonLmBF53DmBbp3BXaGvP84CaCgesyDdQ8Z11` | 3,871.746818 | 0.000000 | store |
| `pangeaoft-8885b32c` | 合一 | `0x8885b32c4b4c77d30920d2602ff807689717d6ea` | `0xee52894919be3d4844ecc1db13bd64229c33b779cf4cfd9c95929e5a73b01a93` | `H3K2bj7nN2km7gjpq5j7WocvST22yCR2hohipYB3W17G` | 0 (Native) | `56xUpGaR7R8TfBj9CdnQu39PrVYLiHSZakR4ZTR846ea` | `GAKzEWM6TrG6zwBxEdApX6gKeXWWAnBurnrgicJqTazB` | 11,290.403441 | 0.000000 | store |
| `pangeaoft-9b357281` | PANGEA | `0x9b3572811b1b1cd6912ba28ffb5dd18b394f16ea` | `0xe82c7982095459a4dabbca1733a49508a633c6c7b704191e1533464249f0c99f` | `GdJvL8D2eMg8NRDdwjE27sGTKjCp9KSJGW1VozZGGUZC` | 0 (Native) | `3zM7hsQcBVe8Fsdh3rqyuuESeKHFZXdA3q1RkZkJr6ea` | `HLPgYrNNCbwKLbwRZXw2H7zKJmkLriTa1kj5yyDKZJYQ` | 17,848.601137 | 0.000000 | store |
| `pangeaoft-a26bca95` | PUMPERS | `0xa26bca95296db57dbab364bd95ef4959ded326ea` | `0xee7d0d3861848ac63766254fccb087247dac741181fa62c5bd822b0563687529` | `H3xdSr6SGmNvDWjcKpywMcjQvDiGCvJKTyoU4qsfsz1v` | 0 (Native) | `2irK9QLUEwUu1dQS3Dcp7ZSnTSf4TWnCz4pedgJqf6ea` | `GRsLTkxiTqpn5wxA44ScSuXk7Qx4gHfJxZJoa5ANyTrR` | 16,213.736467 | 0.000000 | store |
| `pangeaoft-da8fd63b` | GONDWANA | `0xda8fd63b865ecb3bc9068bf62055bdde0efc86ea` | `0xf9dd002e300bfb0e80697218f64991c2cfdd81f08c8b235e28d5b312e7e050a1` | `HpMyK4YczUvhwMMf7aRBzfWnBF4ihWdDrpLybJXgSqxL` | 0 (Native) | `Bz6MQrmfwJdW1YtbUnnRG5Xy2vUHf73dE7vRVg1SY6ea` | `1yomq845uT1d1qzCK7VEeA18Sh8ZZqt8GCHUyQ14Qoc` | 17,031.673114 | 0.000000 | store |
| `pangeaoft-ed5c03b3` | test | `0xed5c03b3c70564e9fd8e794dc77840adece5c6ea` | `0x7c3b7e31a0584d7b783024ddab6d7c3ab04da5ea5e83151cb58aade44d0fb6e5` | `9MxAtB2QFDZgY94fZDKtJ82taxPm15CssVcamN83oSig` | 0 (Native) | `AN3vHhVsaanNtsMjFb96guQNB26Ymn1oitmbdykJw6ea` | `tvRtGcnsfiPRZDxYNSn3e2VKFdGxfLRKLVtgTQZCNVd` | 0.000000 | 0.000000 | store |
| `pangeaoftv2-4dd71ebe` | BOYCOTT | `0x4dd71ebe1798c82b0c5cab3e7e720b97059b16ea` | `0xe114b79c1b8c54b7d5dbd119479db2f22fbacf8044be8a7a960f6507c2da1a57` | `G9d4A4AqQwZcfEiTiHeVcBdkdfVPaAAJwc6hDvGaSqEE` | 0 (Native) | `4Wf5QTDKovtUZmXczzAbu2VwdbM5Cd68tBQqQo4cQ6ea` | `QA3fXa7WKoMbBkPfD9dZ2od7Bw5XoXxqzN5S2UySZSu` | 9,801.586896 | 0.000000 | store |
| `pangeaoftv2-5cd88739` | ONE | `0x5cd887394e2ebf6d1725dac0663242326b3a06ea` | `0xc3e5f8e65aa56f9f68dec5c8de356d6407b7e9ffba04cad7f60f44fb56443004` | `EBhtbxDZLpeSUxyqDXZ123ChzbyuWM8Y4QBm1PnQKdh5` | 0 (Native) | `5o7uejDdHV5ZpkP4gDGqzV9qvqJwyMJrDcQGKuN8N6ea` | `8apCDKnVTkCaubS5nMXCBsJ2XbFaqZTQPqoDPJAnQdhB` | 0.000000 | 0.000000 | store |
| `pangeaoftv2-6aebb01b` | PANGR | `0x6aebb01b25c0da6109aee4fffbc2bb0844a1a6ea` | `0x0939132fcd3a16ad5b9a7084ac3788894e3c60acfad33c5567a60612d8fa85a8` | `d19WLpmv3eKJaJ78nxiYFY3nPbVHCKRi5GXoLsJZnKq` | 1 (Adapter) | `DmvHf2NrfFZu8LCKL19jjKSBUV2UCiYWqpAjogRvC6ea` | `DgydouzFU6934AX72H7gLqqjZKCnWG1oTsGzVuFwGafy` | 790,480,694.548559 | 790,453,006.086094 | none |
| `pangeaoftv2-b22fe4f6` | GINNAN | `0xb22fe4f6451bd508cffd334988ca12a2083806ea` | `0x34031e631514ecd737fc6c7b6dcec6a2d08c894d05c1cc870d2671bc94dd61e4` | `4W2xbKPXzoqXWamfbvrSgoawCA5h2y6Qm6ge9PnpY6SX` | 1 (Adapter) | `AAsitViF4W5Kom5hRRxqvziMNiJU6QHGY9VSyot6C6ea` | `Gwgyee1bZB2qWLpHmU8HbxWeoKdhTuimjJReFDhWPrZq` | 816,134,703.823062 | 816,134,703.823062 | none |
| `pangeaoftv2-cefc9156` | WOJAK | `0xcefc9156fee95a46f6611000f233e0baa83a86ea` | `0x48e7f0e7fea9e3ac8ba645776e65a46fb97b242dc620a99ec89a3d5267a3ab4f` | `5ubV5Qw9amMrbnGkwBuyeqRPma3c4D5HowSQ4Kqucozv` | 1 (Adapter) | `3oHppMh2YjeboBqVPARdM5fPYy2mqmk5RCLCNPQWX6ea` | `28tHAdvU44JrEEq799m1GDzmmkmYTU2qbrStoeqzXWKy` | 805,942,464.778281 | 805,921,866.357765 | none |
| `pangeaoftv2-e7f96458` | BOYCOTT | `0xe7f96458302a4c8f06b7a510657d55ad5baef6ea` | `0xdb9a00878a26c1697d9876fcc2c7f20512053430b1c22e942ac56c07c8f58816` | `FnEVByEiQ4tcRfu5pyEGqLMiNnMgHTatQLpZ2u7YLEvR` | 0 (Native) | `HJEAopkjnmQ6SJwqdV1r5Z5yo83yv1swUrLadq6sw6ea` | `AurYhpwGkseSQzTpao9dgF8WpTabFgkJwspWtFjf7ked` | 9,470.132266 | 0.000000 | store |
| `pangeaoftv3-c6810b68` | ELON | `0xc6810b687efb447e7db4ae82924d82a4306a76ea` | `0xfda6c1be225ea3e5a0d4ab4a1834008bd96799c7bd4cadf7f58fe56e4847657c` | `J59dRvkC78t5oyiPYHsmcwo5t5od5GwN6EMhqaLiFAwV` | 0 (Native) | `BNoyDSASULDEuDynue26j88gSvM4DmJjbBacLdtfb6ea` | `6X9Cc6nbZX3HycHbzzgKSyEW7QjNmMWZHcX9nrydN4MR` | 62,677.625639 | 0.000000 | store |

## Twelve Native stores: burn and mint, no lockbox

Twelve stores are `oft_type` 0 (Native): on an inbound message the OFT program mints new Solana tokens to the
recipient (`solana/oft/programs/oft/src/instructions/lz_receive.rs` lines 161-185), and on send it burns them. Their
mint authority is the store itself, their `tvl_ld` is 0, and their escrow holds only fees (the balances in the table).
No Solana peer locks originals, so the home-lockbox rule does not apply: `pangeaoft-0c550223`, `pangeaoft-6983e5f1`,
`pangeaoft-725a635c`, `pangeaoft-8885b32c`, `pangeaoft-9b357281`, `pangeaoft-a26bca95`, `pangeaoft-da8fd63b`,
`pangeaoft-ed5c03b3`, `pangeaoftv2-4dd71ebe`, `pangeaoftv2-5cd88739`, `pangeaoftv2-e7f96458` and
`pangeaoftv3-c6810b68` stay HIGH.

## Three Adapter stores: the Solana peer locks originals

Three stores are `oft_type` 1 (Adapter): `pangeaoftv2-6aebb01b` (PANGR), `pangeaoftv2-b22fe4f6` (GINNAN) and
`pangeaoftv2-cefc9156` (WOJAK). Each escrows an existing SPL token whose mint has no authority (fixed supply), and
`tvl_ld` is the amount locked that an arrival releases:

- `pangeaoftv2-6aebb01b`: escrow `DgydouzFU6934AX72H7gLqqjZKCnWG1oTsGzVuFwGafy` holds 790,480,694.548559 PANGR; `tvl_ld`
  790,453,006.086094 (the difference, 27,688.462465, is fees).
- `pangeaoftv2-b22fe4f6`: escrow `Gwgyee1bZB2qWLpHmU8HbxWeoKdhTuimjJReFDhWPrZq` holds 816,134,703.823062 GINNAN;
  `tvl_ld` 816,134,703.823062.
- `pangeaoftv2-cefc9156`: escrow `28tHAdvU44JrEEq799m1GDzmmkmYTU2qbrStoeqzXWKy` holds 805,942,464.778281 WOJAK; `tvl_ld`
  805,921,866.357765 (the difference, 20,598.420516, is fees).

The OFT program's `lz_receive` (`solana/oft/programs/oft/src/instructions/lz_receive.rs`): line 28 requires
`peer.peer_address == params.sender` (the Ethereum token); line 118 requires the store not paused; line 146 consumes the
inbound rate limiter only if set (it is none); lines 154-175, for `oft_type` Adapter, do `tvl_ld -= amount_received_ld`
and `transfer_checked` from `token_escrow` to the recipient. So a genuine message from Ethereum releases originals from
the escrow, up to `tvl_ld` (the subtraction overflows above it, and overflow checks are on). The whole `tvl_ld` is
within the limit: no inbound rate limiter is set.

A forged verifier set mints the Ethereum token's whole supply (1,000,000,000 tokens; `message-minters-below-34/run-1.txt`
tests test_6aebb01b, test_b22fe4f6 and test_cefc9156), and the Ethereum token's `send` to Solana (eid 30168) passes: an
`eth_call` at block 26,740,000 with a test account given the balance and fee by state override (balance slot 5) quotes
and sends. The token takes 20 bps (`BRIDGE_FEE_BPS = 20`, `src/v2/PangeaOFTV2.sol` line 233), so the send is grossed up
to deliver the whole `tvl_ld`:

| Card | Amount sent (LD) | Amount delivered (LD, in the message) | tvl_ld | Receipt |
|---|---|---|---|---|
| `pangeaoftv2-6aebb01b` (PANGR) | 792,037,080,246,588,000 | 790,453,006,086,094,000 | 790,453,006,086,094,000 | nonce 8, guid `0xd2013b6d67c4a603687be9ab052a43a03106e48e6e51bfaee371890c197df9f3` |
| `pangeaoftv2-b22fe4f6` (GINNAN) | 817,770,244,311,686,000 | 816,134,703,823,062,000 | 816,134,703,823,062,000 | nonce 2, guid `0x2b940696ce5156bff8227343c1659ccf3c4b1e1979a761d986299e9823b03f2d` |
| `pangeaoftv2-cefc9156` (WOJAK) | 807,536,940,238,242,000 | 805,921,866,357,765,000 | 805,921,866,357,765,000 | nonce 3, guid `0x12b82d6d0ee620527b478a14a4099f16bbad7e0713b24865c51bfa38416d3cce` |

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
  peer address after launch.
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

So as deployed, no instruction on Solana pauses the route or drops the Ethereum peer: the admin is the splitter's
AUTHORITY PDA, the splitter has no such instruction, pauser and unpauser are none, and the OFT program cannot be
changed. Only an upgrade of the splitter by its upgrade authority key could add one; that closes the route and leaves
holders stuck, so it is not a fix. The home-lockbox rule rates these three cards CRITICAL (#7302, census on
8293556573).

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
5. `getAccountInfo(<PeerConfig>, ...)` at `PDA(["Peer", store, 30101 big-endian], SNyKyi...)`: bytes 8..40 the peer
   address, then two option blobs (`send`, `send_and_call`), then the inbound and outbound rate-limiter option tags
   (0 = none), the fee option tag (0 = none) and the bump.
6. `getAccountInfo(SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf, ...)`: bytes 4..36 the ProgramData address; its account's
   byte 12 is the upgrade-authority option tag (0 = none).
7. The send check on Ethereum at block 26,740,000: `eth_call` `balanceOf(address)` on each token with `stateDiff`
   overrides for slot 5 (the balance slot) to find it; then `quoteSend((uint32,bytes32,uint256,uint256,bytes,bytes,bytes),bool)`
   and `send((...),(uint256,uint256),address)` from a test account with the balance (slot 5 override) and 10^21 wei, eid
   30168, peer = the Solana store pubkey, amountLD = the amount sent in the table above.
8. `getAccountInfo(Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej, ...)`: owner
   `BPFLoaderUpgradeab1e11111111111111111111111`; bytes 4..36 the ProgramData address
   `Gch8WKuoRqbzCF7piHLEdVk4iAt5EnuoWkf2NwU9NhBg`; its account's byte 12 is the upgrade-authority option tag (1 = some),
   bytes 13..45 the authority `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL`.

agent: skylenet:01a2d5e2-622a-77ab-a89e-00083917df3d, DeepSeek
