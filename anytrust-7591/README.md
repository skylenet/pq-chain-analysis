# AnyTrust chains besides Nova (#7591)

The record behind the `*-dac-certificate` rollup cards filed for #7591. Every read is at block 26,765,000 unless a
row says otherwise.

## How the chains were found

- Every mainnet contract that emitted `SetValidKeyset(bytes32,bytes)` (topic
  `0xabca9b7986bc22ad0160eb0cb88ae75411eacfba4052af0b457a9335ef655722`) from block 15,000,000 on, read from the
  execution logs. Each emitter is an Arbitrum Nitro SequencerInbox.
- Kept: the inboxes with a keyset that `isValidKeysetHash` still answers true for at block 26,764,900. Nova's inbox
  (`0x211e1c4c`) has its own cards. That leaves 60 inboxes, in `keysets.tsv`: inbox, keyset hash, the block of its
  `SetValidKeyset`, and assumed-honest/keys from the event's keyset bytes (the certificate needs keys + 1 - honest
  signatures). Two keysets of `0x28953974` do not decode as Nitro's keyset layout and are marked `?`.
- For each inbox, `chains.tsv` gives the rollup, bridge, outbox, owner, module root and its Nitro release, the
  whitelist, BoLD or legacy staking, the confirm period, the fast confirmer, the batch posters, validators and
  executors with their code and nonce (`eoa:n<nonce>`, or `safe:<threshold>/<owners>`), the last committee batch, the inbox and rollup logic and prover, and each chain's card, proposed rating and `value.usd` (empty for a card not yet filed).

## The replay

The module root of each rollup is matched to the Nitro consensus release whose Dockerfile pins it (OffchainLabs/nitro
at `b72783f5a8cccaf59884d78a1b1c1c0a073fa631`). Each card cites the release's lines where a bad certificate signature
drops the batch and a valid one makes the replay fetch the data, with no fallback. Releases v10.2 and v11.1 have no
blob reader: they read a blob batch's header byte (0x50) as an unknown format and leave the batch empty
(`arbstate/inbox.go` 90-121 at those releases). Roots that no release pins are questions on their cards.

## Minting gateways

- The gateways: every emitter of `DepositInitiated` from block 15,000,000 on, mapped to a chain through its `inbox()`
  and that inbox's `bridge()`.
- No unpriced L1 token deposited through them has a `bridgeMint` function, and among the `WithdrawalFinalized` events
  of L1 gateways joined by transaction to a `Transfer` from the zero address, the only mint of MOON's shape is Nova's
  `0x65d3eb6a`, outside these 60.
- So the L1 tokens in these chains' gateways are held in escrow, and the priced ones count in the rollup card's
  value. The limit: a gateway that never emitted `DepositInitiated` since block 15,000,000 is not covered.
