# The author proposes: not-affected

ValidatorService at this address is the implementation that the proxy 0x840c8122433a5aa7ad60c1bcdc36ab9dccf761a5 delegates to, and it can never be set up here: its initialized flag and its contract-manager slot are both zero, its initialize reverts "Initializable: contract is already initialized" (nested initializer modifiers a deployed contract refuses), and no validator is registered at this address. The signature-checking function reverts at the caller's missing validator record before it recovers anything. SKALE's contract manager names 0x840c8122433a5aa7ad60c1bcdc36ab9dccf761a5, not this address, as its ValidatorService, and that proxy, which carries the state with 69 validators, is a row of its own. This address holds nothing.

# The author's checks, as run

- [ok] proxy-impl: the proxy's EIP-1967 implementation slot names this address as the code it runs
    {"storage": "0x840c8122433a5aa7ad60c1bcdc36ab9dccf761a5", "slot": "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc", "is": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d"}
    found: 0x0000000000000000000000007eaf3c936c0109364e63a325652eb3568fa6c29d
- [ok] impl-init-flag: the initialized flag at this address is zero, so its initializer has never run here
    {"storage": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "slot": 0, "is": "0x0"}
    found: 0x0000000000000000000000000000000000000000000000000000000000000000
- [ok] impl-manager: the contract-manager slot at this address is unset, as it is before the initializer runs
    {"call": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "fn": "contractManager()(address)", "is": "0x0000000000000000000000000000000000000000"}
    found: 0x0000000000000000000000000000000000000000
- [ok] impl-validators: no validator has ever been registered at this address
    {"call": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "fn": "numberOfValidators()(uint256)", "is": "0"}
    found: 0
- [ok] manager-names: SKALE's contract manager names the proxy, not this address, as its ValidatorService
    {"call": "0xC04A10Fd5e6513242558f47331568aBD6185a310", "fn": "getContract(string)(address)", "args": ["ValidatorService"], "is": "0x840c8122433a5aa7ad60c1bcdc36ab9dccf761a5"}
    found: 0x840c8122433a5aa7ad60c1bcdc36ab9dccf761a5
- [ok] proxy-validators: the proxy carries the contract's state: 69 validators registered
    {"call": "0x840c8122433a5aa7ad60c1bcdc36ab9dccf761a5", "fn": "numberOfValidators()(uint256)", "is": "69"}
    found: 69
- [ok] link-reverts: a call to the signature-checking function here reverts at the caller's missing validator record, before any recovery
    {"call": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "fn": "linkNodeAddress(address,bytes)", "args": ["0x1111111111111111111111111111111111111111", "0x"], "from": "0x2222222222222222222222222222222222222222", "reverts_with": "0x752fa2000000000000000000000000002222222222222222222222222222222222222222"}
    found: reverted (eth_call: {'code': 3, 'message': 'execution reverted', 'data': '0x752fa2000000000000000000000000002222222222222222222222222222222222222222'})
- [ok] recover-compare: the address recovered from the signature must equal the node address being linked
    {"source": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "file": "contracts/delegation/ValidatorService.sol", "line": 298, "has": ".recover(sig) != nodeAddress"}
    found: contracts/delegation/ValidatorService.sol lines 298-298: .recover(sig) != nodeAddress
- [ok] validator-lookup: the signature-checking function first looks up the caller's validator record
    {"source": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "file": "contracts/delegation/ValidatorService.sol", "line": 294, "has": "uint256 validatorId = getValidatorId(msg.sender);"}
    found: contracts/delegation/ValidatorService.sol lines 294-294: uint256 validatorId = getValidatorId(msg.sender);
- [ok] no-record-reverts: a caller without a validator record reverts there, so the lookup fails for every caller at an address with no validators
    {"source": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "file": "contracts/delegation/ValidatorService.sol", "lines": [561, 566], "has": "revert ValidatorAddressDoesNotExist(validatorAddress);"}
    found: contracts/delegation/ValidatorService.sol lines 561-566: function checkIfValidatorAddressExists( address validatorAddress ) public view override { if (!validatorAddressExists(va
- [ok] init-writes-manager: the only code that writes the contract-manager slot is the initializer's private setter, and it refuses a zero manager
    {"source": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "file": "contracts/Permissions.sol", "lines": [146, 149], "has": "require(contractManagerAddress != address(0), \"ContractManager address is not set\");"}
    found: contracts/Permissions.sol lines 146-149: function _setContractManager(address contractManagerAddress) private { require(contractManagerAddress != address(0), "Co
- [ok] init-flag-set: the initializer modifier sets the initialized flag, so a zero flag means it never ran
    {"source": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "file": "@openzeppelin/contracts-upgradeable/proxy/utils/Initializable.sol", "lines": [84, 90], "has": "_initialized = 1;"}
    found: @openzeppelin/contracts-upgradeable/proxy/utils/Initializable.sol lines 84-90: modifier initializer() { bool isTopLevelCall = !_initializing; require( (isTopLevelCall && _initialized < 1) || (!Addres
- [ok] init-open: the initializer is a public function with no caller restriction, so anyone can still call it here
    {"source": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "file": "contracts/delegation/ValidatorService.sol", "line": 117, "has": "public override initializer {"}
    found: contracts/delegation/ValidatorService.sol lines 117-117: ) public override initializer {
- [ok] balance: this address holds no ETH
    {"call": "0xcA11bde05977b3631167028862bE2a173976CA11", "fn": "getEthBalance(address)(uint256)", "args": ["0x7eaf3c936c0109364e63a325652eb3568fa6c29d"], "is": "0"}
    found: 0
- [ok] init-refused: the implementation's initializer reverts as already initialized, so it can never be set up at its own address
    {"call": "0x7eaf3c936c0109364e63a325652eb3568fa6c29d", "fn": "initialize(address)", "args": ["0x0000000000000000000000000000000000000001"], "reverts_with": "Initializable: contract is already initialized"}
    found: reverted (eth_call: {'data': '0x08c379a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000002e49)
