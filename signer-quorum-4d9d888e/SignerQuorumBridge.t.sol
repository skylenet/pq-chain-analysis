// SPDX-License-Identifier: MIT
pragma solidity ^0.8.4;

interface Vm {
    function createSelectFork(string calldata, uint256) external returns (uint256);
    function envString(string calldata) external returns (string memory);
    function store(address, bytes32, bytes32) external;
    function sign(uint256, bytes32) external returns (uint8, bytes32, bytes32);
    function addr(uint256) external returns (address);
    function prank(address) external;
}
interface IUSDC { function balanceOf(address) external view returns (uint256); }
interface IBridge {
    function initializeBridge() external;
    function halt() external;
    function release(uint256 id, address receiver, uint256 amount, bytes[2] calldata sigs) external;
    function digest(uint256 id, address receiver, uint256 amount) external view returns (bytes32);
    function signer(address) external view returns (bool);
}

abstract contract Base {
    Vm constant vm = Vm(address(uint160(uint256(keccak256("hevm cheat code")))));
    event log_named_uint(string k, uint256 v);
    event log_named_address(string k, address v);
    event log_named_bytes(string k, bytes v);
    event log(string s);
    address constant BR = 0x4D9d888e934c35663756220bdb75FE51505fFFDc;
    address constant USDC = 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48;
    address constant ME = address(uint160(0xC0FFEE77));
    function setUp() public virtual { vm.createSelectFork(vm.envString("RPC"), 26752100); }
    function sg(uint256 k, bytes32 h) internal returns (bytes memory) {
        (uint8 v, bytes32 r, bytes32 s) = vm.sign(k, h);
        return abi.encodePacked(r, s, v);
    }
    function key(uint256 i) internal pure returns (uint256) { return uint256(keccak256(abi.encode("pq signer", i))); }
    function slotOf(address a) internal pure returns (bytes32) { return keccak256(abi.encode(a, uint256(2))); }
    function install(uint256 k) internal { vm.store(BR, slotOf(vm.addr(k)), bytes32(uint256(1))); }
    function ordered(uint256 k1, uint256 k2, bytes memory s1, bytes memory s2) internal returns (bytes[2] memory sigs) {
        address a1 = vm.addr(k1);
        address a2 = vm.addr(k2);
        if (a1 < a2) { sigs[0] = s1; sigs[1] = s2; } else { sigs[0] = s2; sigs[1] = s1; }
    }
    function callRelease(uint256 id, address recv, uint256 amt, bytes[2] memory sigs) internal returns (bool ok, bytes memory err) {
        (ok, err) = BR.call(abi.encodeWithSelector(IBridge.release.selector, id, recv, amt, sigs));
    }
    function signedSigs(uint256 id, address recv, uint256 amt, uint256 k1, uint256 k2) internal returns (bytes[2] memory) {
        bytes32 d = IBridge(BR).digest(id, recv, amt);
        bytes memory s1 = sg(k1, d);
        bytes memory s2 = sg(k2, d);
        return ordered(k1, k2, s1, s2);
    }
}

contract SignerQuorumBridge is Base {
    function test_signers() public {
        address[3] memory s = [address(0x1C3eaC6F7f8BDE59c205c658F062a2faBA4Bf109), address(0x62A24366a7bF19830eBf49c4a4227A9776D75F79), address(0x7025695eAdacB18D390829a5c0CE0194483dDA6C)];
        for (uint256 i; i < 3; i++) {
            require(IBridge(BR).signer(s[i]), "not a signer");
            emit log_named_address("signer", s[i]);
            emit log_named_uint("  has code", s[i].code.length);
        }
        require(!IBridge(BR).signer(vm.addr(key(1))), "test key already a signer");
        emit log_named_uint("signers", 3);
        emit log_named_uint("signatures needed", 2);
        emit log_named_uint("held, USDC raw", IUSDC(USDC).balanceOf(BR));
    }

    function test_paysOut() public {
        install(key(1)); install(key(2));
        uint256 held = IUSDC(USDC).balanceOf(BR);
        bytes[2] memory sigs = signedSigs(9999, ME, held, key(1), key(2));
        (bool ok,) = callRelease(9999, ME, held, sigs);
        require(ok, "two forged signers refused");
        uint256 got = IUSDC(USDC).balanceOf(ME);
        emit log_named_uint("held before, USDC raw", held);
        emit log_named_uint("forger got, USDC raw", got);
        emit log_named_uint("bridge left, USDC raw", IUSDC(USDC).balanceOf(BR));
        require(got == held && IUSDC(USDC).balanceOf(BR) == 0, "did not take all");
    }

    function test_oneSignatureChanged() public {
        install(key(1)); install(key(2));
        uint256 held = IUSDC(USDC).balanceOf(BR);
        bytes[2] memory sigs = signedSigs(9999, ME, held, key(1), key(2));
        sigs[1][5] = bytes1(uint8(sigs[1][5]) ^ 0xff); // one byte of the second signature changed
        (bool ok,) = callRelease(9999, ME, held, sigs);
        emit log_named_uint("one signature changed, paid", ok ? 1 : 0);
        require(!ok, "one signature changed passed");
        emit log("one signature changed: refused");
    }

    function test_oneKeyTwice() public {
        install(key(1));
        uint256 held = IUSDC(USDC).balanceOf(BR);
        bytes32 d = IBridge(BR).digest(9999, ME, held);
        bytes memory s = sg(key(1), d);
        bytes[2] memory sigs = [s, s];
        (bool ok,) = callRelease(9999, ME, held, sigs);
        emit log_named_uint("one key twice, paid", ok ? 1 : 0);
        require(!ok, "same signature twice passed");
        emit log("one key's signature twice: refused");
    }

    function test_realSigners() public {
        uint256 held = IUSDC(USDC).balanceOf(BR);
        bytes[2] memory sigs = signedSigs(9999, ME, held, key(1), key(2));
        (bool ok,) = callRelease(9999, ME, held, sigs);
        emit log_named_uint("test keys with the real signers, paid", ok ? 1 : 0);
        require(!ok, "non-signers passed");
        emit log("test keys against the real signers: refused");
    }

    function test_thirdKeyNotSigner() public {
        install(key(1)); install(key(2));
        uint256 held = IUSDC(USDC).balanceOf(BR);
        bytes[2] memory sigs = signedSigs(9999, ME, held, key(1), key(3));
        (bool ok,) = callRelease(9999, ME, held, sigs);
        emit log_named_uint("one signer and one non-signer, paid", ok ? 1 : 0);
        require(!ok, "third key passed");
        emit log("one signer with one non-signer: refused");
    }

    function test_swapped() public {
        install(key(1)); install(key(2));
        uint256 held = IUSDC(USDC).balanceOf(BR);
        bytes[2] memory sigs = signedSigs(9999, ME, held, key(1), key(2));
        (bytes[2] memory rev) = [sigs[1], sigs[0]];
        (bool ok,) = callRelease(9999, ME, held, rev);
        emit log_named_uint("signatures out of order, paid", ok ? 1 : 0);
        require(!ok, "descending signatures passed");
        emit log("signatures out of ascending order: refused");
    }

    function test_replay() public {
        install(key(1)); install(key(2));
        bytes[2] memory sigs = signedSigs(7, ME, 1e6, key(1), key(2));
        (bool ok,) = callRelease(7, ME, 1e6, sigs);
        require(ok, "first release refused");
        emit log("first release: paid");
        (ok,) = callRelease(7, ME, 1e6, sigs);
        emit log_named_uint("same id again, paid", ok ? 1 : 0);
        require(!ok, "replay passed");
        emit log("same id again: refused");
    }

    function test_halted() public {
        install(key(1)); install(key(2));
        uint256 held = IUSDC(USDC).balanceOf(BR);
        bytes32 d = IBridge(BR).digest(9999, ME, held);
        bytes memory hs1 = sg(key(1), d);
        bytes memory hs2 = sg(key(2), d);
        bytes[2] memory sigs = ordered(key(1), key(2), hs1, hs2);
        vm.store(BR, bytes32(uint256(9)), bytes32(uint256(1))); // halt flag
        (bool ok,) = callRelease(9999, ME, held, sigs);
        emit log_named_uint("halted, paid", ok ? 1 : 0);
        require(!ok, "halted passed");
        emit log("halted: refused");
    }

    function test_noSignerChange() public {
        // initializeBridge is the only writer of the signer list: one-time and deployer-only
        address deployer = 0x995adFf6c955e1D4222D311f63de26452e18e308;
        vm.prank(deployer);
        (bool ok,) = BR.call(abi.encodeWithSelector(IBridge.initializeBridge.selector));
        emit log_named_uint("initializeBridge again from its deployer, ok", ok ? 1 : 0);
        require(!ok, "initializeBridge ran again");
        vm.prank(ME);
        (ok,) = BR.call(abi.encodeWithSelector(IBridge.initializeBridge.selector));
        emit log_named_uint("initializeBridge from another account, ok", ok ? 1 : 0);
        require(!ok, "initializeBridge ran from another account");
        // halt needs a signer's own call
        vm.prank(ME);
        (ok,) = BR.call(abi.encodeWithSelector(IBridge.halt.selector));
        emit log_named_uint("halt from a non-signer, ok", ok ? 1 : 0);
        require(!ok, "halt ran from a non-signer");
        emit log("initializeBridge and halt from outside: refused");
    }

    function test_overLimit() public {
        install(key(1)); install(key(2));
        uint256 held = IUSDC(USDC).balanceOf(BR);
        bytes[2] memory sigs = signedSigs(9999, ME, held + 1, key(1), key(2));
        (bool ok,) = callRelease(9999, ME, held + 1, sigs);
        emit log_named_uint("more than held, paid", ok ? 1 : 0);
        require(!ok, "more than held passed");
        emit log("more than the balance: refused");
        try IBridge(BR).digest(9999, ME, 100_000e6 + 1) returns (bytes32) {
            revert("over the limit digested");
        } catch {
            emit log("100,000 USDC + 1 in one release: refused");
        }
    }
}
