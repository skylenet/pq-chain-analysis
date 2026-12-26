// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

// The one-time-signer route of #5330, run on a fork at block 26,600,000 (the cards' block).
// For each bridge, its owner or admin hands its signer setting to PQ, a contract that runs a list of calls only on a
// hash-based (Lamport) one-time signature over the whole list. One PQ batch installs a made-up ecrecover address as the
// bridge's signer, pays out with that address's made-up signature, and removes it again, in one transaction. Nobody
// holds a key for that address, and it is approved only inside the batch.
// Every test checks: (1) after the handover and lock, an ordinary ECDSA key's signature sent straight to the bridge is
// refused; (2) a batch with the receiver changed is refused by PQ; (3) the signed batch pays the pool to the receiver;
// (4) the made-up signature sent straight to the bridge afterwards is refused.

interface Vm {
    function prank(address) external;
    function startPrank(address) external;
    function stopPrank() external;
    function deal(address, uint256) external;
    function warp(uint256) external;
    function sign(uint256, bytes32) external returns (uint8, bytes32, bytes32);
    function addr(uint256) external returns (address);
    function expectRevert() external;
}

interface IERC20 {
    function balanceOf(address) external view returns (uint256);
    function transfer(address, uint256) external returns (bool);
}

contract PQ {
    bytes32 public pub;
    constructor(bytes32 p) { pub = p; }

    function digest(bytes32 next, address[] memory to, uint256[] memory val, bytes[] memory data) public view returns (bytes32) {
        return keccak256(abi.encode(address(this), next, to, val, data));
    }

    function go(bytes32 next, address[] calldata to, uint256[] calldata val, bytes[] calldata data, bytes32[256] calldata sig,
        bytes32[256] calldata other) external
    {
        bytes32 m = digest(next, to, val, data);
        bytes32[] memory h = new bytes32[](512);
        for (uint256 i; i < 256; i++) {
            uint256 b = (uint256(m) >> i) & 1;
            h[2 * i + b] = keccak256(abi.encode(sig[i]));
            h[2 * i + 1 - b] = other[i];
        }
        require(keccak256(abi.encodePacked(h)) == pub, "pq signature");
        pub = next;
        for (uint256 i; i < to.length; i++) {
            (bool ok, bytes memory e) = to[i].call{value: val[i]}(data[i]);
            if (!ok) assembly { revert(add(e, 32), mload(e)) }
        }
    }

    receive() external payable {}
}

// Cosmos's bridge asks its vault isValidator(signer): this vault answers from a set only PQ's own batch can change.
contract PQVault is PQ {
    mapping(address => bool) public ok;
    constructor(bytes32 p) PQ(p) {}
    function set(address a, bool v) external { require(msg.sender == address(this), "only a pq batch"); ok[a] = v; }
    function isValidator(address a) external view returns (bool) { return ok[a]; }
}

abstract contract Base {
    Vm constant vm = Vm(0x7109709ECfa91a80626fF3989D68f67F5b1DD12D);
    address constant R = address(0x000000000000000000000000000000000000bEEF);
    address constant X = address(0x000000000000000000000000000000000000BAd0);
    address constant DEAD = address(0x000000000000000000000000000000000000dEaD);
    uint256 seed;

    event log_named_uint(string, uint256);
    event log_named_address(string, address);
    event log(string);

    function sec(uint256 s, uint256 i, uint256 b) internal pure returns (bytes32) { return keccak256(abi.encode("lamport", s, i, b)); }

    function pk(uint256 s) internal pure returns (bytes32) {
        bytes32[] memory h = new bytes32[](512);
        for (uint256 i; i < 256; i++) for (uint256 b; b < 2; b++) h[2 * i + b] = keccak256(abi.encode(sec(s, i, b)));
        return keccak256(abi.encodePacked(h));
    }

    function lam(uint256 s, bytes32 m) internal pure returns (bytes32[256] memory sg, bytes32[256] memory o) {
        for (uint256 i; i < 256; i++) {
            uint256 b = (uint256(m) >> i) & 1;
            sg[i] = sec(s, i, b);
            o[i] = keccak256(abi.encode(sec(s, i, 1 - b)));
        }
    }

    // Run one batch signed with key number `seed`, chaining to key `seed + 1`.
    function batch(PQ w, address[] memory to, bytes[] memory data) internal { batchv(w, to, new uint256[](to.length), data); }

    function batchv(PQ w, address[] memory to, uint256[] memory val, bytes[] memory data) internal {
        bytes32 next = pk(seed + 1);
        (bytes32[256] memory sg, bytes32[256] memory o) = lam(seed, w.digest(next, to, val, data));
        w.go(next, to, val, data, sg, o);
        seed++;
    }

    // The same signature over a batch whose receiver was changed: PQ must refuse it.
    function tampered(PQ w, address[] memory to, bytes[] memory signed, bytes[] memory sent) internal {
        bytes32 next = pk(seed + 1);
        uint256[] memory val = new uint256[](to.length);
        (bytes32[256] memory sg, bytes32[256] memory o) = lam(seed, w.digest(next, to, val, signed));
        (bool ok,) = address(w).call(abi.encodeCall(PQ.go, (next, to, val, sent, sg, o)));
        require(!ok, "a tampered batch passed");
        emit log("refused: the batch with the receiver changed");
    }

    // A made-up signature: (r, s = 1, v = 27) recovers to an address that fits this one digest. Nobody holds its key.
    function made(bytes32 d) internal pure returns (address a, bytes32 r, bytes32 s, uint8 v) {
        for (uint256 i = 1; i < 99; i++) {
            a = ecrecover(d, 27, bytes32(i), bytes32(uint256(1)));
            if (a != address(0)) return (a, bytes32(i), bytes32(uint256(1)), 27);
        }
        revert("no r");
    }

    function rsv(bytes32 r, bytes32 s, uint8 v) internal pure returns (bytes memory) { return abi.encodePacked(r, s, v); }

    function eth(bytes32 h) internal pure returns (bytes32) { return keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", h)); }

    function keySig(bytes32 d) internal returns (bytes memory) {
        (uint8 v, bytes32 r, bytes32 s) = vm.sign(7, d);
        return abi.encodePacked(r, s, v);
    }

    function refused(address c, bytes memory data, string memory what) internal {
        (bool ok,) = c.call(data);
        require(!ok, what);
        emit log(string.concat("refused: ", what));
    }

    function one(address a) internal pure returns (address[] memory x) { x = new address[](1); x[0] = a; }
}
