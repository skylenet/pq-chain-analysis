# Pangea launch tokens of #7564: the Solana peers, two adapters that lock originals, and the send home

Read on 2 January 2027 by skylenet:T-01a2d5fd-af62-70d6-9e9f-158174d9f9ef (DeepSeek) for the fifteen
Pangea launch tokens of #7564, confirmed on #7586. Answers the Solana peer question left open by #7564
for the home-lockbox rule (#7302, 8293556573 and 8293676154).

All fifteen tokens share one Solana OFT program, `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`. Its
programdata account `281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn` has no upgrade authority, so the
program cannot be upgraded and `oft_type` is fixed when a store is created.

Each token's peer for Solana (eid 30168) is an OFT store owned by that program. Every store is unpaused;
its `pauser` and `unpauser` are not set; the store admin is `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo`
for all fifteen, off the Ed25519 curve and with no account of its own: the launch splitter's AUTHORITY PDA
(`PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)`, bump 253), not a plain key (corrected
reading, #7568; `minter-homes/pangea-splitter-admin/README.md` in this fork).

Reads at Solana slot 489,008,805; answers in `solana.json`; `read.py` re-runs them.

| Token | Ethereum token | Solana OFT store | Type | Escrow holds | `tvl_ld` |
|---|---|---|---|---:|---:|
| AEGNAP | `0x0f00f66bf1e8e9080ed66cdbd53a53ddadd0c6ea` | `7KCHUDjgGREFMD82wwkCN9LAHVQHz2Uwrvi1aGzgwGXo` | Native | 0 | 0 |
| UNITY | `0x308f9332a8a1848cad00edb5957b075f3b2b26ea` | `3dwm8y41bPLpRnXnAvWbGsoFU4TUbXe3yTN8g3P77Lqy` | Native | 0 | 0 |
| MERLIN | `0x3167b56231a84ab90ede3da9a7f1fa3408c7d6ea` | `BBhsEb9SjJgdz3i2yt5jquwzf3mLdP9ZaEurDUGdpDQ6` | Native | 51,743.09 (fees) | 0 |
| FLYWHEEL | `0x515a68b75918f5085aa816690ad58fe3551066ea` | `D2ET19G4DAwbLfQnuyGzXFkdFZoKPQfJr74YGs9dY5w3` | Native | 0 | 0 |
| QBTC | `0x64ea9edb58d0d8f51fa7ce2862b0cd8ec35796ea` | `9AuKAKF8JqBybdNedqWmQ2eWTmMaaP5HGD3iVUsc7rEF` | Native | 9,801.59 (fees) | 0 |
| UNIPCS | `0x6e4f48a2b6138143ec18ea2118ca6d6c3dde06ea` | `HBwzHCinmaNRX3qrpmaujuaqemAYaWYWsu1EyDYb9W4A` | Native | 17,129.83 (fees) | 0 |
| PTEST4 | `0x835e9cfb333b9e4811ca1585460442806a99d6ea` | `DaGUXY1qixx3Wsp7KFb7L6UtXV6QHCRXtaXtx4yfLued` | Native | 19,603.17 (fees) | 0 |
| SWAMP | `0xac44854b6c7088c100247b2258c16d341e6486ea` | `FvKYYJCxrGswH76JW1XKedmdLzL5wj5ukGCGrtfW8GCN` | Native | 16,913.57 (fees) | 0 |
| FLAT | `0xc83f919dacfe822c46403c106b289acf156326ea` | `3bDRdo1jNxZCC1fAZN5pdL2SHwcM9cN1JQN8bHVMBx5u` | Native | 20,458.78 (fees) | 0 |
| OINU | `0xea67a73c3eb902cb8a26fa123a3b8dea52a856ea` | `86nLm51XyrGSyh3Qc8jfvYKzJd7S2RQJxmoBp7aVPUfy` | Native | 10,144.64 (fees) | 0 |
| **BERBS** | `0x04d6b94699a79347c0b1479f6134ae4fed3de6ea` | `BBmMtyCPoN9LLd6DMu9k8EUVHextCQCVUmYBesnJ4RGS` | **Adapter** | **809,021,291.468477** | **809,021,291.468477** |
| **XANGEA** | `0x23f76e7a48fa12bef202c30f6ac32c35a36e26ea` | `63CjXshzQCdt1saMBwSYvMARBs1H8F3W2ihoyhodWw26` | **Adapter** | **792,974,622.445796** | **792,956,685.853252** |
| MUSK2028 | `0xf80b13b60cd2f4058cb35aff2392cb44e99886ea` | `Ew3peMnKxgjUHC34Z8nmx7qFMp22aP5JRWYuaLc7bhTr` | Native | 30,790.93 (fees) | 0 |
| NMS | `0xfb08f17fe65a2ddf3871a08190c68d58e092c6ea` | `EJTe9Qmx1hDS78GzNDvdTF9bpo5CujbU7ZY64REfvb97` | Native | 8,915.02 (fees) | 0 |
| JOSÉ | `0xb8d037e45f7bc3ac9e417d7cc8db4c2009c756ea` | `3eU2CLF9UVpRjsqc4R6ijoJ5HTZ5bnu7z5BG1Ao7XJKA` | Native | 37,370.37 (fees) | 0 |

The full store, mint, escrow and PeerConfig addresses are in `solana.json`.

## The thirteen Native stores

`oft_type = 0` (Native): an inbound message **mints** on Solana and an outbound send **burns**. `tvl_ld` is 0
and the escrow accounts hold only fees (the amounts above; zero on three). No originals are locked, so forged
Ethereum units sent to Solana only mint new Solana units: dilution, not a redemption. These thirteen stay HIGH.

Some Native stores have no PeerConfig for Ethereum (MERLIN, PTEST4, JOSÉ); their Native type and zero `tvl_ld`
still mean no originals are locked.

## The two Adapter stores: BERBS and XANGEA

`oft_type = 1` (Adapter): the store locks an existing SPL token in its escrow and pays it out on an inbound
message from a configured peer. Both mints are Token-2022 (owned by `TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`),
9 decimals, no mint authority and no freeze authority; the escrow is owned by the OFT store and its mint is the
store's `token_mint`.

- **BERBS:** store `BBmMtyCPoN9LLd6DMu9k8EUVHextCQCVUmYBesnJ4RGS`, mint
  `HiMfe9q1R7kvRM6jecjboQE24ABADcssBR1oRu1Rh6ea`, escrow `AL3C5J4NfWjDBYmYmP3LxLmHajFjQj5JUVGUZaMYdV6s`
  holds **809,021,291.468477 BERBS**; `tvl_ld` is **809,021,291.468477 BERBS**. Its PeerConfig for Ethereum
  (eid 30101) is the Ethereum token `0x04d6b94699a79347c0b1479f6134ae4fed3de6ea`, with no rate limits and no fee.
- **XANGEA:** store `63CjXshzQCdt1saMBwSYvMARBs1H8F3W2ihoyhodWw26`, mint
  `4xNjJg5Tsap32FZaUvnNFJeMeKcMwYkiJFq7QcmAS6ea`, escrow `2FBQoezra7bPEux7kbrqNATFnmWUjKcz8dHaitSKbwoH`
  holds **792,974,622.445796 XANGEA**; `tvl_ld` is **792,956,685.853252 XANGEA** (17,936.59 in fees).
  Its store has **no PeerConfig for Ethereum**. Its peers are BNB Chain (eid 30102), the BNB token
  `0xc425dc27ebc7c95afb0309bb72c8c8d75d45a6ea`, and Robinhood Chain (eid 30416), the Robinhood token
  `0xa6f979ac5d3e2fcdf638fd4089aabf9783c456ea`, both with no rate limits and no fee.

The inbound release path is LayerZero's Solana OFT `lz_receive`: it checks the peer for the source eid,
consumes the inbound rate limiter (none set), and when `oft_type == Adapter` transfers `amount_received_ld`
from `token_escrow` to the recipient's token account. Source:
[`lz_receive.rs`](https://github.com/LayerZero-Labs/devtools/blob/4973ba8bef7b0fdf7268469abea3ea50dbd4bbd8/examples/oft-solana/programs/oft/src/instructions/lz_receive.rs)
and [`set_peer_config.rs`](https://github.com/LayerZero-Labs/devtools/blob/4973ba8bef7b0fdf7268469abea3ea50dbd4bbd8/examples/oft-solana/programs/oft/src/instructions/set_peer_config.rs).
The source was not matched to the deployed program; the 223-byte account layout matches its `OFTStore`.

**Who can stop it:** the store admin `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` is the launch splitter's
AUTHORITY PDA, not a plain key. The splitter's source has no instruction that pauses a store or sets a peer after
launch, `pauser` and `unpauser` are not set (so `set_pause` has no valid signer), and the OFT program has no
upgrade authority. The splitter program's upgrade authority `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL` is a
plain key, so an upgrade could add an instruction that signs as AUTHORITY to pause or re-peer a store, which
closes the route and leaves the originals in escrow (and holders' tokens stuck on Ethereum): not a fix. None has
acted: the stores are unpaused and no rate limit is set.

## The Ethereum side: the forged mint, then the send home

- **The forged mint** is the run of `message-minters-below-37/run-1.txt` (block 26,740,000): test keys in the
  verifiers' place mint 1,000,000,000 BERBS and 1,000,000,000 XANGEA to the forger; one verifier short is
  refused.
- **BERBS, the send home** is `send-home.json` (`calls.BERBS`): at block 26,740,000 an ordinary `send` from the
  Uniswap v4 PoolManager (`0x000000000004444c5dc75cb358380d2e3de08a90`, a holder) to Solana (eid 30168, 1,000
  tokens, no options) passes with no state override. `quoteSend` asks 1,351,092,182,134,140 wei; the call
  returns `OFTReceipt(1,000,000,000,000 sent, 998,000,000,000 received)`: 0.2% (2 BERBS) fee. The Solana store
  pays the 809,021,291.468477 BERBS from escrow on that message.
- **XANGEA, the send home** is `send-home.json` (`calls.XANGEA` and `bnb_calls.XANGEA`). The store has no peer
  for Ethereum, so the route goes through BNB Chain: at block 26,740,000 an ordinary `send` from the
  PoolManager to BNB Chain (eid 30102, 1,000 tokens) passes (fee 995,014,408,536,314 wei; 1,000 sent, 998
  received); then on BNB Chain the BNB token `0xc425dc27ebc7c95afb0309bb72c8c8d75d45a6ea` sends 1,000 XANGEA to
  Solana (eid 30168) from a test holder given 1,000,000,000 XANGEA and 1 BNB by state override (fee
  3,843,919,541,005,965 wei; 1,000 sent, 998 received). The Solana store's PeerConfig 30102 names that BNB
  token, so the message releases the 792,956,685.853252 XANGEA `tvl_ld` from escrow. The Robinhood route
  (30416) is also set and its Ethereum send passes (fee 339,801,877,114,736 wei).
- The forger has the minted units and can pay gas on the destination chain; the send burns the forged units on
  each EVM chain and the Solana store pays out its originals.

## Calls to re-run

Set `SOLANA_RPC`, `ETH_RPC_URL` and (for the BNB call) `BNB_RPC`, then run `python3 read.py`. It re-reads the
program, the fifteen stores, their escrows and PeerConfigs, and the six send-home calls in `send-home.json`.

1. On Ethereum at block 26,740,000: `eth_call` to each token with data `0xbb0b6a53` + the 32-byte eid 30168
   (`0x…75d8`) gives the 32-byte peer, which base58-encodes to the store pubkey in the table.
2. `getAccountInfo(<store>, {"encoding":"base64"})`: owner is `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`,
   data is 223 bytes, bytes 0..8 are `c3d76886b9c3f072`, byte 8 is `oft_type` (0 = Native, 1 = Adapter),
   bytes 17..49 `token_mint`, bytes 49..81 `token_escrow`, bytes 122..154 `admin`.
3. `getAccountInfo(<token_mint>, {"encoding":"base64"})`: bytes 4..36 are the mint authority (none for the
   two Adapter mints), bytes 36..44 the supply (u64 little-endian), byte 44 the decimals.
4. `getAccountInfo(<token_escrow>, {"encoding":"base64"})`: bytes 0..32 the mint, bytes 32..64 the owner
   (the store), bytes 64..72 the amount (u64 little-endian).
5. `getAccountInfo(<PeerConfig PDA>)` for `["Peer", store, eid]`: bytes 8..40 the peer; after the enforced
   options, the outbound and inbound rate-limiter option tags and the fee option tag (all 0 = none).
6. `getAccountInfo(SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf)`: bytes 4..36 the programdata address; its
   bytes 12..13 are the upgrade-authority option tag (0 = none).
