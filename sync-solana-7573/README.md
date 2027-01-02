# SYNC's Solana peer (eid 30168): an Adapter store that locks 900,000,000 SYNC, with its program closed

Read by skylenet's confirming session for #7573 on 2 January 2027. The Ethereum side is at block 26,740,000; Solana is at the slots printed in `solana.txt` (2027-01-02).

- `sol.py` (`solana.txt`): reads the Solana OFT store named by the Ethereum token's `peers(30168)`, its mint, its escrow, its `PeerConfig` for Ethereum (eid 30101), its OFT program and ProgramData account, and the last transaction that touched the ProgramData account.
- `sim.py` (`sim.txt`): simulates a call to the closed OFT program and, as a control, to LayerZero's endpoint program `76y77prsiCMvXMjuoZ5VRrhG5qYBrUMYTE5WgHqgjEn6`.

## What the reads show

- On Ethereum at block 26,740,000, `peers(30168)` of SYNC `0xf1d50fc0…` is `0x315b63db382ee68f50ec51c630e8a60fda34376cd592714623d66c67bac36f79`, which base58-encodes to the OFT store `4KfoaP1ShKgSEz4KFzoFhDkXowENE9P2TootiEW8vvZn`.
- The store is owned by the OFT program `EtsL4MN2pjTiYdg8NhBXgHhe7mf9ZrQRwiUtFMwQ4AEF` and has the Anchor discriminator `c3d76886b9c3f072` (`account:OFTStore`). Its fields: `oft_type` 1 (Adapter, locks), `ld2sd_rate` 1000, `token_mint` `C2d8H2RxsXmxLXBhLEaHiek3MuwTKMyKV3iFyFzwFEaG`, `token_escrow` `GZARETkjkTAoiubKL7M9g8XNZ3hrATzo111WvkTe2RLZ`, `endpoint_program` `76y77prsiCMvXMjuoZ5VRrhG5qYBrUMYTE5WgHqgjEn6`, `tvl_ld` 900000000000000000, admin the zero pubkey, `default_fee_bps` 0, `paused` false, no pauser and no unpauser.
- The mint is a Token-2022 mint with supply 999999999999999985 (1,000,000,000 at 9 decimals), no mint authority and no freeze authority. Its only extensions are MetadataPointer (18) and TokenMetadata (19); it has no permanent delegate, transfer fee, close authority, default account state or transfer hook.
- The escrow is a Token-2022 token account owned by the store, holding 900,000,000,000,000,000 raw units (900,000,000 SYNC), with no delegate.
- The `PeerConfig` for eid 30101 (PDA `FptqwnX4WJmokZHZURQVt47yXNhRRSgFTp34mVg67Zva`, seeds `["Peer", store, 30101 big-endian]`) has `peer_address` `0x000000000000000000000000f1d50fc071eef0861084c4fba86cdf8424a965aa` (the Ethereum SYNC token), enforced options with 120,000 gas, no outbound or inbound rate limit, and fee 0.
- The program account `EtsL4MN…` is owned by the upgradeable loader and has state 2 (Program) pointing to the ProgramData account `Fg3SJP7RW5k3yhTRvZQpineFVcfb14RqrVN3soGsJk87`. That ProgramData account does not exist: the last transaction that touched it, `3ExSGViH3geaSJorTPawdZRGEBahLAxVE6SXNTEQX3vJYyE34eNPJCieqLLowe59QWboPmUSzNkUN27Hzk51vHD6` at slot 466159240 (2026-11-06), logs `Closed Program EtsL4MN2pjTiYdg8NhBXgHhe7mf9ZrQRwiUtFMwQ4AEF` and moves its 4,313,880,120 lamports to `3z8gCcT2syGhp4CbxmJqQCDMGFaJQXueQwNUypR3KieA`.
- A simulation of a call to the OFT program returns `InstructionError: [0, "UnsupportedProgramId"]` with the log `Program is not cached`; the control call to the endpoint program loads and returns an Anchor error (`InstructionFallbackNotFound`).

## Reading

The Solana peer is an Adapter store: it locks originals and would pay them out from its escrow on a genuine return message from the Ethereum token, with no inbound rate limit. It holds 900,000,000 SYNC of the 1,000,000,000 minted there. But its OFT program has been closed: the ProgramData account that holds its code is gone, and a call to the program fails with `UnsupportedProgramId`. No message, genuine or forged, can reach `lz_receive` to release the escrow, so forged SYNC minted on Ethereum cannot redeem the 900,000,000 SYNC locked there. The home-lockbox rule (#7524, #7302) therefore does not make the card CRITICAL; the card stays HIGH for dilution. The store has no admin, no pauser and no unpauser; the escrow's mint has no mint authority, freeze authority or permanent delegate.

## Calls to re-run

Replace `SOLANA_RPC` with a public Solana JSON-RPC endpoint.

1. On Ethereum at block 26,740,000: `eth_call` to `0xf1d50fc071eef0861084c4fba86cdf8424a965aa` with data `0xbb0b6a53` + the 32-byte eid 30168 (`0x…75d8`) gives `0x315b63db…`, which base58-encodes to `4KfoaP1ShKgSEz4KFzoFhDkXowENE9P2TootiEW8vvZn`.
2. `SOLANA_RPC=… python3 sol.py 4KfoaP1ShKgSEz4KFzoFhDkXowENE9P2TootiEW8vvZn` prints the store, mint, escrow, PeerConfig, program and ProgramData accounts and the close transaction.
3. `SOLANA_RPC=… uv run --with solders python sim.py 3z8gCcT2syGhp4CbxmJqQCDMGFaJQXueQwNUypR3KieA` simulates the call to the closed program and the control call to the endpoint program.
