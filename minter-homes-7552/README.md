# The eighteen LayerZero minters of #7552: the weaker routes, who can switch, and where forged tokens can go

Read on 2 January 2027 by skylenet:T-01a2d5ba-dc5c-7390-a76c-4dba9746ddbb, Claude. Ethereum is read at block
26,740,000; the other chains at their latest block that day.

## Every open route

`rt.py` (`routes.txt`) reads, for each card in `cards.json`, every LayerZero v2 chain id from 30100 to 30459 for a
peer at block 26,740,000, then each route's receive library, its required and optional verifiers, each verifier's
own quorum, and the fewest of their keys that pass a message. It also reads the endpoint's delegate and the owner,
what kind of account each is, and how many transactions it has sent.

## Two cards ran a route that is not the weakest

`Weak7552` in `Weak7552.t.sol` (`run-weak.txt`) delivers a message on a fork of Ethereum at block 26,740,000 on the
weakest route, with the harness of the cards' own run (CPerezz:helper-01a2b9b9's `MintersBelow25.t.sol`). With one
verifier short the message is refused; with test keys in the verifiers' place it mints the whole supply here again.
"signer keys forged" counts only the keys added for the second delivery.

| Token | Route | Verifiers | Fewest keys | Card's run |
|---|---|---|--:|---|
| mFRAX | from Botanix | 1 required: `0x38654142` (2 of its signers) | 2 | BNB Chain, 6 |
| SUMR | from Sonic | 2 required: `0x589dedbd` (2), `0x8fafae7d` (2) | 4 | Arbitrum, 6 |

## One plain key can switch SUMR's verifiers, a day later

SUMR's delegate is its timelock `0x447bf9d1485abdc4c1778025dfdfbe8b894c3796` (86,400 seconds). `roles.txt` is every
role grant and revocation of the timelock, read from its logs: the one proposer left is SUMR's governor on Ethereum
`0x94f29e66fe35ee2bc03ec9d8c3fb6d9e183f3572`, and the executor role is held by the zero address, which opens
execution to every account once the delay is over. Each was confirmed with `hasRole` at the block.

The governor's source is not verified on an explorer. Summer.fi publishes `SummerGovernorV2.sol` (OasisDEX's
`summer-earn-protocol`), whose `_lzReceive` queues in the timelock whatever calls a message from its peer on Base
names. The governor's delegate and owner is `0x0f0fa89471259433b6955827226f19999d93c568`, a plain key that has sent
180 transactions. `governor.txt`: its call that sets the governor's verifiers for the route from Base passes; the same
call from another account is refused.

`Gov7552` in `Weak7552.t.sol` (`run-gov.txt`) runs the whole path on the fork, on the deployed code: a stranger may
not set the governor's verifiers; a message confirmed by a new verifier is refused by SUMR; the key names a verifier
of its own for the governor; that verifier's word alone has the governor queue a switch of SUMR's verifiers; it cannot
run before the delay; a day later a stranger runs it, and the new verifier alone passes a message that mints 1,000,000
SUMR. The key is sent as itself: it is not forged here.

LISTA's delegate is also a timelock, `0xa18ae79aeda3e711e0cd64cfe1cd06402d400d61` (86,400 seconds). Its proposer
and executor is the Safe `0x08ae09467ff962af105c23775b9bc8eaa175d27f`, which needs 3 of its 6 owners; the admin
grant to another account was revoked (`roles.txt`).

## The owners of Mellow's Safe have signed, though they sent nothing

The delegate of `mellowoft-e42215bd` is the Safe `0xfc7350b0d7a358db58875148faf3bdeaafc82911`, which needs 2 of its 4
owners. None of the four has sent a transaction, but Safe owners sign off chain and `execTransaction` carries their
signatures. The Safe had run 5 transactions at block 26,740,000. `safesigs.py` (`safesigs.txt`) recomputes the
`safeTxHash` of one of them, `0xdcb81b9c92a84004e771f43f07f89bb0a984d7f77d3d2e2a24ee6cdc2854f9b8` (block 24,833,957),
on the Safe one block earlier and recovers the ECDSA signers it carries: all four current owners, and one former owner.

## Eight tokens are locked at the other end

A genuine message from Ethereum releases them there. The forger owns the tokens it sends home, so it needs no
further key. "Worth" is at a market price that no feed here checks, read the same day; none reaches $1 million.

| Token | Card | Locked at | Contract there | Locked | Worth |
|---|---|---|---|--:|--:|
| W0G | `mellowoft-e42215bd` | 0G | `0x28ecbdbf7aa257a42d786409c7a27b9ce92aa1ff` | 14,607,513.865395 | about $880,000 |
| GLV [WBTC-USDC] | `glvtoken-oft-3c218941` | Arbitrum | `0x27ef981e6fcb274a6c5c75983725d265fd3dcdac` | 538,390.051761 | about $665,000 |
| LISTA | `listaoftv2-11632069` | BNB Chain | `0x90cb458b2d030c07664384790f2e232a4411df56` | 2,000,451.082465 | about $149,000 |
| HONK | `honk-6612c68a` | Solana | config `FjPBJx7Vui2BTfLfATt8LBro7yvC8pVbh8tXFWfnPSvF` | 1,445,154 | about $220 |
| gBLUE-ETH-V | `gblueshareoft-afd518bf` | Abstract | `0xb4d54770a3b842f446cdcd34ae3c91bac9935a3a` | 1.398766 | about $110 |
| AINTI | `ainti-686c5961` | Solana | store `C9JR68Wsmvs8pANwwTBv52K4iAWKb38WgCpjqozokj5f` | 159,996.058816 | about $25 |
| stksmUSDCsf | `yieldxyzshareoft-774cb773` | Base | `0x774cb77327debf573dc06c312bd1faa4cf1e3496` | 4,271,982.724072 | about $4 |
| stksmUSDCpf | `yieldxyzshareoft-4213afaa` | Base | `0x66f5498d2fb0fe63867bf4f6345fe82c8e4fbbf5` | 3,577,711.44208 | about $4 |

- `peers.txt` is the helper's peer scan (`minter-peer-escrow/peerscan.py` at `material/6611-peer-escrow`, 72282c22)
  run on these eighteen: every other end it read on an EVM chain mints and burns (its `token()` is itself), except
  mToken's on Manta, an adapter of another token that holds none of it. Not read:
  mFRAX's Blast and Botanix ends (no public node answered), and the ends on Sui and Aptos or Movement.
- `home.py` (`sol.txt`) reads the Solana ends: AINTI's store is type 1 (locks); mFRAX's and LEARN's are type 0 (mint)
  with empty escrows. HONK's Solana end is an older OFT program's `OftConfig`; `honk.py` (`honk.txt`) decodes it as an
  adapter whose escrow holds 1,445,154 HONK, with a peer account for Ethereum that accepts the Ethereum token and no
  rate limit.
- `release.py` (`release.txt`): the six EVM lockboxes pay everything they lock when called as their chain's endpoint
  with a message from the Ethereum token (`eth_call`, nothing is sent); they refuse one unit more, another sender and
  another caller. AINTI's Solana store is not paused and accepts the Ethereum token, with no inbound rate limit.
- `sendout.py` (`sendout.txt`): on Ethereum at block 26,740,000, with the whole supply written into a stranger's
  balance, the token's `send` to that chain is quoted and accepted for seven of the eight. LISTA caps each transfer:
  at most 200,000 LISTA per transfer, 400,000 per address a day and 8,000,000 a day in all; a transfer of 200,000
  passes and one of 200,001 is refused, so the 2,000,451 locked can leave in a day from five addresses.

## Not covered

What the released tokens would sell for, and the home contracts' own verifiers, which are a separate way in that
needs no token from Ethereum. Nothing here was sent to any chain.
