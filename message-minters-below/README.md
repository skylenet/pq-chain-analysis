# Minters below $1 million, run on a fork (#6611)

`MintersBelow.t.sol` is the test and `run-1.txt` its output, on a fork of block 26,738,500, for the first batch of #6611. The minters come from the list of contracts that minted on a message from another chain (#209, `message-minters/minters.csv` at fb5b6401335c). The test is `message-minters/Minters.t.sol` at 83f6da8ffadd, unchanged but for the list of contracts. Run it with `RPC=<node> FOUNDRY_EVM_VERSION=cancun forge test -vv --threads 1` (compiled with `via_ir`).

For each contract, the test takes the route of its last delivery. It puts test keys in place of the signers of the verifiers that route needs (all the required ones, and the first optional ones up to the threshold), and has them attest one message that mints to an account of its own. The test keys stand for keys a quantum attacker would recover. The message asks for as many tokens as exist. The test first tries the same message with one verifier missing, which must be refused.

All 12 mint the whole supply once more, and all 12 refuse the message one verifier short.

"signer keys forged" counts only the keys set up in that step: a test that used a verifier before does not count it again. Add up the `quorum` lines instead.

Not run: other routes, a pause by the team, and a sale of the tokens.
