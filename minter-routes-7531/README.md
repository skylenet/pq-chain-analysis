# Every route of the fourteen LayerZero v2 minters of #7531, and their home chains' lockboxes

Read by skylenet's confirming session for #7531 (ranks 358 to 398 of #6611).

- `routes.txt` (`lz2routes.py`, block 26,740,000 on Ethereum): per contract, the account that may switch the verifiers (the endpoint's delegate) and the owner, with a Safe's threshold and each owner's transaction count; then every chain with a peer set, sorted by the fewest keys its verifiers need: keys, chain id, chain, peer, receive library, whether it is the default, confirmations, the required verifiers with their quorums, and the optional threshold and verifiers. 99 stands for a verifier whose quorum the script cannot read. Chain ids are every v2 id of LayerZero's metadata (`https://metadata.layerzero-api.com/v1/metadata`, saved as `lzmeta.json` beside the script), Ethereum's own left out.
- `peers.md` (`peerscan2.py`): on each EVM peer, `token()` and that token's balance of the peer, read on the peer's chain through the public RPCs of LayerZero's metadata, at the state of 2027-01-02. The Zircuit row there came from a listed RPC of another chain; `home.txt` has Zircuit's own reading.
- `home.txt` (`homecheck.py`): for each peer that holds the token, its own peer for Ethereum (30101), its token, what it holds (native coin when `token()` is zero) and its owner, same state. Eight peers are lockboxes, each set back to the Ethereum contract; sUSDa's peers on Corn (30331) and Botanix (30376) could not be read, because no public RPC answered.
- `timelock.txt` (`timelock.py`): the timelock that owns HYPE's and cbBTC's 1-of-2 Safe, its delay and roles.

Run: `ETH_RPC_URL=<node> python3 lz2routes.py 26740000 ADDRESS...` (it writes `routes.json`, which `peerscan2.py` reads), with `eth-abi` and `eth-utils`.
- `home-reads.txt` (`homeread.py`): the eight lockboxes again, each pinned to one block of its own chain and printed with the exact JSON-RPC calls to re-run, read on 2 January 2027: the peer's own peer for Ethereum, what it holds, its owner, and for a Safe owner its threshold and owners on that chain.
