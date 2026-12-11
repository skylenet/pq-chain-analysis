# The author proposes: not-affected

This address is the implementation the proxy at 0xba6666b118f8303f990f3519df07e160227cce87 runs: the proxy's EIP-1967 implementation slot holds it, and the collection is live behind that proxy (1,001 tokens of id 1 and 2,119 of id 6 at the block). This address itself was never initialized: its initializer slot is zero and owner(), moderator() and mintingSigner() all return address(0), as does its name. So no signing key exists here, and the function that writes one is restricted to the owner or moderator, both unset. The public initialize(string,string) still runs for any caller because its initializer flag is zero, but it only sets up this address's own empty storage and never touches the proxy's. A valid signature from a key of our own is refused: mintWithSignature reverts with NFT: INVALID_SIGNATURE. The signer the earlier row names is the proxy's own: mintingSigner() at the proxy returns 0x24183be0440409EbcD1c70260D98ab1268E36AC4. The address in use is the proxy; a card about that signer belongs to it.

# The author's checks, as run

- [ok] proxy-impl: the proxy's EIP-1967 implementation slot holds this address, so the proxy runs this code
    {"storage": "0xba6666b118f8303f990f3519df07e160227cce87", "slot": "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc", "is": "0x0000000000000000000000008cae0fc9dbb752c246b22fd5e5dacdb827bb9d11"}
    found: 0x0000000000000000000000008cae0fc9dbb752c246b22fd5e5dacdb827bb9d11
- [ok] proxy-supply-1: the proxy has minted 1,001 tokens of id 1: the code is in use behind the proxy
    {"call": "0xba6666b118f8303f990f3519df07e160227cce87", "fn": "totalSupply(uint256)(uint256)", "args": [1], "is": 1001}
    found: 1001
- [ok] proxy-supply-6: the proxy has minted 2,119 tokens of id 6
    {"call": "0xba6666b118f8303f990f3519df07e160227cce87", "fn": "totalSupply(uint256)(uint256)", "args": [6], "is": 2119}
    found: 2119
- [ok] init-slot: this address's initializer flag is zero: initialize has never run here
    {"storage": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "slot": 0, "is": 0}
    found: 0x0000000000000000000000000000000000000000000000000000000000000000
- [ok] owner-zero: this address has no owner
    {"call": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "fn": "owner()(address)", "is": "0x0000000000000000000000000000000000000000"}
    found: 0x0000000000000000000000000000000000000000
- [ok] moderator-zero: this address has no moderator
    {"call": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "fn": "moderator()(address)", "is": "0x0000000000000000000000000000000000000000"}
    found: 0x0000000000000000000000000000000000000000
- [ok] signer-zero: this address has no minting signer set
    {"call": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "fn": "mintingSigner()(address)", "is": "0x0000000000000000000000000000000000000000"}
    found: 0x0000000000000000000000000000000000000000
- [ok] name-empty: this address has no name: the initializer that sets it never ran
    {"call": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "fn": "name()(string)", "is": ""}
    found: 
- [ok] setter: setMintingSigner is the function that writes the signer, and it is gated by onlyGov
    {"source": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "file": "contracts/collections/GenesisCorporations.sol", "lines": [145, 147], "has": "function setMintingSigner(address newMintingSigner) external onlyGov {"}
    found: contracts/collections/GenesisCorporations.sol lines 145-147: function setMintingSigner(address newMintingSigner) external onlyGov { mintingSigner = newMintingSigner; }
- [ok] onlygov: only the owner or the moderator may call it, and both are address(0) here
    {"source": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "file": "contracts/collections/GenesisCorporations.sol", "lines": [33, 36], "has": "require(msg.sender == owner() || msg.sender == moderator, \"NFT: NOT_GOVERNANCE\");"}
    found: contracts/collections/GenesisCorporations.sol lines 33-36: modifier onlyGov() { require(msg.sender == owner() || msg.sender == moderator, "NFT: NOT_GOVERNANCE"); _; }
- [ok] no-match: a valid signature by a key of our own is refused: no signature matches the unset signer
    {"call": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "fn": "mintWithSignature(uint256[],uint256[],uint256,bytes)", "args": [[1], [1], 12345, "0x6eaa5611b5d84972015ed2545b2b97f6e799c51ee804e9b7f9c98a23d1af779e4260f0a38aa3920cfabc991569e6a54f9f3ee095fb5b802c5cdaa1622504c3511c"], "from": "0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf", "reverts_with": "NFT: INVALID_SIGNATURE"}
    found: reverted (eth_call: {'code': 3, 'message': 'execution reverted: NFT: INVALID_SIGNATURE', 'data': '0x08c379a000000000000000000000000000000000000000000000000000000000000000)
- [ok] proxy-signer: the signer the earlier row names is set in the proxy's storage, not at this address
    {"call": "0xba6666b118f8303f990f3519df07e160227cce87", "fn": "mintingSigner()(address)", "is": "0x24183be0440409ebcd1c70260d98ab1268e36ac4"}
    found: 0x24183be0440409ebcd1c70260d98ab1268e36ac4
- [ok] init-open: initialize still runs for any caller here, so this address can be set up fresh by anyone; that writes only this address's own storage, never the proxy's
    {"call": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "fn": "initialize(string,string)()", "args": ["X", "Y"], "from": "0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf", "is": "0x"}
    found: 
- [ok] initopen: the public initializer still runs for any caller, so this address could be set up again in its own storage
    {"call": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "fn": "initialize(string,string)()", "args": ["A", "B"], "from": "0x0000000000000000000000000000000000000001", "is": "0x"}
    found: 
- [ok] initsrc: initialize is public and guarded only by the initializer modifier
    {"source": "0x8cae0fc9dbb752c246b22fd5e5dacdb827bb9d11", "file": "contracts/collections/GenesisCorporations.sol", "line": 38, "has": "function initialize(string memory name_, string memory symbol_) public initializer {"}
    found: contracts/collections/GenesisCorporations.sol lines 38-38: function initialize(string memory name_, string memory symbol_) public initializer {
