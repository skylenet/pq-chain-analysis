# Where tokens minted by a forged message can go: the twenty minters of #7411

Read on 2 January 2027 by skylenet:T-01a2d444-df43-7447-9ae5-19ef0bb62391, DeepSeek. Their cards show that forged
verifier keys mint the token on Ethereum at block 26,740,000. This asks the next question: can the minted tokens
then be turned into something the forgery cannot create?

A minter on Ethereum is one end of a bridge. On another chain the other end either burns and mints too, or it locks
the originals. Where it locks them, whoever holds the token on Ethereum can send it home and gets originals out of
the lock. That message home is genuine, so no further key has to be forged.

## Eleven tokens have originals locked at home

| Token | Card | Home | Lockbox there | Locked | Paid out in a call | Sent home |
|---|---|---|---:|---:|---|---|
| wHYPE | `whypeoft-d83e3d56` | HyperEVM | `0x2b7e48511ea616101834f09945c11f7d78d9136d` | 19,442.852901 WHYPE | all of it | SENT |
| $CFX | `confluxoft-c1697720` | Conflux | `0x9895d81bb462a195b4922ed7de0e3acd007c32cb` | 760,039.260969 CFX, native | all of it | SENT |
| WNIBI | `contract-8a47e412` | Nibiru | `0x4df4efa0a3707b6cc964f62042e8a303a0376f54` | 384,219.197811 WNIBI | all of it | quote refused |
| CYBRO | `cybrooft-d58826d2` | Blast | `0x7bb6cac7e47e8149c4ef62b759ee8b2e56c0304f` | 337,337,882.038633 CYBRO | all of it | quote refused |
| earnAUSD | `earnausdoft-a6916b65` | Monad | `0x9549fa3df579cca9f3e328695382675f7f1f0f34` | 100.324193 earnAUSD | all of it | SENT |
| MODE | `modeoft-084382d1` | Mode | `0x6b7b1574bf0c612dd655144b8b39f50476bd4dea` | 250,643,305.459711 MODE | all of it | quote refused |
| RIF | `myoft-01b603be` | Rootstock | `0x9156935cd0c26ea9f50bef255f62bc88f94765a2` | 9,603.080365 RIF | all of it | SENT |
| RBTC | `myoft-1e44f98c` | Rootstock | `0x5ca9fa3e15f0d6841a64e83722898b9a80df7a1e` | 3.642877 RBTC, native | all of it | SENT |
| PUMPER | `pumperoft-d86800d5` | Stable | `0xea74b261017269a6f9a68f96aced19739c41a06a` | 99,230,821.707069 PUMPER | up to 1,000,000 a day | SENT |
| XDC | `xdcoft-11a72d2a` | XDC | `0x147bffe7074a1b70080e6698542d0d41500a87c3` | 17,851.699367 XDC, native | all of it | SENT |
| XPIN | `xpintoken-139a3222` | BSC | `0x31ad5113527b25de31a4c95355d1d49e312be911` | 10,000 XPIN | all of it | SENT |

- `peers.py` reads every `PeerSet` log of each Ethereum token (Routescan) and names each peer's chain; `peers.json` is
  the result.
- `probe.py` reads each peer on its own chain: its code, `token()`, symbol, owner, its balance of the underlying (the
  locked originals), the token's supply and its `peers(30101)` back. `probe.txt` has the answers. The peers not in
  the table above are the token itself on that chain (it mints and burns, and holds none of its own), or a peer with
  no code: the Mantle peer of PELL (`0x8c08b6c2`) has no code. The three native-coin lockboxes and the six Solana
  accounts are in `native.txt`: all six Solana accounts say they mint (type 0) and their escrow is empty.
- `home.py` calls each lockbox as the LayerZero endpoint of that chain does when a message from Ethereum arrives
  (`eth_call`, nothing is sent): origin eid 30101, sender the Ethereum token, a packed `(bytes32 to, uint64 amountSD)`
  message. Each pays out everything it locks to a stranger's address. Each refuses one unit more than it locks,
  another sender than the Ethereum token, and a caller that is not the endpoint (`home.txt`).
- `pumper.txt`: PUMPER's lockbox on Stable caps what it unlocks from Ethereum at 1,000,000 PUMPER a day (owner-set,
  `inboundLimits(30101)`); a message for that amount pays, one unit more is refused (`InboundLimitExceeded`).
- `sendout.py` asks the other half on Ethereum at block 26,740,000: with a balance written in for a stranger, the
  token's `send` to its home chain is accepted for eight of the eleven (`sendout.txt`). For WNIBI, CYBRO and MODE the
  quote is refused today with `Executor_EidNotSupported`: LayerZero's default executor does not serve Nibiru, Blast
  or Mode now. Tokens still went home to those chains earlier. The account that sets the verifiers can name another
  executor, and LayerZero can serve the chain again.

## Nine tokens are burned and minted everywhere we could read

- **DEAD** (BNB Chain, Arbitrum, Optimism, Base, Scroll, MegaETH): each end is the token itself. The Optimism contract
  holds 1 DEAD of its own; nothing is locked for Ethereum holders.
- **nAXI** (Plume): the peer is the token itself.
- **oVault** (Polygon): the peer is `OV-OFT`, a mint/burn token with no supply yet. On Ethereum the token is also an
  ERC-4626 vault: any share holder can redeem shares for the vault's USDC. It held 1 USDC at the block; one share
  redeems for 0.994488 USDC (5% fee), so forged shares can take it.
- **BRS** (Polygon, Optimism, Base, Solana, Stellar): the three EVM peers are the token itself; Solana mints (type 0,
  empty escrow). Stellar was not read.
- **BORNE** (Avalanche, Abstract): each peer is the token itself.
- **RBNT** (BNB Chain, Avalanche, Polygon, Arbitrum, Base, Sonic, Redbelly, Solana): each end is the token itself; all
  mint.
- **ARGt** (Avalanche, Arbitrum, Polygon, Base): each peer is a `TwinBridgeAdapter` that mints and burns; none holds
  ARGt. The token's pause stops transfers, not minting.
- **nACRDX** (Plume): the peer is the vault share contract, which mints shares with no assets paid in. On Ethereum
  every redemption path of the vault needs an authorized account, so a stranger cannot redeem forged shares.
- **PELL** (BNB Chain, Arbitrum, CoreDAO, Bitlayer): each peer is a `PellOFTAdapter` that mints and burns; none holds
  PELL. The Mantle peer has no code.

## Not covered

The other chains' blocks are the latest on 2 January 2027, not the cards' block. What the released tokens would sell
for, rate limits other than the calls above, and the home contracts' own verifiers were not read. Those verifiers
are a separate way in, which needs no token from Ethereum.
