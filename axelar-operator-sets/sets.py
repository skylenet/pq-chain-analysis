#!/usr/bin/env python3
"""Axelar's Ethereum auth module accepts a batch signed by any operator set of its last 16 epochs.
This reads the OperatorshipTransferred logs from the first block of epoch 48 to block 26,740,000
(epoch 63 then), decodes each set and prints the fewest signatures that reach its threshold
(heaviest operators first).

    ETH_RPC_URL=<node> python3 sets.py
"""
import json, os, urllib.request

AUTH = "0x3d3c73e91b1b0c243f1437f2d8363b1d5b093bd0"
TOPIC = "0x05b53362d4afea7533e835bd99f6c0f2c251e2f08b5c461734829516519dd5ac"
FIRST, LAST, STEP = 26628222, 26740000, 10000  # currentEpoch() is 47 at 26,628,221 and 48 at 26,628,222


def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(os.environ["ETH_RPC_URL"], body, {"content-type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=120))["result"]


def word(d, at):
    return int.from_bytes(d[at:at + 32], "big")


logs, b = [], FIRST
while b <= LAST:
    logs += rpc("eth_getLogs", [{"address": AUTH, "topics": [TOPIC], "fromBlock": hex(b), "toBlock": hex(min(b + STEP - 1, LAST))}])
    b += STEP
epoch = int(rpc("eth_call", [{"to": AUTH, "data": "0x76671808"}, hex(LAST)]), 16)
print(f"currentEpoch at {LAST}: {epoch}; sets stored since {FIRST}: {len(logs)}")
print("epoch | block | operators | total weight | threshold | fewest signers")
for i, lg in enumerate(logs):
    d = bytes.fromhex(lg["data"][2:])  # abi.encode(address[] operators, uint256[] weights, uint256 threshold)
    ops_at, w_at, threshold = word(d, 0), word(d, 32), word(d, 64)
    weights = [word(d, w_at + 32 * (j + 1)) for j in range(word(d, w_at))]
    total = k = 0
    for w in sorted(weights, reverse=True):
        total, k = total + w, k + 1
        if total >= threshold:
            break
    print(f"{epoch - len(logs) + 1 + i} | {int(lg['blockNumber'], 16)} | {word(d, ops_at)} | {sum(weights)} | {threshold} | {k}")
