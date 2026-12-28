# Who calls the WETH feed 0x93776ad3 at the token factory's launch (#6117)

`readers.py` reads, one request at a time, the logs of the launched market 0xbe81dfb3 from block 26,627,779 to
26,700,000 and the call tree of the launch (block 26,627,778) and of each market transaction. `calls.json` is its
output.

- The launch: the token factory 0x2dc4f507 asks the registry 0x3ad48113 three times, calls the feed's
  `read(address)` once, then creates the market.
- The market has one transaction with logs in that range (block 26,627,782). Its 26 calls reach neither the feed
  nor the registry.

Run: `ETH_RPC_URL=<node> python3 readers.py calls.json`
