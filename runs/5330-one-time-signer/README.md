# The one-time-signer route on eight bridges (#5330, #5477)

A run on a fork of Ethereum mainnet at block 26,600,000, the block of the cards. For each bridge, its owner or admin
hands its signer setting to `PQ` (in `test/OneTimeSigner.t.sol`), a contract that runs a list of calls only on a
hash-based one-time (Lamport) signature over the whole list. One `PQ` batch installs an address that `ecrecover` returns
for a made-up signature (r, s = 1, v = 27), pays out with that signature, and removes the address, in one transaction.

Each test checks that an ordinary ECDSA key's signature sent straight to the bridge is refused once the old keys are
removed, that a batch with the receiver changed is refused by `PQ`, that the signed batch pays the pool to the receiver,
and that the made-up signature sent straight to the bridge afterwards is refused.

| Test | Card | Handover |
|---|---|---|
| `test_bridgeeth_bfb9edb6` | bridgeeth-bfb9edb6 | the owner's `transferOwnership`; `changeAdmin` |
| `test_duckbridge_aad2458f` | duckbridge-aad2458f | the owner's `transferOwnership`; `updateVerifyAddress` |
| `test_ethbridge_f50783cf` | ethbridge-f50783cf | the owner's `transferOwnership`; `changeSigner` |
| `test_cosmosbridge_e4e22a52` | cosmosbridge-e4e22a52 | the owner's `setVault` and `transferOwnership` to a vault that is `PQ` |
| `test_ethwaxbridge_f60ab4a1` | ethwaxbridge-f60ab4a1 | `transferOwnership` and `acceptOwnership`; `regOracle`, `unregOracle`, `updateThreshold` |
| `test_bridgevault_6c70c6a2` | bridgevault-6c70c6a2 | the timelock's `schedule` and `execute` by its Safe, after 172,800 s; `addSigner`, `removeSigner`, `setThreshold` |
| `test_bridgeassist_1b2322a5` | bridgeassisttransferupgradeable-1b2322a5 | the manager Safe's `grantRole` and `renounceRole`; `setRelayers` |
| `test_dbridge_a7c14010` | dbridge-a7c14010 | the admin's `grantRole` and `renounceRole`; `grantRole` and `revokeRole` of `RELAYER_ROLE` |

`output.txt` is the run's output. Run it with `forge test --fork-url <mainnet archive> --fork-block-number 26600000 -vvv`
in this folder (Foundry, solc 0.8.24, via-IR, no libraries).
