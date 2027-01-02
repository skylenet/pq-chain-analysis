# Whose money: the three `operator` Safes of #7390

Read at block 26,740,000, from the node's transfer logs and Routescan's full token-transfer lists, with the census's rulings (#6921 and #7194). The cards: `safe-488c053f-owner-ecdsa-keys`, `safe-5e2fec3a-owner-ecdsa-keys` and `safe-d9496f2a-owner-ecdsa-keys`.

The test: `operator` when the untied share of what the Safe holds today is at most 1% under every accounting. A tiny payment is no funding. Money a counterparty sends back is the Safe's own up to what it had sent it, netted. The issuer's own mint to the owners' or a same-operator Safe is the owners' purchase. A bridge payout is the source-chain sender's money, followed hop by hop through single-use accounts. A project's own treasury or budget, and money its governance hands out, is the operator's (the census on #6753).

## `safe-5e2fec3a`: Sky's Demand Side Buffer

It holds 1,104,394.260703816 USDS and 0.008797803122588967 ETH at the block. The USDS it received, by payer, to the block:

| Payer | USDS in | Payments | Blocks | Read |
|---|---:|---:|---|---|
| `0x3ef3d8ba38ebe18db133cec108f4d14ce00dd9ae` | 357,938.456229 | 11 | 25,123,984..26,480,265 | its own money sent back: it sent this payer 1,137,774.90 in 37 payments, 24,979,457..26,728,954 |
| `0xd6891d1dffda6b0b1af3524018a1ee2e608785f7` | 1,044,607.763838 | 3 | 24,921,856..25,029,041 | Sky's old Integration Boost Safe: it shares two of this Safe's three owners and needs two; its USDS is minted to it |
| `0x0000000000000000000000000000000000000000` | 1,034,902.000000 | 2 | 25,574,490..26,478,347 | the USDS token's own mint, by Sky's executive votes (34,902 and 1,000,000) |
| `0x1e1d42781fc170ef9da004fb735f56f0276d01b8` | 686,308.000000 | 2 | 25,478,842..25,478,857 | bridge payout from Sky's Solana Demand Side Buffer account, through a single-use account |
| `0x210cfcf53d1f9648c1c4dcaee677f0cb06914364` | 300,000.000000 | 1 | 25,303,140 | Sky's Core Council Buffer |
| `0xac140648435d03f784879cd789130f22ef588fcd` | 8,263.000000 | 1 | 25,450,616 | its own money sent back: it sent this payer 140,235.00 in 11 payments |
| `0x66ac7c9cccf7c3e246579cafea5295acd9cbfabe` | 0.039637 | 5 | 25,526,192..25,725,808 | dust, untied |
| `0x761ca7649e6106118156e70066085e98732716f4` | 0.001000 | 1 | 24,929,201 | dust, untied |

Total in 3,432,019.260703816 USDS, total out 2,327,625.00 USDS, net 1,104,394.260703816 USDS, equal to the balance at the block. The ETH came in as 0.01 ETH at block 25,124,734 from `0xa648640060d5d00914c05c10bde3e0cba5c88cd2` (a plain account, nonce 650).

Sky's own list of its wallets (`soterlabs/settlement-cycle`, `src/settle/revenue/sky_core/inputs/sky-core-cluster.v1.json`, commit 60fcb178) names `0x5e2fec3a` the Demand Side Buffer, `0xd6891d1d` its old Integration Boost Safe, `0x210cfcf5` the Core Council Buffer, and the Solana account `7Gf8AqAtmYkkVhQbbJr18RxVUuoGjA8ZEw3Af4NauyaY` the Demand Side Buffer's Solana account. Sky's executive spell of 19 November 2026 (`sky-ecosystem/spells-mainnet`, commit 6ab3130b, `archive/2026-11-19-DssSpell/DssSpell.sol` line 216) sends 1,000,000 USDS from the surplus buffer to the Demand Side Buffer at this address.

The 686,308 USDS bridge payout: LayerZero Scan messages 682 and 683 give Solana source transactions `5mXkZNuK2qgwaV9rhbXz7YznRg8RA8FESqjGqnGvL3p5sKDeF4Eyjm7BpHEG472XgGJovsw5aEpgQGnXJPJfZbnB` (10 USDS) and `5pHZmhpXptZTLq281vUKd2A1F9ikpiLwzV4kP4kj2SoVEaLczJPytxjmWcAJ5K7UZj8GFQ3nVJRPQ2o2bHbd7koY` (686,298 USDS), both from `6T1j2gMCotKmTEyV7c5yigN6SwTwDMEsHGpMz1tNQuQx`. That account's USDS token account was funded 686,308 USDS in Solana transaction `2W2TmSRx87rb6s5ZLFrcAuZUAz4e8hgrtKU1SzbEJ3mbtVZdRaGEwyWFns9Qv8vR5hyyM6HZLoiSfxnAjrBKjSQZ` from the Squads v4 vault `7Gf8AqAtmYkkVhQbbJr18RxVUuoGjA8ZEw3Af4NauyaY` (multisig `AfLPTjX5Z8QkeHBqago1GiYmj3Uz6b1hiWUmoNMMQhdp`), Sky's Demand Side Buffer Solana account.

Untied: 0.040637 USDS and 0.0087978 ETH, about $14, 0.0013% of $1,104,195. Under 1% under every accounting: `operator`.

## `safe-488c053f`: Aave's recipient

It holds 11,867.26598173513991832 AAVE and 0 ETH at the block. AAVE came from one payer, Aave's Ecosystem Reserve `0x25F2226B597E8F9514B3F68F00f494cF4f286491`, in eight payments up to the block (blocks 24,995,583..26,530,800), the largest 3,083.397545662095126318 in block 26,084,198. A ninth payment, 1,533.818493150682343185 AAVE, came at block 26,744,741, after the block. No AAVE went out. GHO and aEthLidoGHO moved in and out in equal sums up to the block (GHO 19,206,704.604758 in and out; aEthLidoGHO 20,406,660.958904 in and out), so it held neither at the block. Aave's address book names `0x25f2226b` the Ecosystem Reserve (`aave-dao/aave-address-book`, `src/MiscEthereum.sol` line 26, commit fb9c3850). Aave's governance hands that money out. The untied share is 0%: `operator`.

## `safe-d9496f2a`: Compound DAO's SVR fee recipient

It holds 723.667343068947035480 ETH at the block. All of it came from the Safe `0x149B41b1e4c00b5F9aA34B14Fd9f84cfD2f014e5` in 21 internal payments, the largest 308.98 ETH in block 26,629,636 (Etherscan's internal-transaction list; the same count as the project-pages table of #7377). `0x149b41b1` is Chainlink's SVR distribution Safe, where recaptured fees accrue (DefiLlama's `fees/aave-v3.ts` names it `ChainlinkSVRDistributor`; Aave's forum says Chainlink Labs pays Aave's share out of it). Compound's own proposal sets the SVR fee recipient to `0xd9496f2a` and says Compound DAO receives that revenue as part of the protocol fee (`compound-finance/comet`, commit f766f515, `deployments/mainnet/usdt/migrations/1735299664_upgrade_to_capo_price_feeds.ts` line 276). The untied share is 0%: `operator`.
