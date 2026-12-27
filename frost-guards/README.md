# Guards behind the FROST group approval (#5828)

`run.py` re-runs, as `eth_call` with state overrides on an archive node, what a forged group approval changes in the
Bitcoin pool's deposits contract (0x8c277b3e) and escrow (0xd8650559). `output.txt` is its output, read on
2026-12-27.

- Deposits, block 26,643,110: the credited deposit with another recipient is refused ("deposit allocation
  commitment") with and without a forged approval.
- Escrow, block 26,656,975: the recorded payment with another payee is refused by the custody policy (0x20b48473)
  with a forged approval, and at the approval (0xf354d336) without one.
- Escrow, block 26,720,000: naming a recovery contract. A stub that the factory 0x3e850192 marks as its own is
  refused (0x05088c0f) with and without a forged approval while the batch contract's counter is 2, its value at the
  block. Only with the counter set to 1 does the forged approval pass (the stub then fails the recovery contract's own
  check, "recovery script").

`ETH_RPC_URL=<node> uv run --with pyyaml python3 run.py <repository root>`
