---
id: astherusvault-604dd02d-rotate-signer-before-migrating
format: 2
title: Aster vault withdrawals stop unless two fixed signers migrate to the right code
status: confirmed
severity: HIGH
justification: If a signer takes real code, users' deposits lock until the Safe upgrades the vault or registers a validator set.
category: migration-notice
unfixed: third-party
pattern: PQ-17
study: eip-8151-impact
as_of: 2026-12-29
block: 26738500
contract:
  address: '0x604dd02d620633ae427888d41bfd15e38483736e'
  name: AstherusVault
  project: aster
  code: verified
  code_url: https://etherscan.io/address/0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f#code
  proxy_of: '0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f'
  copies: 1
  upgradeable: 'yes'
value:
  usd: 162580610
  whose: users
  basis: held
activity: {}
impact: funds-locked
action: Upgrade the vault to new signers, or register a validator set, before either signer's account takes real code.
evidence_level: source
checks:
- id: p2
  source: '0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f'
  file: contracts/AstherusVault.sol
  line: 381
  has: WITHDRAW_VALIDATOR.withdrawCheck(userRequestInfo, businessInfo, signatureInfo);
  says: the second withdrawal is approved by the external withdraw validator
  for: [what, evidence-1, notes]
- id: imm
  source: '0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f'
  file: contracts/AstherusVault.sol
  line: 84
  has: IAsterWithdrawValidator public immutable WITHDRAW_VALIDATOR;
  says: the withdraw validator is fixed in the implementation
  for: [what, evidence-1, justification]
- id: v-biz
  call: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  fn: BUSINESS_SIGNER()(address)
  is: '0x71c91e0cfF08242739EBc4411f36deb400523bD0'
  says: the business signer
  for: [what, evidence-1]
- id: v-ledger
  call: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  fn: LEDGER_SIGNER()(address)
  is: '0xA35eB116Bd85F05C56bFD7d62945B394Ad744fbB'
  says: the ledger signer
  for: [what, evidence-1]
- id: v-biz-const
  bytecode: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  has: 71c91e0cff08242739ebc4411f36deb400523bd0
  says: the business signer is a constant in the code
  for: [what, justification]
- id: v-ledger-const
  bytecode: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  has: a35eb116bd85f05c56bfd7d62945b394ad744fbb
  says: the ledger signer is a constant in the code
  for: [what, justification]
- id: v-biz-eoa
  code: '0x71c91e0cff08242739ebc4411f36deb400523bd0'
  is: empty
  says: the business signer has no code
  for: [what, notes]
- id: v-ledger-eoa
  code: '0xa35eb116bd85f05c56bfd7d62945b394ad744fbb'
  is: empty
  says: the ledger signer has no code
  for: [what, notes]
- id: recover-65
  source: "0x1006511304aada32ea80a259dcf140a6ecbd30dc"
  file: contracts/libraries/SignatureChecker.sol
  line: 33
  has: "ECDSA.tryRecover(hash, signature);"
  says: "a normal 65-byte signature is recovered with ECDSA, whatever the signer's code"
  for: [what, evidence-1]
- id: safe-branch
  source: "0x1006511304aada32ea80a259dcf140a6ecbd30dc"
  file: contracts/libraries/SignatureChecker.sol
  line: 72
  has: "try ISafe(signer).checkSignatures("
  says: "a signature of type 1 is passed to the signer's own code, through a Safe's checkSignatures"
  for: [evidence-2, justification, action]
- id: ledger-code
  call: "0x1006511304aada32ea80a259dcf140a6ecbd30dc"
  data: "0x29492cb4000000000000000000000000000000000000000000000000000000000000000100000000000000000000000011111111111111111111111111111111111111110000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000042010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  override:
    "0xa35eb116bd85f05c56bfd7d62945b394ad744fbb":
      code: "0x00"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "with code that accepts checkSignatures at the ledger signer, its approval passes"
  for: [evidence-2, justification, action]
- id: ledger-code-refuses
  call: "0x1006511304aada32ea80a259dcf140a6ecbd30dc"
  data: "0x29492cb4000000000000000000000000000000000000000000000000000000000000000100000000000000000000000011111111111111111111111111111111111111110000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000a00000000000000000000000000000000000000000000000000000000000000042010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  override:
    "0xa35eb116bd85f05c56bfd7d62945b394ad744fbb":
      code: "0x5f5ffd"
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: "with code that reverts there, it does not"
  for: [evidence-2, justification]
- id: business-code
  call: "0x1006511304aada32ea80a259dcf140a6ecbd30dc"
  data: "0xb83def620000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000042010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  override:
    "0x71c91e0cff08242739ebc4411f36deb400523bd0":
      code: "0x00"
  is: "0x0000000000000000000000000000000000000000000000000000000000000001"
  says: "the same code at the business signer passes too"
  for: [evidence-2, action]
- id: business-code-refuses
  call: "0x1006511304aada32ea80a259dcf140a6ecbd30dc"
  data: "0xb83def620000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000042010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  override:
    "0x71c91e0cff08242739ebc4411f36deb400523bd0":
      code: "0x5f5ffd"
  is: "0x0000000000000000000000000000000000000000000000000000000000000000"
  says: "and code that reverts does not"
  for: [evidence-2, justification]
- id: last-withdrawal
  tx: "0x365c363b8957334e9bbb2705b57271e630d876c45e307ffd60711e7f278e4f06"
  to: "0x604dd02d620633ae427888d41bfd15e38483736e"
  ok: true
  says: "a withdrawal by the second path, at block 26,738,397"
  for: [what, notes]
- id: vset-removed
  logs: "0x604dd02d620633ae427888d41bfd15e38483736e"
  topic: "0x0c8edcc44f2d00a6f32a5133026661f75c80a03eba7393a03f76e369c7716f12"
  from: 26577796
  to: 26577796
  count: 1
  has: "5b27f4b3a264145f4decbca5cf5b3a407ed230172d38a35b7be691035815a528"
  says: "the set with this hash was removed at block 26,577,796"
  for: [notes]
- id: vset-power
  call: "0x604dd02d620633ae427888d41bfd15e38483736e"
  fn: availableValidators(bytes32)(uint256)
  args: ["0x5b27f4b3a264145f4decbca5cf5b3a407ed230172d38a35b7be691035815a528"]
  is: 0
  says: "the removed set has no power at the block"
  for: [notes]
- id: upgrade
  source: '0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f'
  file: contracts/AstherusVault.sol
  line: 148
  has: function _authorizeUpgrade(address newImplementation) internal onlyTimeLock override {}
  says: only the timelock can upgrade the vault
  for: [evidence-3, justification, action, notes]
- id: tl
  call: '0x604dd02d620633ae427888d41bfd15e38483736e'
  fn: TIMELOCK_ADDRESS()(address)
  is: '0x20F4E8cBf7C0062464E1496164B6847112ec41BF'
  says: the timelock address
  for: [evidence-3, notes]
- id: tl-delay
  call: '0x20f4e8cbf7c0062464e1496164b6847112ec41bf'
  fn: getMinDelay()(uint256)
  is: '86400'
  says: the timelock delay is one day
  for: [evidence-3, notes]
- id: tl-proposer
  call: '0x20f4e8cbf7c0062464e1496164b6847112ec41bf'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0xb09aa5aeb3702cfd50b6b62bc4532604938f21248a27a1d5ca736082b6819cc1'
  - '0x1FE3Fe2Ddd19AB58B0c56054a5AF217Afb27eCEA'
  is: 'true'
  says: the Safe can propose timelock operations
  for: [evidence-3, action, notes]
- id: safe-threshold
  call: '0x1fe3fe2ddd19ab58b0c56054a5af217afb27ecea'
  fn: getThreshold()(uint256)
  is: '4'
  says: the Safe needs four of its owners
  for: [evidence-3, action, notes]
- id: deposit
  source: '0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f'
  file: contracts/AstherusVault.sol
  line: 294
  has: emit Deposit(msg.sender, currency, false, erc20.balanceOf(address(this)) - before, broker);
  says: the tokens held are users' deposits credited to them
  for: [whose]
- id: team
  source: "0x1006511304aada32ea80a259dcf140a6ecbd30dc"
  file: contracts/AsterWithdrawValidator.sol
  line: 26
  has: 'keccak256(bytes("Aster"))'
  says: "the signature domain of the withdrawals is named Aster"
  for: [project]
- id: v-proxy-validator
  call: '0x604dd02d620633ae427888d41bfd15e38483736e'
  fn: WITHDRAW_VALIDATOR()(address)
  is: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  says: through the proxy, the vault's withdraw validator is 0x10065113
  for: [what, evidence-1, notes]
- id: v-imm
  source: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  file: contracts/AsterWithdrawValidator.sol
  line: 15
  has: address public immutable BUSINESS_SIGNER;
  says: the business signer is immutable in the validator
  for: [what, justification, notes]
- id: v-imm-ledger
  source: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  file: contracts/AsterWithdrawValidator.sol
  line: 16
  has: address public immutable LEDGER_SIGNER;
  says: the ledger signer is immutable in the validator
  for: [what, justification, notes]
- id: v-biz-nonce
  nonce: '0x71c91e0cff08242739ebc4411f36deb400523bd0'
  is: 0
  says: the business signer has sent no transaction
  for: [notes]
- id: v-ledger-nonce
  nonce: '0xa35eb116bd85f05c56bfd7d62945b394ad744fbb'
  is: 0
  says: the ledger signer has sent no transaction
  for: [notes]
- id: tl-executor
  call: '0x20f4e8cbf7c0062464e1496164b6847112ec41bf'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0xd8aa0f3194971a2a116679f7c2090f6939c8d4e01a2a8d7e41d55e5351469e63'
  - '0x1FE3Fe2Ddd19AB58B0c56054a5AF217Afb27eCEA'
  is: 'true'
  says: the Safe can execute timelock operations
  for: [evidence-3, action, notes]
- id: safe-owners
  call: '0x1fe3fe2ddd19ab58b0c56054a5af217afb27ecea'
  fn: getOwners()(address[])
  is:
  - '0xe8a17d35ef62944463b54727a8794c56b9283cf7'
  - '0x1b50157cbddc1a10605058c61782be828928b6ee'
  - '0xedcb08f3359ebff9079aeeb1988522710e5b5524'
  - '0x121af8ecbcdae0ebaed236401c3f0d72274ab992'
  - '0x9fde8ab7bf1b72d3c472834186ae5499e2d3682c'
  - '0x9f629c74617bcb41cc050ac7cf7fec36666686c4'
  - '0x5cf079ed2f240646a26d05d26a11a5a2b1c2d09d'
  says: the Safe has seven owners
  for: [evidence-3, action, notes]
- id: admin-safe
  call: '0x604dd02d620633ae427888d41bfd15e38483736e'
  fn: hasRole(bytes32,address)(bool)
  args:
  - '0xa49807205ce4d355092ef5a8a18f56e8913cf4a201fbe287825b095693c21775'
  - '0x1FE3Fe2Ddd19AB58B0c56054a5AF217Afb27eCEA'
  is: 'true'
  says: the Safe holds the vault's admin role
  for: [evidence-3, action, notes]
- id: admin-count
  call: '0x604dd02d620633ae427888d41bfd15e38483736e'
  fn: getRoleMemberCount(bytes32)(uint256)
  args:
  - '0xa49807205ce4d355092ef5a8a18f56e8913cf4a201fbe287825b095693c21775'
  is: '1'
  says: the Safe is the only member of the vault's admin role
  for: [notes]
- id: add-validator
  source: '0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f'
  file: contracts/AstherusVault.sol
  line: 157
  has: function addValidator(ValidatorInfo[] calldata validators) external onlyRole(ADMIN_ROLE) {
  says: the vault's admin role can register a new validator set
  for: [action, notes]
- id: add-validator-power
  source: '0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f'
  file: contracts/AstherusVault.sol
  line: 167
  has: availableValidators[validatorHash] = totalPower;
  says: registering a set gives it power for the first path
  for: [action, notes]
- id: first-path-check
  source: '0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f'
  file: contracts/AstherusVault.sol
  line: 429
  has: 'require(totalPower > 0, "validator illegal");'
  says: the first path needs a registered set with power
  for: [action, notes]
- id: v-wc-biz
  source: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  file: contracts/AsterWithdrawValidator.sol
  line: 45
  has: if (!checkBusinessSignature(businessInfo.withdrawId, userDigest, signatureInfo.businessSignature)) {
  says: withdrawCheck reverts unless the business signature passes
  for: [what, evidence-1, notes]
- id: v-wc-ledger
  source: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  file: contracts/AsterWithdrawValidator.sol
  line: 48
  has: if (!checkLedgerSignature(businessInfo.withdrawId, businessInfo.userAddress, businessInfo.tokenNameHash, amountHash, signatureInfo.ledgerSignature)) {
  says: withdrawCheck reverts unless the ledger signature passes
  for: [what, evidence-1, notes]
- id: v-biz-check
  source: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  file: contracts/AsterWithdrawValidator.sol
  line: 172
  has: return SignatureChecker.isValidSignatureNow(BUSINESS_SIGNER, MessageHashUtils.toEthSignedMessageHash(digest), signature);
  says: the business check compares against BUSINESS_SIGNER
  for: [what, evidence-1, notes]
- id: v-ledger-check
  source: '0x1006511304aada32ea80a259dcf140a6ecbd30dc'
  file: contracts/AsterWithdrawValidator.sol
  line: 191
  has: return SignatureChecker.isValidSignatureNow(LEDGER_SIGNER, MessageHashUtils.toEthSignedMessageHash(digest), signature);
  says: the ledger check compares against LEDGER_SIGNER
  for: [what, evidence-1, notes]
- id: op-only
  source: '0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f'
  file: contracts/AstherusVault.sol
  line: 363
  has: ') external whenNotPaused onlyRole(OPERATE_ROLE) nonReentrant {'
  says: only an operator sends the second withdrawal
  for: [what, notes]
sources:
- study: eip-8151-impact
  who: Claude (families read, judged from bytecode or placed by measured rules)
  date: 2026-11-19
  by: ai-assisted
  verdict: reported
reviews:
- who: r-604dd02d, the row's refuter
  date: 2026-12-02
  by: ai-assisted
  verdict: confirmed
  note: agree, no objection
- who: reader-1, the reader who settled the row
  date: 2026-12-02
  by: ai-assisted
  verdict: confirmed
  rating: INFORMATIONAL
  note: 're-rated: Aster vault validators must be replaced before moving to real code. Aster''s vault pays a withdrawal
    an operator submits with ECDSA signatures from validators holding two thirds of a registered set''s power. If
    too many validators move to real code, those withdrawals stop until the admin Safe registers a new set. The
    second path''s two signers are fixed in code. Register a replacement validator set with addValidator before
    any validator''s account moves to real code. INFORMATIONAL PQ-17 (confirmed), re-rated from the old unrated
    entry. Refuter agreed.'
- who: "skylenet:01a2d687-489f-7108-adc0-00a8830a993c, DeepSeek"
  date: 2027-01-02
  by: ai-assisted
  verdict: confirmed
  note: "tools/verify_card.py, another model, from --prepare: withdrawCheck requires both immutable signers, replaceable only by the timelock Safe's upgrade or a new validator set; the $162.6M held is users' deposits."
  claims: "833f3907dc26551bef1c646e2a033af42c8df219a664808368d5315c54545d1f"
related: []
---

## What happens

Aster's vault holds users' deposits. An operator pays withdrawals two fixed signers in a second contract sign. A signer whose account takes real code cannot sign with ECDSA. Withdrawals stop unless its new code answers the Safe check, or the team upgrades the vault or registers a validator set.

## Evidence

- [withdrawCheck](https://etherscan.io/address/0x1006511304aada32ea80a259dcf140a6ecbd30dc#code) needs both the business and the ledger signer, set when the contract was deployed, and recovers a normal signature with ECDSA.
- [SignatureChecker](https://etherscan.io/address/0x1006511304aada32ea80a259dcf140a6ecbd30dc#code) also asks a signer with code for checkSignatures: in a run, code that accepts the call passes and code that reverts does not.
- [_authorizeUpgrade](https://etherscan.io/address/0x2cc878ac49c3bf8b0f2b053af7845ba6590eec4f#code) accepts only the timelock: a 4-of-7 Safe proposes and executes there after one day, and holds the vault's admin role.

## Reviewer notes

### Mechanism

The vault has two withdrawal paths. The first (AstherusVault.sol 328-348) needs a registered validator set; the set removed at block 26,577,796 has no power at the block, and ADMIN_ROLE, the 4-of-7 Safe, can register another. The second (358-389) asks the immutable WITHDRAW_VALIDATOR, 0x10065113, whose withdrawCheck needs a signature of the user, of BUSINESS_SIGNER and of LEDGER_SIGNER. Both signers are immutable in that validator, and the validator is immutable in the vault's implementation: neither signer can be rotated in place. Replacing them takes a vault upgrade, which only the timelock accepts; the 4-of-7 Safe proposes and executes there, with a one-day delay.

isValidSignatureNow (SignatureChecker.sol 30-81) recovers a 65-byte signature with ECDSA. A longer one starts with a type: 0 is ECDSA, and 1 calls checkSignatures(bytes32,bytes,bytes) on the signer, which passes when the call does not revert. Type 1 is refused for an account without code or with a 7702 delegation. So a signer keeps its say after it migrates, if its new code has that function.

Unfixed, third-party: the depositors lose, and neither they nor the operator who sends the withdrawal can make a signer's account vouch. No direct call replaces a signer. Rated HIGH: depositors would have their funds locked for good without an update, and the vault's own administration, the 4-of-7 Safe through the timelock or addValidator, can make one.

### Checks

- Both signers have no code at the block and have sent nothing (nonce 0). Both are immutables of the validator, which has no setter.
- Through the proxy at the block: WITHDRAW_VALIDATOR is 0x10065113 and TIMELOCK_ADDRESS is 0x20f4e8cb. The vault's ADMIN_ROLE is the Safe alone; the timelock's proposer and executor are the Safe, with a one-day delay; the Safe has seven owners and a threshold of four.
- Ruled out: rotating either signer in place (no function writes them). Adding a validator set reopens the first path only; it does not change the second path's signers.
- The last withdrawal (0x365c363b…, block 26,738,397) succeeded; the set removed at block 26,577,796 has no power at the block.
- Not judged here: a user's own signature on the withdrawal, which the same function checks.

### History

- 2026-11-19: reported by study eip-8151-impact.
- 2026-12-02: reviewed again and rewritten from checks that were re-run.
- 2026-12-29: out of `fixed/` and rewritten at block 26,738,500, by parithosh:01a257b2-46d3 (#209): the validator set it named was removed, and withdrawals use the second path.
- 2027-01-02: confirmed and re-rated HIGH, from INFORMATIONAL: a signer's migration locks depositors' funds, not only the signer's, and the Safe can upgrade or reopen the path.
