# Where tokens minted by a forged message can go: LINDA, TECH, PRFI and COLt

For the four cards of #7429, read on 2 January 2027 with `peers.py`, `home.py` and `sendout.py`. Ethereum was read at
block 26,740,000; the other chains at their latest block on that date: Linea 33,061,345; Avalanche 104,652,606;
Arbitrum 538,834,234; Mantle 105,364,688; Base 78,346,652; XDC 110,961,224; Hyperliquid 55,512,458; Polygon 100,102,774.

## LINDA: 12.59 billion are locked on Linea and released

- On Linea, `0xf2dd6dd5410f15e0e7b5cfff6a655d70484e3099` is `LindaOmniBridge`, an `OFTAdapter` that locks LINDA
  (`0x82cc61354d78b846016b559e3ccd766fa7e793d5`) and held 12,590,257,199.33 LINDA.
- Called as Linea's LayerZero endpoint calls it when a message from Ethereum arrives, it pays out all it locks to a
  stranger (`home.py`): 95% of it after its 5% `bridgeInFee` (500 basis points, to its owner) and less the token's
  1.5% transfer fee. It refuses one unit more, another sender and a caller that is not the endpoint.
- On Ethereum, `send` to Linea is accepted for a stranger with a balance written in (`sendout.py`), less its 0.2%
  outbound fee.

## TECH: 670.6 million are locked on Avalanche and released

- On Avalanche, `0xe9a3b326c5b06fa848b11e07080c3ac926fbe787` is `OFTAdapterTech`, an `OFTAdapter` that locks TECH
  (`0x5ac04b69bde6f67c0bd5d6ba6fd5d816548b066a`, NumberGoUpTech) and held 670,639,782.96 TECH.
- Called as Avalanche's endpoint calls it, it pays all of it to a stranger. It refuses one unit more, another sender
  and a caller that is not the endpoint.
- On Ethereum, `send` to Avalanche is accepted for a stranger with a balance written in.
- Its other ends on Arbitrum, Mantle and Base are the token itself, mint and burn, and hold none locked.

## PRFI: nothing is locked on any other chain

- On Arbitrum, Base and Hyperliquid the peer is the same address as on Ethereum, `0x7bbcf1b600565ae023a1806ef637af4739de3255`,
  the token itself, which mints and burns and holds none locked (Hyperliquid holds 0.1 PRFI sent to the contract).
- On XDC the peer `0x81b244d0be055ef3bef1b09b7826cc2b108b2cbd` is the token itself, mint and burn, and holds none.
- On Ethereum, `send` to Arbitrum is accepted for a stranger with a balance written in.

## COLt: nothing is locked on any other chain

- On Polygon (`0x8de321951074d8e3e42bd8f82f93901ad94618e1`), Arbitrum (`0xe9c1ed112c6eb25020996ccc0b8bef1102dd9221`)
  and Base (`0xb560fc4f5b550f798f29f74d47484af8cf9947b4`) the peer is the same `TwinBridgeAdapter` as on Ethereum.
  It mints COLt on an inbound message and burns it on an outbound one, and each held 0 COLt.
- On Ethereum, `send` to Polygon is accepted for a stranger with a balance and allowance written in.

## Not covered

What the tokens would sell for, the home adapters' own verifiers (a separate way in), and the home chains' blocks are
of 2 January 2027, not of the cards' block. The payout runs on Linea and Avalanche were read-only calls, not
transactions.
