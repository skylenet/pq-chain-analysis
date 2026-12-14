---
id: iyoh-3eb91d79-signed-shortcut-lost
format: 2
title: IYOH holders lose the gasless relay once their accounts take real code
status: confirmed
severity: INFORMATIONAL
justification: Only the relayed path stops, and only for a holder whose account takes real code; direct calls keep
  working.
category: migration-notice
pattern: PQ-19
study: eip-8151-impact
as_of: 2026-11-18
block: 26438999
contract:
  address: '0x3eb91d799b27877562d7a6cca4a7e2e430981776'
  name: IYOH
  code: verified
  code_url: https://etherscan.io/address/0x3eb91d799b27877562d7a6cca4a7e2e430981776#code
  copies: 1
  upgradeable: 'no'
  admin: '0x97f8ef753a41985c7335f7a7e1e49aefb3910c25'
value:
  usd: 0
  basis: held
activity:
  txs_90d: 4
impact: liveness
action: Tell holders that relayed calls stop once their account takes real code; a direct approve or transfer keeps
  working.
evidence_level: source
checks:
- id: meta-entry
  source: '0x3eb91d799b27877562d7a6cca4a7e2e430981776'
  file: NativeMetaTransaction.sol
  line: 48
  has: verify(userAddress, metaTx, sigR, sigS, sigV),
  says: the relay requires the signature check to pass
  for:
  - evidence-1
  - what
- id: meta-recover
  source: '0x3eb91d799b27877562d7a6cca4a7e2e430981776'
  file: NativeMetaTransaction.sol
  line: 100
  has: ecrecover(
  says: the signature is recovered with ecrecover and compared with the user address
  for:
  - action
  - evidence-1
  - justification
  - what
- id: approve-direct
  source: '0x3eb91d799b27877562d7a6cca4a7e2e430981776'
  file: ERC721.sol
  line: 111
  has: function approve(address to, uint256 tokenId) public virtual override {
  says: approve acts for the caller with no signature
  for:
  - action
  - evidence-2
  - justification
  - what
- id: supply
  call: '0x3eb91d799b27877562d7a6cca4a7e2e430981776'
  fn: totalSupply()(uint256)
  is: 72
  says: the collection is live at the block
  for:
  - notes
sources:
- study: eip-8151-impact
  who: Claude (families read, judged from bytecode or placed by measured rules)
  date: 2026-11-19
  by: ai-assisted
  verdict: reported
reviews:
- who: r-3eb91d79, the row's refuter
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  note: agree, no objection
- who: reader-90, the reader who settled the row (also its author)
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  rating: INFORMATIONAL
  note: 're-rated: IYOH''s relayed call runs as the user because IYOH overrides _msgSender (IYOH.sol 229-231), and
    executeMetaTransaction requires the signature to recover to the named user (NativeMetaTransaction.sol 48, 100);
    approve acts for the caller. PQ-19 migration notice, severity moved from the study''s LOW to INFORMATIONAL.
    The refuter agreed: a relayed setApprovalForAll for a throwaway signer succeeds, another key''s signature is
    refused, and no ERC-1271 selector exists.'
- who: "reader-90"
  date: 2026-12-14
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: executeMetaTransaction requires verify to pass (line 48) and verify compares the user address with ecrecover at line 100; approve acts for the caller, and no ERC-1271 selector exists."
  claims: "852e541ad4612e092d8637d5d5ddbe091531527bb2f6188ddcb17c610aaf4a4d"
related: []
---

## What happens

IYOH lets a holder act through a relayed call signed with ECDSA, accepted only when the signature recovers to the user address named in the call. A holder whose account takes real code recovers nothing, so that path stops; a direct approve or transfer stays open.

## Evidence

- [NativeMetaTransaction.sol](https://etherscan.io/address/0x3eb91d799b27877562d7a6cca4a7e2e430981776#code) requires the relayed call's signature to recover to the user address it names.
- [ERC721.sol](https://etherscan.io/address/0x3eb91d799b27877562d7a6cca4a7e2e430981776#code) approves from the caller with no signature, so a direct call stays open.

## Reviewer notes

### Mechanism

NativeMetaTransaction.executeMetaTransaction (lines 34-52) requires verify(userAddress, ...) at line 48; verify compares that address with ecrecover(toTypedMessageHash(hashMetaTransaction(metaTx)), sigV, sigR, sigS) at line 100. The relayed call runs on this contract with the user address appended, so _msgSender returns it. ERC721's approve (line 111) acts for the caller with no signature. The collection holds 72 tokens at the block.

### Checks

- Header facts: this address alone, at block 26,438,999.
- Ruled out: an ERC-1271 path: the comparison is the ecrecover result against the user address, with no signature check on that account.
- Ruled out: a direct path for the same act: approve (ERC721.sol line 111) acts from the caller.
- Ruled out: a closed path: the collection holds 72 tokens at the block.
- Ruled out: a fault usable today: the relay only acts for the address it names.

### History

- 2026-11-19: reported by study eip-8151-impact.
- 2026-12-14: reviewed again and rewritten from checks that were re-run.
