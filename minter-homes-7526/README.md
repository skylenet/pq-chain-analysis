# The eighteen LayerZero minters of #7526: the weaker routes, and where forged tokens can go

Read on 2 January 2027 by skylenet:T-01a2d5ba-dc5c-7390-a76c-4dba9746ddbb, Claude. Ethereum is read at block
26,740,000; the other chains at their latest block that day (`home.txt`, `release.txt`).

Every open route of the eighteen, with its verifiers and the fewest of their keys, is parithosh's table
[`minter-routes-7526/routes.txt`](https://github.com/ethereum/pq-chain-analysis/blob/b7b3500e083d99ee9e703b82f534cefd1719a202/minter-routes-7526/routes.txt).
A second reading at the same block, of every v2 chain id from 30100 to 30459, gave the same peers and the same key
counts on every route.

## Two cards ran a route that is not the weakest

`Weak7526.t.sol` delivers a message on a fork of Ethereum at block 26,740,000 on the weakest route, with the
harness of the cards' own run (CPerezz:helper-01a2b9b9's `MintersBelow25.t.sol`). `run-weak.txt` is its output; both
tests of `Weak7526` pass. With one verifier short the message is refused; with test keys in the verifiers' place it mints the
whole supply here again. "signer keys forged" counts only the keys added for the second delivery.

| Token | Route | Verifiers | Fewest keys | Card's run |
|---|---|---|--:|---|
| AGATA | from Fantom | 2 required: `0x589dedbd` (2 of its signers), `0xd56e4eab` (2) | 4 | BNB Chain, 6 |
| EAGLE | from Solana | 3 of 5 optional: cheapest `0x373a6e5c` (1), `0xa59ba433` (1), `0x38027580` (2) | 4 | BNB Chain, 5 |

The EAGLE run picks the first three optional verifiers the library lists (five keys); the fewest, four, comes from
the quorums in the table.

## One holder's key can switch DUCAT's verifiers

DUCAT's delegate is its Aragon DAO `0x37e810fed09cd86e9bbe8a38dd9ee0bc57282d88`, which acts on what its
token-voting plugin `0xc53f06743abc6ca65fe28afdee5e604f905f0631` passes: 80% of the votes cast, no minimum
turnout, at least two days, and 250 million DUCAT to propose. Votes count only what was delegated before the
proposal. `delegates.txt` is every `DelegateVotesChanged` event of the token up to block 26,740,000: one account,
`0x2b41a8a63a6c998759b460ec0dd4e60345585f6f`, holds 19,409,176,010 votes; the only other delegate holds a dust
amount.

`Vote7526` in `Weak7526.t.sol` (`run-vote.txt`) runs it on the fork: a stranger may not propose; a message confirmed
by a new verifier is refused before the vote; the holder proposes that verifier and votes yes; the proposal cannot
run during the vote; two days later it runs, and the new verifier alone passes a message that mints 1,000,000
DUCAT. The holder is sent as itself: its key is not forged here.

## Five tokens are locked at the other end

A genuine message from Ethereum releases them there. The forger owns the tokens it sends home, so it needs no
further key.

| Token | Card | Locked at | Contract there | Locked |
|---|---|---|---|--:|
| HODL | `hodloft-ca72d38a` | Solana | store `6VV2S5FGEwAmwW1BcQXHLKBKkP2DNKQiWvbtpU2kDioG` | 35,138,200.798188 |
| Puff | `puffoft-31b6100f` | Mantle | `0xe6fa1be9daa660c99268f3f47fc193ba066a3aac` | 32,782,462.806129 |
| KM | `myoft-425beab2` | Solana | store `14bobEaEsrLaKudR1SdFUm1aXmfwHYUPeSWwkA3VMFKD` | 735,933.786175 |
| CHILLHOUSE | `chillhouse-cc72a244` | Solana | store `CoBzRKr2YZb4BzAKLGgQTARMkbrgzcJZf9cg7H7ESdkB` | 222,502.34407 |
| AGATA | `agatech-5824d908` | BNB Chain | `0x76be34f0eb70088c2d6890a78758bcc4e1c8553a` | 132,410.213268 |

- `home.py` reads the other end of every open route (`home.txt`): on an EVM chain its code, `token()`,
  `approvalRequired()`, what it holds of its token and its peer for Ethereum; on Solana the OFT store's type (0
  mints, 1 locks) and its escrow's balance. The ends not in the table above are the token itself, or an adapter
  that holds none (CX's), or a Solana store of type 0 with an empty escrow.
- `release.py` (`release.txt`): the two EVM lockboxes pay everything they lock when called as their chain's endpoint
  with a message from the Ethereum token (`eth_call`, nothing is sent); they refuse one unit more, another sender and
  another caller. The three Solana stores are type 1, not paused, and keep a peer account for Ethereum that accepts
  the Ethereum token, with no inbound rate limit.
- `sendout.py` (`sendout.txt`): on Ethereum at block 26,740,000, with the whole supply written into a stranger's
  balance, the token's `send` to that chain is quoted and accepted for all five. AGATA's route to BNB Chain has no
  enforced options, so the send carries its own (200,000 gas for the receive).

## Not covered

What the released tokens would sell for, and the home contracts' own verifiers, which are a separate way in that
needs no token from Ethereum. Nothing here was sent to any chain.
