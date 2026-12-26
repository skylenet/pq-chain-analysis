// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import "./OneTimeSigner.t.sol";

interface BE {
    function owner() external view returns (address);
    function transferOwnership(address) external;
    function changeAdmin(address) external;
    function admin() external view returns (address);
    function token() external view returns (address);
    function unFreeze(address, address, uint256, uint256, bytes calldata) external;
}

interface DK {
    function owner() external view returns (address);
    function transferOwnership(address) external;
    function updateVerifyAddress(address) external;
    function updateTokenLimit(uint256, uint256) external;
    function verifyAddress() external view returns (address);
    function chainId() external view returns (uint256);
    function tokenList(uint256) external view returns (address, bool, bool, uint256, uint256, uint256, uint256, uint256, uint256);
    function transferReceipt(uint256, address, address, uint256, uint256, uint256, bytes calldata) external;
}

interface EB {
    function owner() external view returns (address);
    function transferOwnership(address) external;
    function changeSigner(address) external;
    function signer() external view returns (address);
    function withdraw(bytes calldata, string calldata, address, uint256) external;
}

interface CB {
    function owner() external view returns (address);
    function transferOwnership(address) external;
    function setVault(address) external;
    function vault() external view returns (address);
    function withdraw(uint256, address, bytes32, bytes calldata) external;
}

// bridgeeth-bfb9edb6: the owner hands its ownership to PQ, which then sets the admin key that unFreeze checks.
contract BridgeEthTest is Base {
    BE b = BE(0xBfB9Edb68a27d50E7cFD703fE1107E4Dd3004dc3);

    function d(address from, address to, uint256 a, uint256 n) internal pure returns (bytes32) {
        return eth(keccak256(abi.encodePacked(from, to, a, n)));
    }

    function test_bridgeeth_bfb9edb6() public {
        IERC20 t = IERC20(b.token());
        uint256 bal = t.balanceOf(address(b));
        emit log_named_uint("held", bal);
        PQ w = new PQ(pk(0));
        vm.prank(b.owner());
        b.transferOwnership(address(w));
        batch(w, one(address(b)), _one(abi.encodeCall(BE.changeAdmin, (DEAD))));
        refused(address(b), abi.encodeCall(BE.unFreeze, (X, X, bal, 7001, keySig(d(X, X, bal, 7001)))), "an ordinary ECDSA key's signature");

        (address m, bytes32 r, bytes32 s, uint8 v) = made(d(X, R, bal, 7002));
        address[] memory to = new address[](3);
        to[0] = address(b); to[1] = address(b); to[2] = address(b);
        bytes[] memory data = new bytes[](3);
        data[0] = abi.encodeCall(BE.changeAdmin, (m));
        data[1] = abi.encodeCall(BE.unFreeze, (X, R, bal, 7002, rsv(r, s, v)));
        data[2] = abi.encodeCall(BE.changeAdmin, (DEAD));
        bytes[] memory bad = new bytes[](3);
        bad[0] = data[0]; bad[2] = data[2];
        bad[1] = abi.encodeCall(BE.unFreeze, (X, X, bal, 7002, rsv(r, s, v)));
        tampered(w, to, data, bad);
        batch(w, to, data);
        require(t.balanceOf(R) == bal && t.balanceOf(address(b)) == 0, "not paid");
        require(b.admin() == DEAD, "made-up admin left");
        emit log_named_uint("paid to the receiver", t.balanceOf(R));
        (, r, s, v) = made(d(X, X, 1, 7003));
        refused(address(b), abi.encodeCall(BE.unFreeze, (X, X, 1, 7003, rsv(r, s, v))), "a made-up signature sent straight to the bridge, after the batch");
    }

    function _one(bytes memory x) internal pure returns (bytes[] memory y) { y = new bytes[](1); y[0] = x; }
}

// duckbridge-aad2458f: the owner hands its ownership to PQ, which then sets the verify key that transferReceipt checks.
contract DuckTest is Base {
    DK b = DK(0xaAD2458F2A279AcCd9F6d11Fb991369f83a47b07);

    function d(uint256 i, address from, address to, uint256 a, uint256 c, uint256 n) internal view returns (bytes32) {
        return eth(keccak256(abi.encode(i, from, to, a, c, n, address(b))));
    }

    function sig96(bytes32 r, bytes32 s, uint8 v) internal pure returns (bytes memory) { return abi.encode(v, r, s); }

    function test_duckbridge_aad2458f() public {
        (address ta,,,,,,, uint256 limit,) = b.tokenList(4);
        IERC20 t = IERC20(ta);
        uint256 bal = t.balanceOf(address(b));
        emit log_named_uint("held (token at index 4)", bal);
        emit log_named_uint("daily cap at the block", limit);
        uint256 c = b.chainId() == 56 ? 97 : 56;
        PQ w = new PQ(pk(0));
        vm.prank(b.owner());
        b.transferOwnership(address(w));
        address[] memory t1 = new address[](2);
        t1[0] = address(b); t1[1] = address(b);
        bytes[] memory l = new bytes[](2);
        l[0] = abi.encodeCall(DK.updateVerifyAddress, (DEAD));
        l[1] = abi.encodeCall(DK.updateTokenLimit, (4, 0));
        batch(w, t1, l);
        (uint8 kv, bytes32 kr, bytes32 ks) = vm.sign(7, d(4, X, X, bal, c, 9001));
        refused(address(b), abi.encodeCall(DK.transferReceipt, (4, X, X, bal, c, 9001, sig96(kr, ks, kv))), "an ordinary ECDSA key's signature");

        (address m, bytes32 r, bytes32 s, uint8 v) = made(d(4, X, R, bal, c, 9002));
        address[] memory to = new address[](3);
        to[0] = address(b); to[1] = address(b); to[2] = address(b);
        bytes[] memory data = new bytes[](3);
        data[0] = abi.encodeCall(DK.updateVerifyAddress, (m));
        data[1] = abi.encodeCall(DK.transferReceipt, (4, X, R, bal, c, 9002, sig96(r, s, v)));
        data[2] = abi.encodeCall(DK.updateVerifyAddress, (DEAD));
        bytes[] memory bad = new bytes[](3);
        bad[0] = data[0]; bad[2] = data[2];
        bad[1] = abi.encodeCall(DK.transferReceipt, (4, X, X, bal, c, 9002, sig96(r, s, v)));
        tampered(w, to, data, bad);
        batch(w, to, data);
        require(t.balanceOf(R) == bal && t.balanceOf(address(b)) == 0, "not paid");
        require(b.verifyAddress() == DEAD, "made-up key left");
        emit log_named_uint("paid to the receiver", t.balanceOf(R));
        (, r, s, v) = made(d(4, X, X, 1, c, 9003));
        refused(address(b), abi.encodeCall(DK.transferReceipt, (4, X, X, 1, c, 9003, sig96(r, s, v))), "a made-up signature sent straight to the bridge, after the batch");
    }
}

// ethbridge-f50783cf: the owner hands its ownership to PQ, which then sets the signer that withdraw checks. withdraw
// pays its caller, PQ, which passes the tokens on in the same batch.
contract EthBridgeTest is Base {
    EB b = EB(0xF50783CFf2B7e880CE58588C849EA06B7a1e478b);
    address constant TK = 0x3b4f7CB9e60362A49dD04EB0091A374d340E3EfD;

    function d(address tk, uint256 a, address caller, string memory id) internal view returns (bytes32) {
        return eth(keccak256(abi.encodePacked(block.chainid, address(b), tk, a, caller, id)));
    }

    function test_ethbridge_f50783cf() public {
        IERC20 t = IERC20(TK);
        uint256 bal = t.balanceOf(address(b));
        emit log_named_uint("held", bal);
        PQ w = new PQ(pk(0));
        vm.prank(b.owner());
        b.transferOwnership(address(w));
        address[] memory t1 = new address[](1);
        t1[0] = address(b);
        bytes[] memory l = new bytes[](1);
        l[0] = abi.encodeCall(EB.changeSigner, (DEAD));
        batch(w, t1, l);
        vm.prank(X);
        refused(address(b), abi.encodeCall(EB.withdraw, (keySig(d(TK, bal, X, "k1")), "k1", TK, bal)), "an ordinary ECDSA key's signature");

        (address m, bytes32 r, bytes32 s, uint8 v) = made(d(TK, bal, address(w), "pq1"));
        address[] memory to = new address[](4);
        to[0] = address(b); to[1] = address(b); to[2] = address(b); to[3] = TK;
        bytes[] memory data = new bytes[](4);
        data[0] = abi.encodeCall(EB.changeSigner, (m));
        data[1] = abi.encodeCall(EB.withdraw, (rsv(r, s, v), "pq1", TK, bal));
        data[2] = abi.encodeCall(EB.changeSigner, (DEAD));
        data[3] = abi.encodeCall(IERC20.transfer, (R, bal));
        bytes[] memory bad = new bytes[](4);
        bad[0] = data[0]; bad[1] = data[1]; bad[2] = data[2];
        bad[3] = abi.encodeCall(IERC20.transfer, (X, bal));
        tampered(w, to, data, bad);
        batch(w, to, data);
        require(t.balanceOf(R) == bal && t.balanceOf(address(b)) == 0, "not paid");
        require(b.signer() == DEAD, "made-up signer left");
        emit log_named_uint("paid to the receiver", t.balanceOf(R));
        (, r, s, v) = made(d(TK, 1, X, "pq2"));
        vm.prank(X);
        refused(address(b), abi.encodeCall(EB.withdraw, (rsv(r, s, v), "pq2", TK, 1)), "a made-up signature sent straight to the bridge, after the batch");
    }
}

// cosmosbridge-e4e22a52: the owner points the bridge at PQVault and hands its ownership to it. withdraw asks the vault
// isValidator(signer), which is true only for the made-up address and only inside a PQ batch.
contract CosmosTest is Base {
    CB b = CB(0xE4E22A524f2b104cB71fB154f72736bd02722fF4);
    address constant USDC = 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48;

    function d(address to, uint256 a, bytes32 n) internal pure returns (bytes32) { return eth(keccak256(abi.encodePacked(to, a, n))); }

    function test_cosmosbridge_e4e22a52() public {
        IERC20 t = IERC20(USDC);
        uint256 bal = t.balanceOf(address(b));
        emit log_named_uint("held", bal);
        PQVault w = new PQVault(pk(0));
        vm.startPrank(b.owner());
        b.setVault(address(w));
        b.transferOwnership(address(w));
        vm.stopPrank();
        refused(address(b), abi.encodeCall(CB.withdraw, (bal, X, bytes32("k1"), keySig(d(X, bal, "k1")))), "an ordinary ECDSA key's signature");

        (address m, bytes32 r, bytes32 s, uint8 v) = made(d(R, bal, "pq1"));
        address[] memory to = new address[](3);
        to[0] = address(w); to[1] = address(b); to[2] = address(w);
        bytes[] memory data = new bytes[](3);
        data[0] = abi.encodeCall(PQVault.set, (m, true));
        data[1] = abi.encodeCall(CB.withdraw, (bal, R, bytes32("pq1"), rsv(r, s, v)));
        data[2] = abi.encodeCall(PQVault.set, (m, false));
        bytes[] memory bad = new bytes[](3);
        bad[0] = data[0]; bad[2] = data[2];
        bad[1] = abi.encodeCall(CB.withdraw, (bal, X, bytes32("pq1"), rsv(r, s, v)));
        tampered(w, to, data, bad);
        batch(w, to, data);
        require(t.balanceOf(R) == bal && t.balanceOf(address(b)) == 0, "not paid");
        require(b.owner() == address(w) && b.vault() == address(w) && !w.ok(m), "made-up validator left");
        emit log_named_uint("paid to the receiver", t.balanceOf(R));
        (, r, s, v) = made(d(X, 1, "pq2"));
        refused(address(b), abi.encodeCall(CB.withdraw, (1, X, bytes32("pq2"), rsv(r, s, v))), "a made-up signature sent straight to the bridge, after the batch");
    }
}
