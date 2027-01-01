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
