# The Solana store admin of the Pangea launch tokens' adapter stores, and the splitter's upgrade authority

Read on 2 January 2027 for the eight CRITICAL Pangea launch token cards whose Solana peer is an Adapter store: the four of #7555 (pangeaoftv2-0e5863d8, -95420323, -98682a50, -e66a329f), the two of #7594 (pangeaoftv2-070969a4, -e4098100), and the two of #7586 (pangeaoftv2-04d6b946, -23f76e7a). The Ethereum state is at block 26,740,000; the Solana reads are of that day.

## The stores

Every store is an OFT Store account owned by the OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf`, `oft_type` 1 (Adapter). Its `admin` is `46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo`; `paused` is false and the `pauser` and `unpauser` option tags (bytes 157 and 190) are 0 (neither is set).

| Card | Token | Store | `tvl_ld` |
|---|---|---|---|
| pangeaoftv2-0e5863d8-dvn-mint | BERBS | `3FsVEZoYTAWvcyoo7o7Rzo7GKmkqKidjvounWJ8KS95W` | 809,799,705.755185 |
| pangeaoftv2-95420323-dvn-mint | PANGR | `7KVDZLFnW7Qz4CyYk2ucw9YdDyj6JMz2F8kKwQMGJV4M` | 786,050,476.073691 |
| pangeaoftv2-98682a50-dvn-mint | TRACR | `GKQ6F69Nth6EX7hMiCborBZQYCdAjvnzwVmGghk8b6Zo` | 784,141,554.933477 |
| pangeaoftv2-e66a329f-dvn-mint | GINNAN | `F4Di6P2zNwN9xo7HRP5k4fWfqNJV5HBedBBCaWUkqom` | 818,440,628.713715 |
| pangeaoftv2-070969a4-dvn-mint | SKELLY | `AY4SQPXAE3ccmjfFPtSk1aajn6aqimJpL2py9WoczpuZ` | 802,945,006.589635 |
| pangeaoftv2-e4098100-dvn-mint | PANGR | `136yEybp7kPs7rmpFVbaPUaC1QRtqSs49113KScLodPa` | 802,904,580.644913 |
| pangeaoftv2-04d6b946-dvn-mint | BERBS | `BBmMtyCPoN9LLd6DMu9k8EUVHextCQCVUmYBesnJ4RGS` | 809,021,291.468477 |
| pangeaoftv2-23f76e7a-dvn-mint | XANGEA | `63CjXshzQCdt1saMBwSYvMARBs1H8F3W2ihoyhodWw26` | 792,956,685.853252 |

## The admin is the launch splitter's AUTHORITY PDA

`46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo` is not a plain key: it is off the ed25519 curve and has no account of its own. It is the launch splitter's AUTHORITY PDA, `PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)`, bump 253; only the splitter program can sign for it.

## The splitter program and its upgrade authority

- Splitter program `Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej`: its programdata account is `Gch8WKuoRqbzCF7piHLEdVk4iAt5EnuoWkf2NwU9NhBg`. Byte 12 of the programdata account is option tag 1 and bytes 13..45 are `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL`, an on-curve account owned by the system program with no data (a plain key).
- The splitter's source (`nightcode112/pangea-solana-programs` at `917e622008e0170ac4f94258e9534829a6049011`; `solana/programs/pangea-splitter/src/bridge.rs` lines 24-37, `src/lib.rs` lines 629-906) has no instruction that pauses a store or sets a peer after launch: the instructions that sign as AUTHORITY are `launch`, `open_bridge` (once per route; LayerZero's `init` refuses an account that already exists), `withdraw_bridge_fee`, `set_gas_floor`, `set_bridge_fee`, `arm` and `rebalance`. LayerZero's `set_pause` needs the pauser or unpauser set, and `set_peer_config` needs the store's admin; neither can be signed today.
- An upgrade of the splitter program could add an instruction that signs as AUTHORITY to pause the store or replace its peer. Nobody has done so, and closing the route leaves holders with no way home: not a fix.

## The OFT program

The OFT program `SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf` has no upgrade authority: its programdata account `281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn` has option tag 0 at byte 12, so its code cannot be changed.

## Reads to repeat

- Solana: `getAccountInfo` (base64) on each store; the admin is at bytes 122..154 of the store, `paused` at byte 156, the `pauser` and `unpauser` option tags at bytes 157 and 190.
- Solana: `getAccountInfo(46orND2UWkrM1tDAVwUGTGJf96GerymaP4wVJXbir9Zo)` returns no account; the address is off the ed25519 curve; `PDA(["authority"], Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)` with bump 253 is that address.
- Solana: `getAccountInfo(Hb5uTppRbNxc3RjVRqTWqfdU3E3GiZyGYKccxYf9tUej)`: bytes 4..36 are the programdata `Gch8WKuoRqbzCF7piHLEdVk4iAt5EnuoWkf2NwU9NhBg`; its byte 12 is 1 and bytes 13..45 are `848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL`. `getAccountInfo(848jBDi9bJWoDwxhLGXsX3aXjSmdxsawSN3Tb32DyNgL)` is an on-curve system account with no data.
- Solana: `getAccountInfo(SNyKyiZYU4R54SF9sYLmjCaCUsa1sC6QouNAj3x3Zzf)`: programdata `281hiRxxg8FQe9vKD2LPwfjcV3fPMC8a2tdzRYufcNXn`, byte 12 is 0.
