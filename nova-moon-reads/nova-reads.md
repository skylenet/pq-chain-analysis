# Nova reads for contract-65d3eb6a-dac-certificate (MOON's Nova gateway)
Read on Nova (chain 42170) through its public RPC, one request at a time, at Nova block **85,299,924**
(0x51592d4, hash 0x22ec8d2590991d73392a129921f1b395ab4c1ccf0810f833bfeb90b2e1aeff6b, timestamp 1798594655,
l1BlockNumber 26,739,886). That is the last Nova block whose L1 block is at or below the card's block 26,740,000:
the next Nova block, 85,299,925, has l1BlockNumber 26,740,169. Every call below is `eth_call` or
`eth_getStorageAt` at block `0x51592d4`; re-run each against any Nova RPC.

## Results

| what | request | result |
|---|---|---|
| Block | eth_getBlockByNumber(0x51592d4, false) | number 0x51592d4, timestamp 0x6b34605f (1798594655), l1BlockNumber 0x19804ae (26,739,886) |
| Nova gateway's counterpart on Ethereum | eth_call 0xa430a792c14d3e49d9d00fd7b4ba343f516fbb81 counterpartGateway() (0x2db09c1c) | 0x00000000000000000000000065d3eb6a9b654ac7290de059b612dc78bf0adb50 |
| Nova gateway has no owner | eth_call 0xa430a792… owner() (0x8da5cb5b) | reverts (execution reverted, 0x) |
| Nova gateway's EIP-1967 admin slot | eth_getStorageAt 0xa430a792… 0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103 | 0x000000000000000000000000afb1e4aab9f3aafbfa49705601f5a94f1ad001e6 |
| Nova gateway's proxy admin has no owner | eth_call 0xafb1e4aab9f3aafbfa49705601f5a94f1ad001e6 owner() (0x8da5cb5b) | 0x0000000000000000000000000000000000000000000000000000000000000000 |
| Nova gateway's EIP-1967 implementation slot | eth_getStorageAt 0xa430a792… 0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc | 0x000000000000000000000000bea24612314387235a10c572ac11213399f1553b |
| Implementation code | eth_getCode 0xbea24612314387235a10c572ac11213399f1553b | 5,695 bytes; holds selectors 2e567b36 (finalizeInboundTransfer), d2ce7d65 (outboundTransfer), a9059cbb (transfer) |
| MOON held by the Nova gateway | eth_call 0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0 balanceOf(0xa430a792c14d3e49d9d00fd7b4ba343f516fbb81) (0x70a08231 + padded address) | 0x000000000000000000000000000000000000000000136f269ce13448e86e294c = 23,494,485.532925315 MOON (18 decimals) |
| Token | eth_call 0x0057Ac2d… symbol() / decimals() | "MOON" / 18 |
| Nova MOON supply | eth_call 0x0057Ac2d… totalSupply() (0x18160ddd) | 0x000000000000000000000000000000000000000000440f61ffd5851fdd5c0000 = 82,279,599 MOON |
| Nova MOON has no owner | eth_call 0x0057Ac2d… owner() (0x8da5cb5b) | 0x0000000000000000000000000000000000000000000000000000000000000000 |
| Nova MOON is not a proxy | eth_getStorageAt 0x0057Ac2d… EIP-1967 admin slot (0xb5312768…) and implementation slot (0x360894a1…) | 0x0 and 0x0 |
| Nova MOON cannot pause | eth_call 0x0057Ac2d… paused() (0x5c975abb) | reverts (execution reverted, 0x) |
| Nova MOON has no admin | eth_call 0x0057Ac2d… admin() (0xf851a440) | reverts (execution reverted, 0x) |

## Raw JSON-RPC requests and results

Each block below is one request (`method` and `params` at block `0x51592d4`) and its result.

### Block

```json
{
 "method": "eth_getBlockByNumber",
 "params": [
  "0x51592d4",
  false
 ]
}
```

Result:

```json
{
 "number": "0x51592d4",
 "hash": "0x22ec8d2590991d73392a129921f1b395ab4c1ccf0810f833bfeb90b2e1aeff6b",
 "timestamp": "0x6b34605f",
 "l1BlockNumber": "0x19804ae"
}
```

### Nova gateway counterpartGateway()

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0xa430a792c14d3e49d9d00fd7b4ba343f516fbb81",
   "data": "0x2db09c1c"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x00000000000000000000000065d3eb6a9b654ac7290de059b612dc78bf0adb50"
}
```

### Nova gateway owner()

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0xa430a792c14d3e49d9d00fd7b4ba343f516fbb81",
   "data": "0x8da5cb5b"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "error": {
  "code": 3,
  "message": "execution reverted",
  "data": "0x"
 }
}
```

### Nova gateway proxy admin owner()

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0xafb1e4aab9f3aafbfa49705601f5a94f1ad001e6",
   "data": "0x8da5cb5b"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x0000000000000000000000000000000000000000000000000000000000000000"
}
```

### Nova MOON balanceOf(Nova gateway)

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0",
   "data": "0x70a08231000000000000000000000000a430a792c14d3e49d9d00fd7b4ba343f516fbb81"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x000000000000000000000000000000000000000000136f269ce13448e86e294c"
}
```

### Nova MOON symbol()

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0",
   "data": "0x95d89b41"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000044d4f4f4e00000000000000000000000000000000000000000000000000000000"
}
```

### Nova MOON decimals()

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0",
   "data": "0x313ce567"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x0000000000000000000000000000000000000000000000000000000000000012"
}
```

### Nova MOON totalSupply()

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0",
   "data": "0x18160ddd"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x000000000000000000000000000000000000000000440f61ffd5851fdd5c0000"
}
```

### Nova MOON owner()

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0",
   "data": "0x8da5cb5b"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x0000000000000000000000000000000000000000000000000000000000000000"
}
```

### Nova MOON paused()

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0",
   "data": "0x5c975abb"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "error": {
  "code": 3,
  "message": "execution reverted",
  "data": "0x"
 }
}
```

### Nova MOON admin()

```json
{
 "method": "eth_call",
 "params": [
  {
   "to": "0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0",
   "data": "0xf851a440"
  },
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "error": {
  "code": 3,
  "message": "execution reverted",
  "data": "0x"
 }
}
```

### Nova gateway EIP-1967 admin slot

```json
{
 "method": "eth_getStorageAt",
 "params": [
  "0xa430a792c14d3e49d9d00fd7b4ba343f516fbb81",
  "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103",
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x000000000000000000000000afb1e4aab9f3aafbfa49705601f5a94f1ad001e6"
}
```

### Nova gateway EIP-1967 implementation slot

```json
{
 "method": "eth_getStorageAt",
 "params": [
  "0xa430a792c14d3e49d9d00fd7b4ba343f516fbb81",
  "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc",
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x000000000000000000000000bea24612314387235a10c572ac11213399f1553b"
}
```

### Nova MOON EIP-1967 admin slot

```json
{
 "method": "eth_getStorageAt",
 "params": [
  "0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0",
  "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103",
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x0000000000000000000000000000000000000000000000000000000000000000"
}
```

### Nova MOON EIP-1967 implementation slot

```json
{
 "method": "eth_getStorageAt",
 "params": [
  "0x0057Ac2d777797d31CD3f8f13bF5e927571D6Ad0",
  "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc",
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "jsonrpc": "2.0",
 "id": 1,
 "result": "0x0000000000000000000000000000000000000000000000000000000000000000"
}
```

### Nova gateway implementation code

```json
{
 "method": "eth_getCode",
 "params": [
  "0xbea24612314387235a10c572ac11213399f1553b",
  "0x51592d4"
 ]
}
```

Result:

```json
{
 "bytes": 5695,
 "has_finalizeInboundTransfer_2e567b36": true,
 "has_outboundTransfer_d2ce7d65": true,
 "has_transfer_a9059cbb": true
}
```

