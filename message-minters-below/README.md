# Minters below $1 million, run on a fork (#6611)

`MintersBelow.t.sol` is the test and `run-1.txt` its output, on a fork of block 26,738,500, for the first batch of #6611. The minters come from the list of contracts that minted on a message from another chain (#209, `message-minters/minters.csv` at fb5b6401335c). The test is `message-minters/Minters.t.sol` at 83f6da8ffadd, unchanged but for the list of contracts. Run it with `RPC=<node> FOUNDRY_EVM_VERSION=cancun forge test -vv --threads 1` (compiled with `via_ir`).

For each contract, the test takes the route of its last delivery. It puts test keys in place of the signers of the verifiers that route needs (all the required ones, and the first optional ones up to the threshold), and has them attest one message that mints to an account of its own. The test keys stand for keys a quantum attacker would recover. The message asks for as many tokens as exist. The test first tries the same message with one verifier missing, which must be refused.

All 12 mint the whole supply once more, and all 12 refuse the message one verifier short.

"signer keys forged" counts only the keys set up in that step: a test that used a verifier before does not count it again. Add up the `quorum` lines instead.

Not run: other routes, a pause by the team, and a sale of the tokens.

## The second batch (`run-2.txt`)

`MintersBelow2.t.sol` and `MintersBelowV1.t.sol` build on the same harness:

- Veda's LayerZero teller of liquidBeraETH: its message is one word, the share amount shifted 160 bits and the receiver. The forged message asks for as many shares as exist.
- xSolvBTC's LayerZero adapter `0x94dabd84`, which has no sender on any chain: the test has its owner set one for chain 30377 again, then forges as above. A second test shows that without that step no sender is set.
- HERA and EMP, tokens on LayerZero's first endpoint that take messages through ReceiveUln301: the test keys sign the packet's header and payload in the verifiers' place, and the route's executor commits it. The message states its amount in the token's shared units, so a first message of one unit shows what one unit mints there; the last message asks for the whole supply. The same packet with one verifier missing is refused.

All five pass.

## The third batch (`run-3.txt`)

`MintersBelow3.t.sol` runs the first batch's test on eleven more LayerZero v2 contracts, each from the route of its last delivery. Ten mint as many tokens as their token had at the block, and all eleven refuse the message one verifier short. SBC's adapter `0xb9d852a3` does not mint: its token refuses it because the adapter no longer holds the token's minter role.

All eleven pass.

## SBC with its minter role granted again (`run-4.txt`)

`MintersBelow4.t.sol` has SBC's token admin `0xb180f980` grant the token's minter role back to the adapter `0xb9d852a3`, which lost it at block 26,608,597. Then it runs the first batch's test. The forged message mints as many SBC as exist, and the message one verifier short is refused.

## The fifth batch (`run-5.txt`)

`MintersBelow5.t.sol` runs the first batch's test on three more LayerZero v2 contracts, each from the route of its last delivery.

- PANGEA `0x6434e57e` reports a fixed `totalSupply()`, so the test also logs `localSupply()`, the sum of the balances on Ethereum. The forged message mints 1,773,243,036 PANGEA, as many as the token reports, and `localSupply()` grows by that amount.
- Hex Trust's USDX `0x7a486f80` mints 150,000 USDX, its whole supply, once more.
- CADC's adapter `0x07104f96` has the zero value as its peer for Base, and another account cannot set one. The second test has its admin `0x3f09aa24` set a peer again. The forged message then mints 74.98 CADC, all of the minter allowance the token has left for the adapter.

All three refuse the message one verifier short. All four tests pass.

## The fifth batch, LayerZero v1 (`run-6.txt`)

`MintersBelow6.t.sol` runs the LayerZero v1 test of `MintersBelowV1.t.sol` on five more contracts. It takes the packet builder apart so that the message and the token whose balance is read can differ.

- mPendleOFT `0x83e817e1`, DMT `0x0b7f0e51` and TLOS `0x193f4a4a` are OFT v2 tokens. A message from Arbitrum mints as many tokens as exist once more.
- UNA `0x0b6f3ea2` is an OFT of the first version, capped at 1,000,000,000. Its message is `abi.encode(uint16 0, bytes to, uint256 amount)` in the token's own decimals. A message one token over the room under the cap mints nothing, and one for the room mints 238,868,835 UNA.
- XVS's bridge `0x888e3176` mints XVS `0xd3cc9d8f` within a limit in USD per message and per day for BNB Chain, priced by its oracle. A message just over the per-message limit mints nothing. Ten messages at the limit mint 45,179 XVS each, and the eleventh mints nothing.

All five refuse the message one verifier short. All five tests pass.

## The fifth batch, Hyperlane (`run-7.txt`)

`MintersBelow7.t.sol` forges a Hyperlane transfer to two routers that use the Mailbox's default security module. That module needs both a pause switch, which is not paused, and a module chosen by origin, which takes either of two multisigs. The test replaces the addresses of the first validators of the message-id multisig in its code with test keys, in the same order, signs the message's checkpoint, and calls `Mailbox.process`.

- eXRD's router `0x94a766eb` (HypFiatToken) mints eXRD `0x6468e79a`. From Base, 3 of 5 validators: three test keys mint 894,649,144 eXRD, as many as exist.
- LYX `0xc210b2cb` (HypERC20Pausable) mints itself. From LUKSO, 2 of 3 validators: two test keys mint 1,227,018 LYX, as many as exist.

Both refuse the message with one key fewer.

## The fifth batch, NTT (`run-8.txt`)

`MintersBelow8.t.sol` replaces the first 13 of the 19 keys of Wormhole's guardian set 8 in the core bridge's storage with test keys, and sends LOOPIN's transceiver `0x42e3ec58` a message from its Solana peer for the whole supply.

- At the block the manager `0x6be6cc38` is paused, and the message is refused.
- The second test has the owner `0x4f479378` unpause it. 12 signatures are refused. With 13 the transfer exceeds the inbound limit of 1 LOOPIN a day, so it is queued; a day later `completeInboundQueuedTransfer` pays 3,649,151 LOOPIN, as many as exist.
