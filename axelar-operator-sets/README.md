# Axelar's Ethereum operator sets still accepted at block 26,740,000

Read for #7471 (`tokenmanager-cbba104b-axelar-mint`). Axelar's gateway `0x4f449524` approves a command batch once its auth module
`0x3d3c73e9` accepts the proof. The module accepts any operator set of the last 16 epochs (`OLD_KEY_RETENTION = 16`,
`AxelarAuthWeighted.sol` line 40). At block 26,740,000 `currentEpoch()` is 63, so the sets of epochs 48 to 63 are accepted.
`currentEpoch()` is 47 at block 26,628,221 and 48 at 26,628,222.

Each set is read from its `OperatorshipTransferred` log (topic `0x05b53362…`), which carries `abi.encode(address[] operators,
uint256[] weights, uint256 threshold)`. "Fewest signers" adds the heaviest weights until they reach the threshold: the smallest
number of operator keys a forger needs for that set.

**Result: every accepted set needs at least 19 signatures, and the current one (epoch 63: 31 operators, threshold 57,154)
needs 19. No older set is weaker.**

| Epoch | Block | Operators | Total weight | Threshold | Fewest signers |
|--:|--:|--:|--:|--:|--:|
| 48 | 26628222 | 33 | 88742 | 58070 | 20 |
| 49 | 26635317 | 33 | 88754 | 58077 | 20 |
| 50 | 26642499 | 33 | 89420 | 58191 | 20 |
| 51 | 26649670 | 33 | 89408 | 58184 | 20 |
| 52 | 26656847 | 32 | 87164 | 58187 | 20 |
| 53 | 26664032 | 33 | 89427 | 58197 | 20 |
| 54 | 26671203 | 33 | 89427 | 58197 | 20 |
| 55 | 26678360 | 32 | 87186 | 57136 | 19 |
| 56 | 26685544 | 33 | 89431 | 57135 | 19 |
| 57 | 26692713 | 31 | 84048 | 57027 | 19 |
| 58 | 26699848 | 32 | 87119 | 57096 | 19 |
| 59 | 26706981 | 30 | 81367 | 57130 | 19 |
| 60 | 26714130 | 32 | 86438 | 57129 | 19 |
| 61 | 26721284 | 32 | 86469 | 57147 | 19 |
| 62 | 26728438 | 31 | 84226 | 57150 | 19 |
| 63 | 26735573 | 31 | 84231 | 57154 | 19 |

Run again with `ETH_RPC_URL=<node with old state> python3 sets.py` (standard library only; logs in ranges of 10,000 blocks).
