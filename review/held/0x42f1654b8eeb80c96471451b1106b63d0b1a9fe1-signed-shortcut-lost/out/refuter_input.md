# The card, as a reader sees it

[INFORMATIONAL] Check before you migrate · confirmed  (as of 2026-11-18)
ChubbiFren holders whose accounts take real code lose relayed calls

Contract: ChubbiFren 0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1
Found by: eip-8151-impact · A signed shortcut (a permit, a signed order, a relayed call) stops working for an account with real code; the direct call still works.
Holds in ETH and priced tokens: $0
Activity: 341 transactions in 90 days
Upgradeable: no
Code: verified (https://etherscan.io/address/0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1#code)

Why this severity: A holder loses only the relayed way, and only by moving its account to real code; direct calls still work.

What happens: ChubbiFren is an NFT contract: a relayer runs a call for a user who signs it with ECDSA. A user whose account takes real code loses only that relayed way, and can still transfer and approve directly; an EIP-7702 delegation keeps working. All 8,888 tokens are minted and the contract is not paused.

What the team can do: Tell holders that relayed calls stop once their account takes real code; direct transfers and approvals keep working.

Evidence:
- [executeMetaTransaction](https://etherscan.io/address/0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1#code) requires the ECDSA signer to equal the user named in the call, then calls the contract as that user.
- [The sender](https://etherscan.io/address/0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1#code) is the caller for a direct call and the appended user for a relayed one, so transfers and approvals stay open.
- The [relay](https://etherscan.io/address/0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1#code) runs an approval signed by an account whose only code is an EIP-7702 delegation, and the same approval goes through when that account calls directly.

# Sentences of What happens

- what-1: ChubbiFren is an NFT contract: a relayer runs a call for a user who signs it with ECDSA.  (checks: exec-sel, exec, require-verify, ecrecover, recover, transfer-direct, supply)
- what-2: A user whose account takes real code loses only that relayed way, and can still transfer and approve directly; an EIP-7702 delegation keeps working.  (checks: recover, no-1271, no-1271-legacy, ctx-self, ctx-direct, override, transfer-direct, approve-direct)
- what-3: All 8,888 tokens are minted and the contract is not paused.  (checks: supply, max-supply, paused)

# Other parts and their checks

- evidence-1: checks exec, require-verify, recover, ecrecover, relay, no-1271
- evidence-2: checks ctx-self, ctx-direct, override, transfer-direct, approve-direct
- evidence-3: checks relay-works, direct-works
- justification: checks recover, no-1271, ctx-direct
- action: checks ctx-direct, transfer-direct, approve-direct
- pattern PQ-19, severity INFORMATIONAL, impact liveness, evidence level source

# The author's checks, as run

- [ok] code-here: the code runs at this address; it is not a proxy
    {"code": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "is": "contract", "bytes": 16597}
    found: contract, 16,597 bytes
- [ok] exec-sel: the relayed-call entry point is in the runtime code
    {"selector": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "fn": "executeMetaTransaction(address,bytes,bytes32,bytes32,uint8)"}
    found: 0x0c53c51c present
- [ok] exec: the relay entry point takes a user, calldata and an ECDSA signature
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol", "line": 34, "has": "function executeMetaTransaction("}
    found: contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol lines 34-34: function executeMetaTransaction(
- [ok] require-verify: the relay runs only if the signature verifies for the named user
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol", "lines": [47, 50], "has": "verify(userAddress, metaTx, sigR, sigS, sigV)"}
    found: contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol lines 47-50: require( verify(userAddress, metaTx, sigR, sigS, sigV), "Signer and signature do not match" );
- [ok] ecrecover: the signature is checked with ecrecover
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol", "line": 100, "has": "ecrecover("}
    found: contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol lines 100-100: ecrecover(
- [ok] recover: the recovered address must equal the named user
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol", "lines": [98, 105], "has": "signer =="}
    found: contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol lines 98-105: return signer == ecrecover( toTypedMessageHash(hashMetaTransaction(metaTx)), sigV, sigR, sigS );
- [ok] relay: the contract then calls itself with the user's address appended
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol", "lines": [62, 64], "has": "abi.encodePacked(functionSignature, userAddress)"}
    found: contracts/opensea/common/meta-transactions/NativeMetaTransaction.sol lines 62-64: (bool success, bytes memory returnData) = address(this).call( abi.encodePacked(functionSignature, userAddress) );
- [ok] ctx-self: the appended user is read only when the contract calls itself
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "contracts/opensea/common/meta-transactions/ContentMixin.sol", "lines": [11, 13], "has": "if (msg.sender == address(this))"}
    found: contracts/opensea/common/meta-transactions/ContentMixin.sol lines 11-13: if (msg.sender == address(this)) { bytes memory array = msg.data; uint256 index = msg.data.length;
- [ok] ctx-direct: a direct call uses the caller as the sender
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "contracts/opensea/common/meta-transactions/ContentMixin.sol", "line": 22, "has": "sender = payable(msg.sender);"}
    found: contracts/opensea/common/meta-transactions/ContentMixin.sol lines 22-22: sender = payable(msg.sender);
- [ok] override: the ERC-721 functions take their sender from that context
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "contracts/opensea/ERC721Tradable.sol", "lines": [129, 131], "has": "return ContextMixin.msgSender();"}
    found: contracts/opensea/ERC721Tradable.sol lines 129-131: function _msgSender() internal view override returns (address sender) { return ContextMixin.msgSender(); }
- [ok] transfer-direct: a transfer checks the sender, which is the caller on a direct call
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "@openzeppelin/contracts/token/ERC721/ERC721.sol", "line": 158, "has": "require(_isApprovedOrOwner(_msgSender(), tokenId)"}
    found: @openzeppelin/contracts/token/ERC721/ERC721.sol lines 158-158: require(_isApprovedOrOwner(_msgSender(), tokenId), "ERC721: transfer caller is not owner nor approved");
- [ok] approve-direct: an approval checks the sender, which is the caller on a direct call
    {"source": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "file": "@openzeppelin/contracts/token/ERC721/ERC721.sol", "line": 116, "has": "_msgSender() == owner || isApprovedForAll(owner, _msgSender())"}
    found: @openzeppelin/contracts/token/ERC721/ERC721.sol lines 116-116: _msgSender() == owner || isApprovedForAll(owner, _msgSender()),
- [ok] no-1271: the code holds no ERC-1271 isValidSignature selector
    {"bytecode": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "has": "1626ba7e", "absent": true}
    found: absent in 16,597 bytes
- [ok] no-1271-legacy: the code holds no legacy isValidSignature selector
    {"bytecode": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "has": "20c13b0b", "absent": true}
    found: absent in 16,597 bytes
- [ok] relay-works: a relayed approval signed by an account whose only code is an EIP-7702 delegation executes at the block
    {"call": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "fn": "executeMetaTransaction(address,bytes,bytes32,bytes32,uint8)(bytes)", "args": ["0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266", "0xa22cb46500000000000000000000000070997970c51812dc3a010c7d01b50e0d17dc79c80000000000000000000000000000000000000000000000000000000000000001", "0x2399799bf7f6c8cafed091c7c03878c9b8457fd65d5e3d32d6ded48a32e5fb33", "0x74044f6c4eee8c1740dcfe09b57c29d2db9a9051c381b6862eb764be9174b8c4", 28], "from": "0x0000000000000000000000000000000000000001", "is": "0x"}
    found: 0x
- [ok] direct-works: the same approval succeeds when that account calls directly
    {"call": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "fn": "setApprovalForAll(address,bool)()", "args": ["0x70997970C51812dc3A010C7d01b50e0d17dc79C8", true], "from": "0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266", "is": "0x"}
    found: 
- [ok] supply: 8,888 tokens exist
    {"call": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "fn": "totalSupply()(uint256)", "is": "8888"}
    found: 8888
- [ok] max-supply: the maximum supply is 8,888
    {"call": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "fn": "maxSupply()(uint256)", "is": "8888"}
    found: 8888
- [ok] auction: the auction is not active at the block
    {"call": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "fn": "isAuctionActive()(bool)", "is": false}
    found: False
- [ok] claiming: claiming is not active at the block
    {"call": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "fn": "isClaimingActive()(bool)", "is": false}
    found: False
- [ok] paused: the contract is not paused, so transfers run
    {"call": "0x42f1654b8eeb80c96471451b1106b63d0b1a9fe1", "fn": "paused()(bool)", "is": false}
    found: False
