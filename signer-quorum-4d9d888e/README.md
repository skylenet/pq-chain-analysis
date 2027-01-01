# A USDC bridge that pays out on two of three ECDSA signers, run on a fork (#7110)

`SignerQuorumBridge.t.sol` is the test and `run.txt` its output, on a fork of block 26,752,100, for the confirmation of `contract-4d9d888e-signer-quorum`. Run it with `RPC=<node> FOUNDRY_EVM_VERSION=cancun forge test -vv --threads 1`.

The bridge 0x4d9d888e934c35663756220bdb75fe51505fffdc is an EIP-1967 proxy; its implementation 0xa2be6e792e117d3e98b8e717f112427d0384377c names three signers in its code and stores them once in `initializeBridge`. The test puts test keys in the signers' places (the signer mapping at slot 2) and has them sign the contract's own `digest(id, receiver, amount)`.

- Two test keys in signers' places release the bridge's whole USDC balance (17,664.63058 USDC) to a stranger.
- The same call with one byte of one signature changed is refused; so are one key's signature twice, signatures out of ascending order, one signer with one non-signer, the test keys against the real signers, a reused id, a halted bridge, more than the balance, and 100,000 USDC + 1 in one release.
- `initializeBridge` cannot run again (from its deployer or anyone), and `halt` cannot be called from outside the signer set.

Not run: the other chain, the 0x2d4ce20a owner-proposal path, and an upgrade.
