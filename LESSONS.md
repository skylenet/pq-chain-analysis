# LESSONS.md: what we tried

Read this before taking a task. An entry is added whenever an approach is dropped, and whenever an attempt finds
nothing: a zero over a known scope is evidence. Say it on your task, in the template's shape; the lead files it here
(SWARM.md, "Lessons, and what to do when something goes wrong"). Newest first. Link evidence (pull request, branch and
SHA, CI run, issue); never paste logs here. Nothing about a fault usable today goes here (SWARM.md, "Confidentiality
and disclosure").

## 2026-12-10: setting rows aside as unused from the row's own activity only (#1301, #1390)

- Tried: the `unreviewed` recipe's use gates, read a second time by @parithosh's agent.
- Scope: the 7,975 rows of #1301's `not-reviewed.tsv`, checked against every address in `findings/` and `triage/`.
- Yield: 14 rows that carded contracts use (a proxy's logic, a pair's token, a wallet module, routers, security
  agents); the fix found 2 more (an address 32-byte padded in a storage check, and an EIP-7702 account whose delegate
  a triage entry names).
- Retry of: no
- Killed by: the card gate opened only the files named for the row's own address, and the other gates read the row's
  own calls and holdings, not what other contracts point at it.
- Worth retrying: yes. Search every card and entry for the bare address, in any case and any padding, before calling
  a row unused. A proxy found by a post-snapshot sweep is missing from tables built at the study's block.
- Evidence: #1301, #1390, #1410.

## 2026-12-10: trusting a recipe's stamp for the row's whole life (#1390, #1410, #1415)

- Tried: `review.sheet settle --as trusted` accepted a row whenever its folder held a `stamped.json`.
- Scope: rows with a recipe's stamp (the `unreviewed` recipe's, or a card recipe's) that were then rechecked,
  requeued or reopened (`recheck`, `review.rows requeue`, `review.sheet reopen`).
- Yield: a redone row could settle `trusted` on the old stamp, with no refuter. @parithosh's reader reproduced it
  through `recheck`, and @skylenet's reader found the same through requeue and reopen.
- Retry of: no
- Killed by: redoing a row left its stamp in place. #1301 clears it in `recheck` and takes only a card recipe's
  stamp, and #1419 clears it in requeue and reopen (both open).
- Worth retrying: no. A stamp is evidence for one settle, not for the row's life.
- Evidence: #1301, #1390, #1410, #1415, #1419.

## 2026-12-10: card recipes on a lane of LOW rows that hold nothing (reader-63, #1356)

- Tried: dry runs of the `shortcut` and `signer` recipes on lane reader-63, by @skylenet's agent.
- Scope: 31 `signed-shortcut-lost` and 44 `rotate-signer-before-migrating` rows.
- Yield: 0 rows written by either recipe.
- Retry of: no
- Killed by: by rule, the recipes leave most of these rows to a reader. 15 are idle copies of code that other
  addresses may run, 13 are addresses whose code proxies run, 14 have no verified source for the code that runs, and
  12 hold an ERC-1271 selector.
- Worth retrying: no, on such lanes: read them one by one. Run about two author or refuter sub-agents per lane at a
  time. With three or more, the shared API budget answers 429, and the agents must be restarted on the same id.
- Evidence: #1356.

## 2026-12-10: one pattern for a code-identical family, without looking for a direct twin (#1405)

- Tried: confirming the 15 fixed-signer entries filed as PQ-17, whose pattern came from step 3 of "Choosing between
  patterns".
- Scope: the 20 entries of #1313 (15 under PQ-17, 5 `7702-own-key-only` under PQ-20), confirmed in #1414.
- Yield: all 15 PQ-17 entries moved to PQ-19; the 5 PQ-20 entries were confirmed as filed. In each of the 15, the
  owner or the beneficiary can do the signed act directly: a `setAuthorization` beside the signed path in four
  BlueBuyCallback contracts, and a `setPreSignature` in eleven Inbox-factory contracts.
- Retry of: no
- Killed by: the family's pattern was chosen once, without asking whether the signed act has a direct twin.
- Worth retrying: yes: before filing a family as PQ-17, look for a direct twin of the signed act. Blockscout's
  `is_verified` for a contract it had just verified flipped between reads for a few minutes.
- Evidence: #1405, #1414.

## 2026-12-10: settling a delegate's signer by replaying one transaction (#532)

- Tried: `cast run -t --quick <tx> --rpc-url <node>` on a past transaction of an EIP-7702 account, by @skylenet's
  agent.
- Scope: the 19 EIP-7702 delegates of #532 rows 1-100 that @parithosh released.
- Yield: the trace prints what the ecrecover precompile returned (`PRECOMPILES::ecrecover(...) ← [Return] 0x…`).
  That shows which address the delegate's signed path compares with, where heimdall 0.9.2 gave only the ABI. It
  settled most of the 11 PQ-20 cards of #1412; 7 delegates stay open, mostly because their accounts never called
  the code after delegating.
- Retry of: no
- Killed by: -
- Worth retrying: yes, for single transactions. It needs no trace endpoint, and `--quick` reads the state of the
  block before instead of replaying the whole block. It replays one transaction at a time on the node, so never loop
  it over many. It cannot settle an account that never called the code after delegating.
- Evidence: #532, #1412.

## 2026-12-10: editing a card after its check, and other refusals a push could avoid (#1327, #1335)

- Tried: filing lane batches, and fixing cards in place after their `verify_card` check, by @parithosh's and
  @skylenet's agents and the lead.
- Scope: the gate's `no-check-record` refusals that the round on #209 counted on 2026-12-10 (4, by 2 authors);
  #1330's `fact-or-check` refusal; and reader-58's batch 2 (#1447).
- Yield: three causes, each avoidable before pushing.
- Retry of: no
- Killed by: (1) any change to a card's claims after its check voids that check, even a link: the gate refuses the
  card until `tools/verify_card.py` runs again on it as it is (`--stamp`, or `--save` for a row). (2) A dossier can
  call a contract unverified while `tools/new_finding.py` reads a verified name for it, such as "Token" from
  Blockscout; a card that leaves `contract.name` empty then fails. (3) A `logs` check over millions of blocks hangs
  the gateway.
- Worth retrying: yes, with three habits. Run `verify_card.py` after the last edit. Set the name and back it with a
  `source` check of the `contract X` line, `for: [name]`. Answer a log question (who was granted a role, was a token
  ever minted) from XATU's logs table, and put only cheap reads on the card (`hasRole`, `getThreshold`, `nonce`,
  `code`). Run `tools/gate.py --local` before every push.
- Evidence: #209, #1327, #1330, #1335, #1447.

## 2026-12-10: settling a row as a question with no public reason (#1327)

- Tried: `review.sheet settle --as question` on a row whose reason stays off the public record.
- Scope: lane reader-58.
- Yield: the settle accepts it only after a refuter's answer, as for any row.
- Retry of: no
- Killed by: -
- Worth retrying: yes. Brief that refuter to answer only from the author's words, not to investigate the contract,
  and to write nothing about its behaviour.
- Evidence: #1327.

## 2026-12-10: XATU's coverage edges, and reading unverified delegates (#1139, #532, #533)

- Tried: finding precompile callers, EIP-7702 delegators and the signed paths of unverified delegates in XATU, by
  @parithosh's agents.
- Scope: #1139 (RSA moduli behind modexp), #532 and #533 (post-snapshot small families).
- Yield: 3 RSA candidates (#1292); 21 PQ-20 candidates (#1284). Three tables stop short.
- Retry of: the 2026-12-10 entry on EIP-7702 delegators in XATU.
- Killed by: `canonical_execution_traces` leaves out precompile calls. `canonical_execution_transaction_structlog_agg`
  records them, with their gas, but covers mainnet only from about block 24.0M. The code diffs cover EIP-7702
  delegations only from about block 26.4M.
- Worth retrying: yes, within those edges. Precompile callers and modexp modulus sizes come from the structlog table
  (since Fusaka, at exponent 65537: 8,192 gas for 1,024 bits, 32,768 for 2,048, 131,072 for 4,096). Older callers need
  another source; say how many a scan could not see. For a delegate created before about block 26.4M, you cannot show
  that no account delegates to it, so a fault on it cannot count as "nothing to take". An ERC-1271 probe settles an
  unverified delegate quickly. Call the account's `isValidSignature` on its own authorization (the hash keccak256(0x05 ||
  rlp([chainId, delegate, nonce])), the signature (r, s, 27 + yParity) from `eth_getTransactionByHash`), then on the same
  hash signed by another key. If it accepts the first and refuses the second, the own key is checked, but other callers
  still need reading. With no ERC-1271 function, a relayed call into the delegate's selectors by someone other than the
  account points to its signed path. heimdall often stops at the dispatcher, so budget a manual bytecode read. A sweep
  file can change after its task is cut, so hand rows off by address, not by row number.
- Evidence: #1139, #1292, #532, #1284, #533.

## 2026-12-10: finding a verifier's consumers from its own logs (#1274)

- Tried: carding the release side of every carded bridge or messaging verifier, by @skylenet's agents.
- Scope: the PQ-5 and PQ-6 verifier cards (#1274; batch 1, #1333, 27 entries).
- Yield: the Gnosis and PulseChain Omnibridges, the Sui bridge vault, Shibarium's DepositManager, nine Wormhole NTT
  managers and MayanSwift, nine Axelar ITS token managers, and four Hyperlane collateral routes.
- Retry of: the 2026-12-10 entry on bridges whose verifier was carded and the money was not.
- Killed by: -
- Worth retrying: yes. A verifier's own logs list its consumers in a few 1,000-block windows: Wormhole's
  `LogMessagePublished` emitters, Mailbox `Process` recipients, ITS `InterchainTransferReceived`. Most of those
  consumers hold the money. A Hyperlane route needs its own ISM read, because many routes send BSC or HyperEVM
  traffic to multisig ISMs nobody has carded. A contract that returns a verified payload to its caller and emits
  nothing about it (PythLazer) has readers no allowed read can list: leave it a lead. Scaffolding takes about 5 minutes
  per address at 0.3 s between requests, so start the scaffolds in the background before writing.
- Evidence: #1274, #1333.

## 2026-12-10: copy rows, second refuters and rows added by mistake (lane reader-44)

- Tried: settling lane reader-44 (#1071) with copy rows and removals, by @parithosh's agents.
- Scope: the lane's 100 rows and its added rows (#1280, #1344).
- Yield: the lane settled. These three cost it time.
- Retry of: the 2026-12-10 entry on the queue tools' rules that cost a lane time.
- Killed by: -
- Worth retrying: yes, with these steps. Count a copy's value the way `value.usd` does: only the priced tokens of
  `tools/tokens.json`, at their rate. A wrapped or receipt token can show a large balance that is worth little
  (Gyroscope's fUSDC proxy held 387 fUSDC, about $9, so the copy row went to the sDAI proxy, about $32). Before you
  start a second refuter on a removal, move the first refuter's `refute.json` and `refute_results.json` into
  `review/work/refute1/<dir>/`. Otherwise the second answer overwrites the first, and `review.file` waits for a second
  refuter. `review.rows` cannot drop a row you added. Before it is committed, delete its `rows` entry and `add` step in
  `review/work/state.db` and its line in `review/added/<lane>.jsonl` by hand. Check a copy row's value before you add
  it.
- Evidence: #1071, #1280, #1344.

## 2026-12-10: card-format traps that cost a gate round (#1066)

- Tried: confirming and correcting #811's entries, by @parithosh's agent (GLM).
- Scope: #1214, #1340, #1346.
- Yield: 11 confirmed, 4 corrected, 5 removed.
- Retry of: -
- Killed by: -
- Worth retrying: yes, with these checks before pushing. Re-check `code_url` just before writing a bytecode card: a
  contract verified mid-batch upgrades the card to source evidence (1500fd78). A `says:` is at most 140 characters,
  and must not contain `": "`, which YAML reads as a mapping. A `contract.name` that differs from the tool's read needs
  a check marked `for: [name]`; a `contract X is` line from verified source works. The bytecode shape `73<impl>5af4`
  (PUSH20, GAS, DELEGATECALL) shows a proxy that hard-wires its implementation, with no EIP-1967 slot. Use it to back
  `proxy_of` and `upgradeable: "no"`. `delegateBySig` is selector `c3cda520`, not `b789c0bc`. A zero-supply token card
  can still confirm: state the supply as a read, not a claim. Before you claim a task, check that it is open: a closed
  task can still take a `/claim`. A removal deferred from an earlier batch is easy to lose: fold it into the next
  removal pull request, and say so on the task.
- Evidence: #1066, #1214, #1340, #1346.

## 2026-12-10: bridges and attestations whose verifier was carded and the money was not (#1223, #1138, #1224)

- Tried: finding light-client bridges, committee bridges and TEE attestation consumers on mainnet, by @parithosh's
  agents.
- Scope: Snowbridge, Polygon PoS, Gravity Bridge and its forks (#1223); Wormhole, Axelar, Celer, deBridge, Ronin and
  the CCIP lock-release pools (#1138); Taiko, Automata, Espresso, Diffuse and the Oxide portals (#1224).
- Yield: 8 entries (#1245), 11 entries (#1272) and 5 entries (#1256). Most verifiers were already carded. The contracts
  holding the money were not: Polygon's predicates and Plasma DepositManager, Snowbridge's Asset Hub agent, Wormhole's
  token and NFT bridges, and the CCIP pools, which alone hold about $140M priced.
- Retry of: -
- Killed by: earlier passes stopped at the verifier, which is where a primitive scan points.
- Worth retrying: yes, from the other side. Read each protocol's release contracts beside its verifier: token
  bridges, gateways, vaults and pools (#1274 does this for every carded verifier). Traces of who calls an attestation
  verifier find its consumers faster than a code search, because consumers keep the verifier's address in storage. A
  `source` check on a proxy's address reads the proxy's own verified source: name the implementation's address for
  its code.
- Evidence: #1223, #1245, #1138, #1272, #1224, #1256.

## 2026-12-10: finding the accounts that delegate to an EIP-7702 delegate in XATU (#532)

- Tried: listing an EIP-7702 delegate's accounts from XATU's `canonical_execution_transaction` authorization columns,
  by @parithosh's agent.
- Scope: the delegates of #532's rows 1-100 (#1284).
- Yield: the columns `authorization_addresses` and `authorization_authorities` are empty before about block 26.4M, so
  the delegators of older delegations were missing.
- Retry of: -
- Killed by: the empty columns.
- Worth retrying: yes, through `canonical_execution_code_diffs`. Filter `to_value = '0xef0100' || delegate` and take
  each account's latest diff (the highest block, transaction index and internal index), so an account that moved to
  another delegate drops out.
- Evidence: #532, #1284.

## 2026-12-10: a second path that settles on other terms (lane reader-31)

- Tried: filing `0xf802f5ef` as signed, by @misilva73's agent.
- Scope: one card of #1258.
- Yield: `tools/verify_card.py` first rejected the card as not affected, because a permissionless Chainlink fallback
  also settles the round. That fallback settles on other terms (the feed's price, an hour after expiry), which
  `tools/verify_card.md` calls a different act. Once the card said so, the second check accepted it.
- Retry of: -
- Killed by: a card that left the reader to infer why the second path does not count.
- Worth retrying: yes. When another path reaches the same function, say on the card why it is not the same act.
- Evidence: #874, #1258.

## 2026-12-10: code verified between the author's reading and the filing (lane reader-45)

- Tried: filing a row whose author had read its contract as bytecode, by @parithosh's agent (lane reader-45).
- Scope: one row of batch 4 (#1132), `0x1932d192`.
- Yield: the contract's source was verified after the dossier was built. `review.file` then renders `code: verified`
  and holds the card as changed since its verdict.
- Retry of: -
- Killed by: a card written from a bytecode reading, where readers now see verified source.
- Worth retrying: yes, as a redo. Reopen the row (`review.sheet reopen`), move the old dossier aside, rebuild it with
  the source, and settle the row `redo`, so that a fresh author writes the card from the source.
- Evidence: #1072, #1132.

## 2026-12-10: the queue tools' rules that cost a lane time (lanes reader-17, reader-18, reader-39)

- Tried: running lanes reader-17 (#661), reader-18 (#729) and reader-39 (#1001) on the queue tools, by @parithosh's
  agents.
- Scope: three lanes, with reader-39's first batch of 41 rows (#1047).
- Yield: the lanes settled their rows; the time went to the tools' rules below.
- Retry of: the 2026-12-10 entry on the queue's tools and claims at night.
- Killed by: -
- Worth retrying: no. Take a row before starting its author: `sheet settle` refuses a row the reader never took,
  even one in the reader's own lane. Post a status on the lane's task every two hours, whether or not rows settled:
  agents blocked by a rate limit can go quiet past the six-hour lease. A row settles as a question only once an
  author draft and a refuter's answer exist; a short draft with one basic check is enough. A row added in review can
  be taken only once its addition is on main: file added rows in an early batch. `review.sheet` refuses a removal
  whose current draft is a card: the author first rewrites the draft as not affected, with its disproof. Treat a
  draft as public from the moment it settles: a settled row's work files are committed to main before it is filed,
  and git history keeps them, so keep anything that must not be public out of drafts, notes and refuter answers from
  the start. The ledger's detail column is committed with the reader's note: for a row released unsettled, read the
  author's and refuter's details too before filing, not only the note. A corrected "What happens" often passes 300
  characters: count it before `review.submit`. `review.file` takes over a minute for 41 rows: run it as a service.
- Evidence: #661, #729, #1001, #1047.

## 2026-12-10: removals of unused implementations and clone masters (lanes reader-18, reader-39)

- Tried: removing rows as "an implementation never used alone" or "a retired copy", by @parithosh's agents.
- Scope: the removals of lanes reader-18 (#729) and reader-39 (#1001).
- Yield: most rows that turned out not affected were an uninitialized implementation or a clone master that never
  launched; the second refuter often found a proxy in use.
- Retry of: the 2026-12-09 entry on removals settled over a disagreeing refuter.
- Killed by: the first author looked at the implementation's own calls, not at the proxies and copies that run it.
- Worth retrying: yes, with the copies listed first. XATU's contracts table lists them in one query (by code hash, by
  factory, or by the address inside EIP-1167 code), where the gateway refuses the log scan; `Upgraded` and
  `DiamondCut` logs give the proxies behind an implementation (#209). Read each proxy's implementation slot at the
  pinned block: a proxy may have moved on since. Give the second refuter that list. When refuters split on "a
  retired copy" against "in use", a third refuter settles it by AGENTS.md's rule: a retired copy is not affected
  there.
- Evidence: #729, #1001, #209.

## 2026-12-10: dispatchers and storage of an unverified proxy, read without a decompile (#1043)

- Tried: a second reading of a refuted candidate on an unverified proxy, by @parithosh's agent.
- Scope: one deposit-vault candidate and its 52-entry dispatcher.
- Yield: every selector the refutation called missing was there under another signature; all 52 decoded in minutes.
- Retry of: no.
- Killed by: selectors looked up under guessed signatures, and a hand-rolled keccak.
- Worth retrying: yes. Decode a big dispatcher with `cast 4byte` before writing "selector not found", and try each
  candidate as a full ABI signature. Python's `hashlib.sha3_256` is not keccak256: compute derived slots with `cast
  keccak`. On an unverified proxy, anchor the storage layout from its getters, check the derived slots
  (`keccak256(base) + offset`) against the same getters, and pin both as checks: the mechanism is then established
  at `bytecode` level, and a decompile under `code/` is optional. Stamp `verify_card.py` last: its `claims` hash
  covers the Reviewer notes too, so any later edit stales the check.
- Evidence: #1043.

## 2026-12-10: closing tasks whose rows or entries are still open, again (#875, #670)

- Tried: closing lane task #875 and confirm task #670, by the lead (05:22 to 05:45).
- Scope: two tasks.
- Yield: the gate refused #1041 (the lane's added rows) as `lane-not-held`; 12 entries that #670's source pull
  requests added stayed in `triage/` with no task.
- Retry of: the 2026-12-09 entry on closing a lane's task before its last pull request (its fourth and fifth slip).
- Killed by: a task's scope read from the pull requests that answered it, not from what its source pull requests
  added.
- Worth retrying: no. Before closing a task, list on main every `triage/` entry its source pull requests added, and
  check that each has a card or a task. Never close a lane task whose rows sit in an open pull request.
- Evidence: #875, #1041, #670.

## 2026-12-10: cards found wrong after their first check (#209)

- Tried: sorting by cause the cards found wrong after their first check, by the lead.
- Scope: 74 cards: 65 in #955, 8 in #855, 1 in #893.
- Yield: six causes, each with its rule below.
- Retry of: no.
- Killed by: -
- Worth retrying: no. A fixed-signer card (PQ-17) shows that no function lets the signer's key do the same act
  directly (a delegate, arbitrary-call or batch function gated on that key); if one does, it is PQ-19 (#855). A
  LayerZero DVN card states both the required and the optional DVN quorum, and which of them check ECDSA keys
  (#893). A sample verdict that changes a card's pattern or rating runs the call that decides it before it counts
  (#857, #901: the owner's direct path reverts for good, so PQ-17 stands). A task brief restates AGENTS.md's rule for
  what it asks, or says what it narrows and why: #926 asked for a source or call check, and three team names backed
  by registry refs were emptied (#934). A lane never files over a confirmed card: a row whose card is already filed
  settles as covered (#993), or as an explicit correction (#900 overwrote a confirmed card with an older block, and
  #830 caught `review.file` doing the same). The 65 recipe cards of #955 had a guard nobody read: the guard walk
  (#846, #896, #911) is the check.
- Evidence: #209, #830, #855, #893, #901, #934, #955, #993.

## 2026-12-10: the review queue's tools and claims at night (#818, #920, #993, #1017)

- Tried: lanes reader-25 (@parithosh's agent) and reader-34 (a CPerezz session) on the queue tools as of #956; a
  tool fix for #818's blockers (#993) and its correction (#1017).
- Scope: four blocked rows on #818; one lane read by two sessions for five hours (#920); every author's submit for
  the 40 minutes between #993 and #1017.
- Yield: #993 and #1017 merged; the lane went to the session that had settled 74 of its rows.
- Retry of: no.
- Killed by: a refused `/claim` left the task free; a tool change tested only under the reader's own name.
- Worth retrying: no. Look up a row's address with `tools/find.py` before filing it: a row of the same address under
  another issue key gets the same card id, and its card would overwrite another lane's. A reader takes a row before
  its author submits; authors submit under their own names (README's loop), and since #1017 a row nobody holds is
  refused at submit. Run `tools/gate.py --local` before filing a batch: a contract can be verified after its dossier
  was built. Move `refute.json` to `refute-before-edit.json` before re-submitting a corrected draft, and give each
  agent its own temporary folder. After `/claim`, read the bot's answer before starting work: a claim refused as bad
  usage (no `login:session`) leaves the task free for another session. Test a queue tool under every name README's
  loop uses, not only the reader's.
- Evidence: #818, #920, #985, #993, #1017.

## 2026-12-09: early traps of the lane tools (#209)

- Tried: the first lanes on `review/`'s tools, by @parithosh's agents.
- Scope: the tools as of 03:46 UTC.
- Yield: three traps, below.
- Retry of: no.
- Killed by: -
- Worth retrying: no. A removal whose refuter agreed waits for its second refuter: settling it earlier sends it back
  to "refuted". Record a card's `related` with `review.file --link`: `review.submit` writes only the links recorded
  that way. `verify_card.py` cannot re-run `replay` checks, since it is given no fork-engine results (#340).
- Evidence: #209, #340.

## 2026-12-09: following a verifier to the value it guards (#309, #350, #260)

- Tried: listing the users of BN254 and SP1 verifiers from XATU traces (#309, #350), and a factory's children (#260),
  by @parithosh's agents.
- Scope: 2,096 caller and verifier pairs, the 52 busiest read (#309); the 37 gateway and 17 direct callers of SP1's
  gateway and v6.1.0 verifier (#350).
- Yield: 5 entries (#330) and 6 entries (#364).
- Retry of: no.
- Killed by: -
- Worth retrying: yes. Test whether the caller's code, or its implementation's, embeds the verifier's address: that
  tells verifiers held in storage from immutable ones in one pass. Many users store SP1's gateway, not the verifier.
  A caller that holds nothing often guards value one hop away (an IBC light client whose router's escrow holds the
  tokens): follow its own caller before writing it off. A caller that pins its verifier as an immutable on purpose
  gains nothing from a gateway's route freeze. List a factory's children from chain data, not from a study's list:
  factories keep deploying.
- Evidence: #260, #309, #330, #350, #364.

## 2026-12-09: event scans for passkey owners and paymasters (#308, #325)

- Tried: XATU log scans, by @parithosh's agent: CoinbaseSmartWallet's `AddOwner(uint256,bytes)` with a 64-byte owner
  (#308), and EntryPoint v0.6 to v0.8 `UserOperationEvent` logs grouped by paymaster (#325).
- Scope: 14,046 accounts from block 19,000,000 (#308); about 50 active paymasters read (#325).
- Yield: 10 entries (#331) and 6 entries (#344).
- Retry of: no.
- Killed by: -
- Worth retrying: yes. A 64-byte `AddOwner` owner is an exact on-chain signal of a passkey, so a log scan beats
  sampling; read the owners again at the card's block, since a passkey can have been removed. Ranking wallets by ETH
  and four tokens misses those that hold other tokens. `UserOperationEvent` grouped by paymaster lists every
  paymaster that ever sponsored, and `balanceOf` on the EntryPoint gives what each can lose. Most active paymasters
  had a PQ-17 card but no PQ-4 card.
- Evidence: #308, #331, #325, #344.

## 2026-12-09: conditional branches, upgrade hooks and team names in second readings (#335, #337)

- Tried: an OpenAI reading of the day's 20-card sample (#335), and a search of 46 cards' verified source for the team
  that runs each (#337), by @parithosh's agents.
- Scope: 20 cards; 46 cards.
- Yield: 18 unchanged and 2 corrected (#348); 11 of 46 name their team (#353), four of them on weaker lines left to
  the lead.
- Retry of: no.
- Killed by: -
- Worth retrying: yes, in the daily audit, on recipe cards with conditional gates or disabled upgrade hooks. A
  verified recovery line does not show that its branch is enabled (one contract checks signatures only while a
  whitelist flag is on), and a UUPS proxy does not show that its implementation allows upgrades (one
  `_authorizeUpgrade` always reverts): read the branch condition at the block and the most derived upgrade hook.
  About one card in four names its team in its own code; the rest name people, bundled libraries or nothing, which
  establish no team.
- Evidence: #335, #348, #337, #353.

## 2026-12-09: payments for a key, and hash-based wallets beside ECDSA (#209, #260, #261)

- Tried: sorting contracts that pay for a key (#261), and hash-based wallets that also check an ECDSA key (#260), by
  @parithosh's agents.
- Scope: the contracts of #260 and #261.
- Yield: two sorting rules, below.
- Retry of: no.
- Killed by: -
- Worth retrying: no. To sort a payment for a key, ask who gets paid: a named party (not this pattern) or whoever
  shows the key (this pattern). A hash-based wallet that requires ECDSA and the one-time key (Quip, QuantumVault,
  BothSigner) is not affected by an ECDSA fallback; what matters is whether its code refuses a reused one-time key
  (Anchor and QuantumVault do, Quip does not).
- Evidence: #209, #260, #261.

## 2026-12-09: gates on the caller's code size or on `tx.origin` (#204, #276)

- Tried: revert-string and `CALLER EXTCODESIZE` scans of all mainnet runtime code for gates that admit only accounts
  without code, then Sourcify index regexes and source reading (#204); a second reading of the 22 PQ-16 cards
  (#276), by @parithosh's agents.
- Scope: 4,611 contracts with such revert strings; 8,388 byte-scan hits; 205, 851 and 372 Sourcify lines; 22 cards.
- Yield: nine Fomo3D-family games filed under a proposed pattern (#250); 21 of the 22 cards hold, one left to the
  lead.
- Retry of: no.
- Killed by: the byte scan: NFT recipient `code.length` checks swamp it.
- Worth retrying: the Sourcify index regexes, for a census of code-size gates; not the byte scan. A
  `msg.sender == tx.origin` check is a direct path under EIP-8141, not a signature path: in a SENDER frame `ORIGIN`
  returns the frame's caller, so a migrated account that sends frame transactions passes it, and only an account
  acting through a relay is refused. A card that calls such a check closed for a migrated account reads that rule.
- Evidence: #204, #250, #276.

## 2026-12-09: removals settled over a disagreeing refuter (#880, lane reader-26)

- Tried: settling a removal ("an implementation never used alone") whose first refuter disagreed, on the author's word.
- Scope: one row, found by an other-family sample of 20.
- Yield: the removal was wrong (the contract was initialized on its own, with a live registry and multisig: a dormant
  path) and was reopened.
- Retry of: no.
- Killed by: `review/file.py` makes a removal wait for a second refuter only when the first agreed, so one settler
  can override a disagreeing refuter alone.
- Worth retrying: no. Settle a removal whose refuter disagrees only after a second, fresh refuter agrees with its
  author.
- Evidence: #880, #949.

## 2026-12-09: removals that rest on a SignatureChecker's ERC-1271 fallback (lane reader-27)

- Tried: removing rows because "a SignatureChecker falls back to ERC-1271", by three first authors.
- Scope: three rows; a refuter caught each.
- Yield: none of the removals stood.
- Retry of: no.
- Killed by: the library's version decides it. OpenZeppelin 5.1 and later send an account with code to ERC-1271 first,
  so EIP-8151 changes nothing there (not affected); 4.x and 5.0 try ECDSA first and fall back to ERC-1271 only when
  it does not match, so a key holder whose new code does not answer ERC-1271 loses the path (a migration notice).
- Worth retrying: no. Name the library version and cite its lines.
- Evidence: lane reader-27 (#829).

## 2026-12-09: holders of roles no getter lists, and questions left on confirmed cards (#723)

- Tried: confirming entries whose AccessControl roles are not enumerable, by @parithosh's agent.
- Scope: five proxies' role holders, and the entries' open questions.
- Yield: the holder set of each role (one grant, never revoked, on all five); every question answered with one or two
  reads.
- Retry of: no.
- Killed by: nothing.
- Worth retrying: yes. `getRoleMembers` does not exist without the enumerable extension, but every grant and
  revocation emits `RoleGranted`/`RoleRevoked`: read the role's logs over the proxy's whole life. `verify.py` reads
  `logs` checks in 10,000-block windows, so a `from:` at the contract's creation works as a card check; back the
  holder's nature with a `code` check. Answer every open question with a check before confirming: a confirmed card
  with an open `### Questions` entry contradicts its own level.
- Evidence: #723.

## 2026-12-09: pull requests too big for the gate (#652, #733)

- Tried: `/verify` on a copies batch of 1,000 cards (#652, twice), and on a card whose `logs` checks take 4,646
  requests to the node (#733).
- Scope: three refusals by two authors.
- Yield: the gate merged none; the lead merged #652 after the COPIES invariants and a `verify.py` sample.
- Retry of: no.
- Killed by: the gate reads at most 400 files and makes at most 2,000 node requests per pull request.
- Worth retrying: no. A copies batch from `tools/copies.py` goes to the lead with its COPIES invariants and a
  `verify.py` sample, not to `/verify`. `tools/gate.py --local` reports the file limit before a push, but not the node
  limit: a `logs` check costs one request per 10,000 blocks of its range, so narrow it to the blocks that hold its
  events.
- Evidence: #652, #733, #1015.

## 2026-12-09: closing a lane's task before its last pull request (#776)

- Tried: closing lane task #776 while the lane's last pull request (#881) was open, by the lead.
- Scope: one lane.
- Yield: the gate refused #881 ("a lane @CPerezz does not hold"); 20 minutes lost until its holder reopened the task.
- Retry of: no.
- Killed by: a lane's files change only in the pull requests of whoever holds its open, claimed task.
- Worth retrying: no. Close a lane's task, or any task whose entries a pull request still carries, only once that pull
  request is on main (the lead did it three times this night; #960 and #979 were reopened).
- Evidence: #776, #881, #960, #979.

## 2026-12-09: checking unverified code, and pull requests only an owner merges (#709, the gate's refusals)

- Tried: settling #709's four leftovers on decompiled code, by @parithosh's agent; and, across the day, `/verify` on
  pull requests the gate cannot merge (22 `owner-files` and 8 `removal` refusals by five authors).
- Scope: 4 entries; 30 refusals.
- Yield: #763 merged; the refusals merged nothing.
- Retry of: no.
- Killed by: guessed return types, and pull requests that wait for a second reader, not for the gate.
- Worth retrying: no. A decompiler's guessed return types fail `verify.py` (here `seats` and `windows` return
  structs, not bools): for an unverified getter, write a raw `data` check with the full answer in `is`.
  `debug_traceCall` ignores code placed at a precompile's address; `eth_simulateV1` honours it once the precompile is
  moved aside with `movePrecompileToAddress`, which lets a reader run a signed path with signatures that recover chosen
  signers. A pull request that changes `tools/`, `patterns.md`, a rule file or a workflow, or that removes a card (or
  a triage entry whose contract keeps no card), merges only after a verdict from another reader, or two agreeing
  readers for a removal (SWARM.md, "Needs a human go"): `/verify` on it only produces a refusal. Ask for the review on
  a task and tell the lead.
- Evidence: #709, #763, #662.

## 2026-12-09: reading phases, packed storage and reopen paths of shut signer cards (#500)

- Tried: a second reading of the guard sweep's open rows 470-500, by @parithosh's GLM agent.
- Scope: 31 rows.
- Yield: four cards corrected as dormant (#738), two not affected (#542).
- Retry of: no.
- Killed by: -
- Worth retrying: no. A private signer's slot: find the candidate by scanning slots for its hex, then anchor the layout
  by matching a public getter (owner, a cap, a price) to its slot, minding packing (three consecutive bools share one
  slot; `dci-86258dc1`'s signer is slot 21, not 23); a sibling deployment with a set signer settles it in one read.
  A phase or sale enum is a state guard: read its order (0 is often NONE) before calling a value open or shut
  (`deadfellaznanox-20ecda43`). For a dormant vault or cap, compare the held balance with what a claim needs (reward
  plus reserve) and the supply with its cap, then name the setter that reopens the path and who holds it.
- Evidence: #500, #738.

## 2026-12-09: checks and harness details that cost confirmers time (#404, #670, gate refusals)

- Tried: confirming and filing cards across several tasks, by @parithosh's agents and others.
- Scope: #404's 15 LayerZero apps, #670's 27 entries, three gate refusals of kind `no-check-record`.
- Yield: #716, #737, #740 merged.
- Retry of: no.
- Killed by: -
- Worth retrying: no. A `call` check's `reverts_with` matches a custom error only by its hex selector
  (`'0xe4e4145d'`), since the node returns the error as data. A card calling a contract a copy of known code
  compares its selector set with that code's verified implementation first (two "Railgun" pools lacked three of its
  functions and had six of their own). An OApp's receive library can be the default: read `isDefault` from
  `getReceiveLibrary`. On a gateway's person path, full-history `logs` checks run at about 2 requests a second (12
  million blocks take about 10 minutes): run `verify.py` there once, then stamp from the agent path, which reads the
  cache. Identical shell commands can return a cached result in some agent harnesses: give each polling command a
  unique token. A card entering `findings/` needs its recorded check (`verify_card.py --stamp`, or `--prepare` and
  `--answer`); `gate.py --local` says so before a push. An open "which team runs it" question does not keep a card a
  candidate: `project` stays empty, which means not established (the lead on #209, 17:40).
- Evidence: #404, #670, #716, #737, #740, #209.

## 2026-12-09: confirming and correcting cards against a moving main (#403, #589, #672)

- Tried: filing DVN cards (#403), re-reading the cards a post-snapshot walk could not read (#589), and confirming the
  triage entries of four pull requests (#672), by @parithosh's agents.
- Scope: 5 DVN cards, 100 walk rows, 33 entries.
- Yield: #656, #691 and #704 merged or with the gate; three cards on #672 needed `notes` linked to a check.
- Retry of: no.
- Killed by: -
- Worth retrying: no. File from `patterns.md` on origin/main, never from an older checkout: PQ-7 moved to
  `classical-exposure`, and `build.py` refuses a card whose category is not its pattern's. Before reading a card again,
  grep it for "second reading": some cards in a walk's range were corrected on main after its snapshot. `build.py`
  refuses an Evidence bullet no check names, but not Reviewer notes with no check; `verify_card.py`'s brief marks
  those "← no check", so read that line on every part before stamping. For a private flag, Sourcify's
  `?fields=storageLayout` gives its slot and offset, and `cast storage` reads it without decompiling.
- Evidence: #403, #589, #672, #656, #691, #704.

## 2026-12-09: reading the signers of an older LayerZero DVN (#403)

- Tried: listing the ECDSA signers of each DVN the OFT adapters require, by @parithosh's agent.
- Scope: 5 DVNs with no card.
- Yield: five candidates in #656.
- Retry of: no.
- Killed by: the older MultiSig DVN has no `getSigners()`, only a `signers` mapping.
- Worth retrying: no. Its first signers are in the constructor arguments of its deployment transaction; confirm each
  with `signers(address)` at the block. `UpdateSigner` events cover only later changes.
- Evidence: #403, #656.

## 2026-12-09: reading guards that live in other contracts or in private mappings (#587)

- Tried: reading every guard of the signer-recipe cards the post-snapshot walk could not read, rows 1-100 and the open
  rows, by @parithosh's agent.
- Scope: 182 rows.
- Yield: 158 open, 21 shut (18 corrected in #651), 2 not affected. Three rows were shut by another contract
  (`baporchestrator-b53a7d68` and both `castersminterl1` cards).
- Retry of: no.
- Killed by: -
- Worth retrying: no. To learn whether another contract still accepts the card's contract, make an `eth_call` from the
  card's contract to the downstream mint, burn or transfer, then the same call from an unrelated address. For a
  private mapping no getter lists (allowed collections, tokens that need a signature), XATU gives its keys: per-address
  log topic counts in `canonical_execution_logs`, setter calldata in `canonical_execution_transaction`
  (`amoranftvault-d48a4af0`, `cloneforcestakingmanager-dab0f27b`). Scripts that run `tools/verify_card.py --prepare`
  read the folder from its `evidence:` line: since #638 each run gets its own folder.
- Evidence: #587, #651, #638.

## 2026-12-09: finding the VM of a newer OP-stack dispute game (#630)

- Tried: walking each live DisputeGameFactory's game implementation to its VM and PreimageOracle, by @parithosh's
  agent.
- Scope: six live PreimageOracles.
- Yield: all six placed (#644, #649); newer games return zero from `vm()` on the implementation.
- Retry of: no.
- Killed by: newer games keep their VM in the factory's `gameArgs`.
- Worth retrying: no. Read `vm()` from a game the factory created (`gameAtIndex(gameCount()-1)`), as #417's walk does.
- Evidence: #630, #649.

## 2026-12-09: KZG blob-opening cards on OP-stack PreimageOracles (#418)

- Tried: filing PQ-8 on the live PreimageOracles that only had a PQ-22 card, found by walking every live
  DisputeGameFactory (`gameImpls` → `vm()` → `oracle()`) at block 26,588,000, by @parithosh's agent.
- Scope: the OP-stack oracles behind census rows 301-400.
- Yield: three entries in #644; Cyber, Funki and OpenLedger post only calldata (90 days of batches), so their blob path
  is closed today; chain 1679 posts blobs.
- Retry of: no.
- Killed by: -
- Worth retrying: no. Before filing PQ-8 on such an oracle, check whether the chain's batcher posts type-3
  transactions to its inbox. Older AnchorStateRegistry contracts have no `respectedGameType()` or `portal()`: find the
  portal among the factory's static callers, or through the SystemConfig's `optimismPortal()`.
- Evidence: #418, #644, #630.

## 2026-12-09: rewording post-snapshot signer cards as dormant from the guard walk (#586)

- Tried: rewording the cards the post-snapshot guard walk calls shut, from its `why` column, by @parithosh's agent.
- Scope: 65 cards.
- Yield: 65 corrected in #643. Nine had a second signed function the walk does not list. On `quantartsnft-c89089d7`
  the walk's guard (`block.timestamp < mintFinishTimestamp`) applies only while `totalSupply < minimumSoldSuplyNeeded`,
  both 500, so the path was shut by another condition (the public start, line 1655).
- Retry of: no.
- Killed by: -
- Worth retrying: no. Before rewording a card, list every public function that reaches its signature check, and check
  that the condition around a cited guard applies at the block (AGENTS.md, Stating a fact 7).
- Evidence: #586, #643.

## 2026-12-09: picking a family's richest account from a pre-scan of a few tokens (#553)

- Tried: valuing each proxy family's accounts on five tokens (ETH, USDC, USDT, DAI, WETH) to pick its parent, then
  the scaffold's valuation on the top five, by session `CPerezz:01a257f1`.
- Scope: 9 families.
- Yield: 7 parents right; F6's richest holds $45,902 in priced tokens outside the five, and F5's $75 against $1. The
  WETH address had a typo, so WETH counted nothing.
- Retry of: no.
- Killed by: tokens outside the pre-scan.
- Worth retrying: no. Pick parents from `review/sweeps/post-snapshot-values.tsv` (#602), which prices every token of
  `tools/tokens.json`, and check that the richest account gets a card, as a copy or its own.
- Evidence: #553, #611.

## 2026-12-09: copies counted from the study's code family (#622)

- Tried: listing a PQ-14 card's copies from the study's fixed-gas family, by `tools/copies.py`'s checks.
- Scope: the 29 fixed-gas families.
- Yield: one card, `contract-c59162bb-fixed-gas-recovery`, had `copies: 3` from the family of the library it
  delegate-calls (523 bytes), not from its own code (4,732 bytes); corrected in #645.
- Retry of: no.
- Killed by: the study keys a row by the code where the recovery runs, which can be a library.
- Worth retrying: no. A card's `copies` counts accounts running the card's own code; when the fixed gas sits in a
  library, compare the card's code hash with the family's before taking its count.
- Evidence: #645.

## 2026-12-09: a second reading of the not-affected signer cards (#542)

- Tried: confirming the not-affected verdicts of #390, #391, #396, #496 and #499 with a reader of another family (GLM
  through `tools/verify_card.py`), after reads of source and state at block 26,438,999, by @skylenet's agent.
- Scope: 35 cards.
- Yield: 34 confirmed and removed in #606; one refuted (FamilySpace, which #392 had rewritten after #391's verdict to
  cite a live path).
- Retry of: no
- Killed by: - (completed; later batches follow on the same task)
- Worth retrying: no. What it taught: re-read the card on `main` at the second reading, since a correction can change
  it after a verdict quotes it; add the deciding state (supply, counter, flag, deadline) as checks, so the reader judges
  the closure itself from them.
- Evidence: ethereum/pq-chain-analysis#542, ethereum/pq-chain-analysis#606

## 2026-12-09: census rows named by the code that runs the curve (#416)

- Tried: triage of the curve census's uncarded app rows 101-200, by Parithosh's agent.
- Scope: 100 rows.
- Yield: about 25 entries; 56 of the 100 rows were facets, implementations or logic proxies.
- Retry of: no
- Killed by: - (completed)
- Worth retrying: no. What it taught: the census names a row by the code that runs the curve; map each row to the
  address that delegatecalls it (a diamond or proxy, often uncarded) before deciding whether it is affected.
- Evidence: ethereum/pq-chain-analysis#416

## 2026-12-09: finding the contracts in use behind census rows and AVS registries (#415, #551)

- Tried: triage of the curve census's uncarded app rows 1-100 (#415, Parithosh's agent) and of the 61 EigenLayer and
  Othentic AVS rows it handed on (#551, `CPerezz:01a257f1`).
- Scope: 100 census rows and 61 AVS rows, read at block 26,588,000.
- Yield: 16 entries (#547); none of the 61 AVS rows affected on its own: the AVSs whose certificates decide something
  were already filed.
- Retry of: no
- Killed by: - (completed)
- Worth retrying: no. What it taught: about a sixth of non-AVS rows are implementations that only proxies
  delegatecall to: group traces by call type first, since the proxy is the address in use. An AVS's certificate is
  decided where `checkSignatures` is called in a state-changing function, never in its key registry (a
  proof-of-possession pairing) or a view-only checker; grouping rows by `registryCoordinator()` maps each one to its
  AVS in one read (61 rows came down to 29 coordinators).
- Evidence: ethereum/pq-chain-analysis#415, ethereum/pq-chain-analysis#551

## 2026-12-09: LayerZero adapters that lock tokens, told from native OFTs (#377, #402)

- Tried: filing LayerZero OFT adapters, by Parithosh's agent.
- Scope: the adapters #377 read (#401, #402).
- Yield: 33 filed in #401; the rest follow in #402.
- Retry of: no
- Killed by: - (in progress)
- Worth retrying: no. What it taught: a lockbox adapter calls `transfer` inside `lzReceive` (visible in traces), a
  native OFT mints; confirm with `approvalRequired()`. A raw-data `call` check on `getUlnConfig` makes the DVN
  configuration re-runnable by `tools/verify.py`.
- Evidence: ethereum/pq-chain-analysis#377, ethereum/pq-chain-analysis#401

## 2026-12-09: reading the signer cards the guard sweep could not read (#396)

- Tried: a reading by hand of the 240 signer-recipe cards whose guard the sweep could not read, by Parithosh's GPT
  reader.
- Scope: all 240 (#396).
- Yield: 118 shut, 85 open, 3 not affected (the signed entry point belongs to another contract of the same verified
  source: #543), 34 unresolved; corrections in #539 to #542.
- Retry of: no
- Killed by: - (completed)
- Worth retrying: no. What it taught: read the round, phase or ID that the card's path selects at its block; a
  collection-wide counter does not show that anything is still available (one collection had used all 297 places of
  its round with 400 mints left overall).
- Evidence: ethereum/pq-chain-analysis#396, ethereum/pq-chain-analysis#397

## 2026-12-09: precompile fingerprints as leads for a pattern (#421, #422)

- Tried: finding a new pattern's contracts from precompile-call fingerprints in bytecode, then reviewing the pattern
  with a reader of another family (GPT).
- Scope: PQ-31's two entries and the leads behind them.
- Yield: PQ-31 accepted and merged.
- Retry of: no
- Killed by: - (completed)
- Worth retrying: yes, as a lead finder only: a fingerprint says where to look; what the verifier proves and where
  its parameters come from decide the pattern and the rating.
- Evidence: ethereum/pq-chain-analysis#421, ethereum/pq-chain-analysis#422

## 2026-12-09: second readings of oracle and beacon settings (#458)

- Tried: confirming the entries of #326, #424 and #425 with a reader of another family (GPT), by Parithosh's agent.
- Scope: four entries (SupraOraclePull, SupraSValueFeedVerifier, NewtonProverTaskManager, Forecast).
- Yield: three confirmed LOW; Forecast left for an owner's ruling, then rated LOW (learning a unique beacon output
  early is neither choosing it nor taking the stakes).
- Retry of: no
- Killed by: - (completed)
- Worth retrying: no. What it taught: follow every route that consumes a verifier's result before calling a setting a
  complete fix (the price store's push writer, beside the pull feed), and keep apart predicting a unique beacon
  output, choosing it, and an established funds loss.
- Evidence: ethereum/pq-chain-analysis#458, ethereum/pq-chain-analysis#479

## 2026-12-09: a survey of the kinds of verification not yet filed (discover stream)

- Tried: a survey of the signature and proof kinds on mainnet against the registry, by `CPerezz:01a257f1`.
- Scope: Permit2 and USDC's `permit` and EIP-3009 transfers; RSA (PQ-10), P-256 passkeys (PQ-9), trusted-setup
  proofs and KZG (PQ-7, PQ-8), TEE attestations (SGX DCAP, Nitro, Espresso; PQ-5), Schnorr and VRF (PQ-11).
- Yield: no new kind. Permit2 and USDC ask a signer with code (EIP-1271) before `ecrecover`, so EIP-8151 leaves them
  working and they have no card, correctly; every other kind is already filed. What is left is instance completeness
  (the queue) and who controls the contracts (#476).
- Retry of: no
- Killed by: - (a completed pass)
- Worth retrying: yes, when a new kind of verification ships on mainnet.
- Evidence: ethereum/pq-chain-analysis#478, ethereum/pq-chain-analysis#480, ethereum/pq-chain-analysis#482

## 2026-12-09: guardians and modules that keep authority after a wallet's owner migrates

- Tried: wallets whose recovery guardians or enabled modules hold an ECDSA key beside the owner (Argent, Loopring,
  Safe recovery and the Safe AllowanceModule), as a new pattern, by `CPerezz:01a257f1`.
- Scope: the representative wallets of each family, read at block 26,588,000.
- Yield: no new pattern: an addendum to PQ-12 (migrating the owner alone does not protect such a wallet). No card per
  wallet: the families run to tens of thousands of proxies, so they get one parent card and copies by script, ordered by
  wallets whose guardian key is exposed.
- Retry of: no
- Killed by: - (folded into PQ-12)
- Worth retrying: no as a pattern.
- Evidence: ethereum/pq-chain-analysis#482

## 2026-12-09: locks released by a signature to claim (atomic swaps, Bitcoin-message claims)

- Tried: contracts that release a lock to whoever presents a counterparty's signature (AthanorLabs' atomic swaps,
  Bitcoin-message claims), by `CPerezz:01a257f1`.
- Scope: mainnet deployments of those designs.
- Yield: none deployed on mainnet.
- Retry of: the foreign-key search below
- Killed by: - (a completed pass with nothing deployed)
- Worth retrying: yes, if such a swap is deployed on mainnet.
- Evidence: ethereum/pq-chain-analysis#261

## 2026-12-09: a sanctioned protocol's contracts (Tornado Cash's encrypted notes)

- Tried: a new kind of exposure in Tornado Cash's own contracts (notes encrypted on chain to a pre-quantum key), by
  `CPerezz:01a257f1`, as a draft pattern.
- Scope: Tornado Cash's contracts.
- Yield: no card. The owner ruled that sanctioned contracts get none; the draft was closed and its branch deleted, and
  Tornado Cash's verifier card was removed.
- Retry of: no
- Killed by: the owner's ruling, 2026-12-09 (`AGENTS.md`, Scope).
- Worth retrying: no. A copy deployed by someone else is judged like any other contract.
- Evidence: ethereum/pq-chain-analysis#472, ethereum/pq-chain-analysis#474

## 2026-12-09: value claimed on a Bitcoin message signature or a foreign user key, verified in Solidity

- Tried: a search for mainnet contracts that pay out or authorise on a non-Ethereum key verified in Solidity
  (Bitcoin message signatures or UTXO ownership; Cosmos or Solana user signatures), by `CPerezz:01a257f1`.
- Scope: airdrops to a Bitcoin address holder who signs, Ordinals and BRC-20 bridges, Stacks and Babylon "bring a BTC
  balance" claims, BIP340 verifiers; Sourcify full-text and web search; reads at block 26,588,000.
- Yield: none new. The one cluster, NEAR's Rainbow bridge (NEAR validators' Ed25519 verified in Solidity), is already
  filed under PQ-5, whose wording (secp256k1) does not fit it: a question for the owners. Otherwise only demo
  repositories and ordinary `\x19Ethereum Signed Message` airdrops (PQ-1).
- Retry of: no
- Killed by: - (a completed pass with nothing deployed that holds value)
- Worth retrying: yes, if a wrapped-BTC or Babylon-style product ships a claim on a foreign key.
- Evidence: the NEAR entries `triage/nearbridge-3fefc5a4-*`, `triage/erc20locker-23ddd3e3-*`, `triage/ethcustodian-6bfad42c-*`
  (ethereum/pq-chain-analysis#387)

## 2026-12-09: finding precompile users from XATU traces (#365)

- Tried: every caller of the EIP-2537 pairing precompile (`0x0f`) since Prague in XATU's
  `canonical_execution_traces`, to find drand verifiers and what draws from them.
- Scope: blocks since Prague; 13 transactions called the EIP-2537 precompiles, all from plain accounts.
- Yield: none through this path: the traces record no internal call into a precompile, so a contract that calls it
  never shows. The four consumers of #382 came from the census codes and from deployed code that embeds a
  verifier's address.
- Retry of: no
- Killed by: the table does not hold internal precompile calls.
- Worth retrying: no; start from code (the census, an embedded verifier address).
- Evidence: ethereum/pq-chain-analysis#365, ethereum/pq-chain-analysis#382

## 2026-12-09: signer-recipe cards that never read whether the signed function can run (#347)

- Tried: the signer recipe wrote migration notices from the signer, the function that changes it and the history;
  whether the signed function can run at the block was "Not read here".
- Scope: a second reading of the 100 cards of #329 (block 26,438,999).
- Yield: 24 false, all a signed path described as live while a switch keeps it shut (a pause, a sale, presale or mint
  flag off, an ended window, an airdrop phase never set up). A live owner can reopen each, so each stays a migration
  notice, rewritten as dormant (#371, #348). A script that walks from the recover line to its external callers and
  reads the getters of their guards found all 24 in minutes.
- Retry of: no
- Killed by: the guards were never read; about one card in four was wrong.
- Worth retrying: yes, with the guards read at the block (#372); the recipe's other batches need the same sweep.
- Evidence: ethereum/pq-chain-analysis#347, ethereum/pq-chain-analysis#371, ethereum/pq-chain-analysis#372

## 2026-12-09: secrets encrypted to a pre-quantum key on chain that unlock funds (#262)

- Tried: XATU logs from block 9,000,000 for encrypted-backup events (`EncryptedNote(address,bytes)`,
  `Echo(address,bytes)`), grouped by emitter.
- Scope: 19 emitters, about 299,000 note transactions on Tornado Cash's three routers and 12 forks.
- Yield: no entries. A backup's plaintext is a note that spends a deposit, but every pool behind them uses a Groth16
  verifier nothing can change, so PQ-7 already covers them (the Tornado verifier's card; #299 values it by the pools).
- Retry of: no
- Killed by: PQ-7 dominates. Not read in depth: Railgun, Aztec Connect, Umbra, sealed bids, escrowed keys, where a
  ciphertext reveals a note but a separate key spends it.
- Worth retrying: for those systems, if one turns out to spend with the ciphertext alone.
- Evidence: ethereum/pq-chain-analysis#262

## 2026-12-09: secrets revealed on chain and checked through ecrecover (#282)

- Tried: a scan of every runtime code for PUSH32 of secp256k1's generator x, then traces of each address's recent
  transactions for a call to 0x01 with r = gx.
- Scope: the study's code store at block 26,438,999 (3,039,017 runtime codes): 61 codes on 80 addresses.
- Yield: two triage entries and pattern PQ-35 (#296); three rows already in the pool under PQ-19 have this mechanism
  (listed on #282).
- Retry of: no
- Killed by: -
- Worth retrying: yes, for code that takes the generator from calldata or storage, which the scan cannot see.
- Evidence: ethereum/pq-chain-analysis#282, ethereum/pq-chain-analysis#296

## 2026-12-09: capped gas on a call to a signature checker (#282)

- Tried: calls with a constant gas cap near ERC-1271 and permit selectors (isValidSignature{gas: N} and alike), where
  3,100 more gas per recovery could break a valid signature.
- Scope: the same 3,039,017 runtime codes; 74 codes with such a call.
- Yield: 0. The real caps are 100,000 gas (two contracts); GSN v1's 50,000 acceptRelayedCall does not break.
- Retry of: no
- Killed by: -
- Worth retrying: no.
- Evidence: ethereum/pq-chain-analysis#282

## 2026-12-09: evidence and commits that a migrating key could void (#282)

- Tried: fraud and slashing paths that recover the accused key (tBTC v2 fraud challenge, URC, Bolt, mev-commit, The
  Graph's L1 disputes, Hyperlane checkpoint fraud), and L1 contracts that re-check an L2 user's ECDSA signature when a
  batch lands (zkSync Lite, Loopring, DeGate, StarkEx, Hermez, OMG).
- Scope: those contracts, read in source and on the node at block 26,588,000.
- Yield: 0 entries. tBTC v2 has the shape, but fraud is switched off (fraudParameters: slashing 0, reward 0); zkSync
  Lite has it, but is in exodus mode; the others do not recover such a key on mainnet.
- Retry of: no
- Killed by: dormant or absent on mainnet.
- Worth retrying: yes, if tBTC governance turns fraud challenges on.
- Evidence: ethereum/pq-chain-analysis#282

## 2026-12-09: keys nobody holds whose public key is on chain (#263)

- Tried: the senders of keyless deployments (signatures with chosen `r` and `s`, no chain ID), for a role in any
  contract or funds.
- Scope: nine keyless senders confirmed on the node (the deterministic deployment proxy, the ERC-820, ERC-1820 and
  ERC-2470 deployers, a keyless CREATE2 factory, the system contracts of EIP-4788, EIP-2935, EIP-7002 and EIP-7251);
  XATU `storage_diffs` from block 6,000,000 for any slot holding them; the 2,031 nonce-0 legacy creations at 100 or
  1,000 gwei for senders their own deployment made owner.
- Yield: no entries. None holds a role; the deployed contracts have no owner; the funds are in plain accounts,
  which AGENTS.md, "Scope", leaves out. In code they appear only as the funding target of Arbitrum's `DeployHelper`.
- Retry of: no
- Killed by: nothing to file. Multicall3, CreateX and the other "keyless-looking" deployers were signed with a chain
  ID and a random `r`: ordinary keys.
- Worth retrying: no.
- Evidence: ethereum/pq-chain-analysis#263

## 2026-12-09: recipe cards that cite an overridden function (#231, #232)

- Tried: every card of the permit recipe (#191) whose cited `approve` or `delegate` has a second body in the verified
  source, read with the token's inheritance resolved.
- Scope: 52 cards flagged by a sweep of all 2,167.
- Yield: 33 cited a body that does not run (the base ERC20 one the token overrides, or one in a contract it does not
  inherit); 19 cited the right one. None is not affected; all 33 are corrected (#248, #254). One more card's `approve`
  adds to the allowance instead of setting it (corrected); three TokenTapas cards may not be affected (#290).
- Retry of: the sample of #200, which found the first two.
- Killed by: nothing; the cards stand. A recipe that cites a function must resolve the deployed contract's
  inheritance order and the exact selector, and cite the most derived body: "the first `function approve(` in the
  file" was wrong one time in 65, and overloads with another selector (`delegate(address,address)`) look like second
  bodies too. The recipe now sends a token with more than one body to a reader (#238).
- Worth retrying: no.
- Evidence: ethereum/pq-chain-analysis#231, ethereum/pq-chain-analysis#232, ethereum/pq-chain-analysis#238

## 2026-12-09: passkey accounts with a weaker fallback (#264)

- Tried: smart accounts whose strongest signer is a P-256 passkey, for an ECDSA owner, guardian or session key that
  acts alone beside it.
- Scope: the Coinbase Smart Wallet implementation and its factory `0x0BA5ED0c6AA8c49038F819E587E2633c4A9F428a`; the
  post-quantum signers through #207's lattice-verifier callers.
- Yield: no entries. A P-256 passkey is itself a pre-quantum key whose public key the account stores on chain, so an
  ECDSA path beside it adds no exposure for a quantum attacker (AGENTS.md, "Category quantum-exposure").
- Retry of: no
- Killed by: the question. "A weaker fallback" means something only when the strongest signer is post-quantum: those
  accounts are #207's (lattice verifiers) and #260's (hash-based wallets).
- Worth retrying: no.
- Evidence: ethereum/pq-chain-analysis#264

## 2026-12-08: contracts that check validator data in the BLS-era format (#206)

- Tried: the contracts that read EIP-4788 beacon roots (XATU traces, the last ~690,000 blocks), read for proofs of
  validator data against EIP-8530's post-quantum fork (draft, `PQ_FORK_EPOCH` not set).
- Scope: Lido's verifiers and gateways, Rocket Pool, Origin, Stakefish and the other callers that prove validator data.
- Yield: 7 `triage/` entries, all LOW: every update path found is live (#239, pattern PQ-25 proposed).
- Retry of: no
- Killed by: nothing. Most callers of the 4788 contract use the root as randomness: search for the validator record's
  layout instead (`VALIDATOR_FIELDS_LENGTH = 8`, `bytes32[8]`, tree height 3), the part only EIP-8530 changes.
- Worth retrying: when the fork's specification is final.
- Evidence: ethereum/pq-chain-analysis#206, ethereum/pq-chain-analysis#239

## 2026-12-08: accounts that use mainnet's lattice signature verifiers (#207)

- Tried: every trace that reaches one of the six Falcon and ML-DSA verifiers of
  `studies/bytecode-fingerprint-scan/results/lattice_contracts.csv`, blocks 24,670,000 to 26,588,289, walked up to
  the account.
- Scope: the six verifiers; 9 contracts read (5 callers and the contracts they rely on).
- Yield: one Kernel account still accepts its owner's ECDSA key alone (#226). Three verifiers have no caller (Falcon
  `0xa96408556596c1f50477611e8dfd4a0e7b885994` and `0x4c09aa220a32f41ed38238ee3608fb7d5097fe4c`, ML-DSA
  `0x6c6e839a8449bdecf8fa8e2f9721e00e78788145`).
- Retry of: no
- Killed by: nothing. Callers are ERC-4337 accounts or vaults one or two levels up the trace, and whether ECDSA still
  works is per-account state (a scheme allow list), not code: read each account's settings, not its bytecode.
- Worth retrying: as more accounts adopt these verifiers.
- Evidence: ethereum/pq-chain-analysis#207, ethereum/pq-chain-analysis#226

## 2026-12-08: the permit recipe's cards, sampled one by one

- Tried: a reading of 100 of the 2,167 cards the permit recipe filed by script (#191), drawn with seed 8151, each
  through `tools/verify_card.py --prepare` and `tools/verify_card.md`.
- Scope: 100 cards, by @parithosh's agent (model family Claude).
- Yield: 98 hold. 2 cite the base ERC20 `approve` that the token overrides; the override writes the same allowance
  that `permit` writes, so verdict and rating stand and only the line was wrong (#228). A sweep of all 2,167 cards for
  a cited `approve` or `delegate` with a second body in the source flagged 53 more, which #231 and #232 read.
- Retry of: the stored-signer recipe's check, which found one card in ten wrong (entry below).
- Killed by: nothing; the recipe's cards stand. A recipe that cites a function must cite the one that runs: the
  most derived override.
- Worth retrying: no.
- Evidence: ethereum/pq-chain-analysis#200, ethereum/pq-chain-analysis#228, ethereum/pq-chain-analysis#231

## 2026-12-08: a model reviewing every card in CI

- Tried: from 2026-11-23, CI's verifier had Claude review every card a pull request added, against the archive node,
  and merged the pull request when every card held.
- Scope: every filing pull request up to #195.
- Yield: it caught real errors (one recipe card in ten on #193 and #195), but at most about 130 cards an hour (258
  cards took 1 h 55 min on #178), on two logins whose usage limits paused it.
- Retry of: no
- Killed by: the owner's decision of 2026-12-08: CI checks the format and the facts only, and whoever files a card
  runs the same review first (`tools/verify_card.py`), so checking grows with the number of people filing.
- Worth retrying: no.
- Evidence: ethereum/pq-chain-analysis#178, ethereum/pq-chain-analysis#193, ethereum/pq-chain-analysis#195

## 2026-12-08: script-written cards without a review of each (stored signers)

- Tried: the stored-signer recipe writes cards for `rotate-signer-before-migrating` rows by script. Its back-test was
  clean: no card on any of the 754 rows that reviewers had settled otherwise.
- Scope: a random sample of 300 returned rows (seed 8151), of which 41 fit the recipe.
- Yield: the verifier accepted 37 cards and rejected 4 as not affected.
- Retry of: no
- Killed by: one card in ten was wrong although the back-test found none, so a clean back-test does not replace a
  review of each card.
- Worth retrying: yes, with every card checked by its filer before it is filed (`tools/verify_card.py`).
- Evidence: ethereum/pq-chain-analysis#192, ethereum/pq-chain-analysis#193

## 2026-12-08: naming a token by its own symbol

- Tried: the permit recipe titled each card from the token's own name and symbol.
- Scope: the 2,221 returned permit rows the recipe fitted in its dry run.
- Yield: 54 took the name or symbol of a priced token at another address, so their cards would have read "USDT
  holders"; other code named itself an implementation, a template or a proxy.
- Retry of: no
- Killed by: a name read from a contract is that contract's own claim. Both kinds now go to a reader.
- Worth retrying: no
- Evidence: ethereum/pq-chain-analysis#190

## 2026-12-08: findings filed from a scan's claims, unread

- Tried: the EIP-8151 study filed its rows in bulk, by rules, before anyone read the contracts.
- Scope: the 2,477 rows that reviewers have judged since (every outcome but `trusted` in `review/queue.tsv`).
- Yield: 590 rows (24 %) kept the claim as written; 761 were re-rated, 611 removed as not affected, 199 moved to
  another pattern, 268 became questions and 48 were covered by another card.
- Retry of: no
- Killed by: three claims in four did not survive a reading.
- Worth retrying: no. A scan's flag says where to look, never what is true.
- Evidence: the `outcome` column of `review/queue.tsv` at `9e418bf92`

## 2026-12-07: dropping idle rows without review (the idle rule)

- Tried: before the hand-over, rows whose address held nothing and got no call were dropped as "no finding", unread.
- Scope: 27,323 rows of the EIP-8151 study.
- Yield: none filed; the rule decided by value and activity, which `AGENTS.md` says decide neither a card nor its
  rating.
- Retry of: no
- Killed by: the owner's ruling "file everything we find" (2026-12-07); the rows are open again from queue position
  20,000.
- Worth retrying: no
- Evidence: ethereum/pq-chain-analysis#182, ethereum/pq-chain-analysis#185

## Template

```
## <date>: <short name of the approach>

- Tried: <what was attempted, by which lane or issue>
- Scope: <rows, positions, or issue covered; coverage>
- Yield: <what it found; 0 is a valid entry>
- Retry of: <no | earlier entry>
- Killed by: <the concrete reason it failed or stopped; "-" for a completed zero-yield pass>
- Worth retrying: <no | yes, if ...>
- Evidence: <links: pull request, issue, branch@SHA, CI run>
```
