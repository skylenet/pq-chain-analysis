// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;
/// Put at an actor's address by a code override: runs each call from that address, in order,
/// and returns every call's success flag and returned data. It never reverts itself.
contract Batch {
    function run(address[] calldata to, bytes[] calldata data) external payable returns (bool[] memory ok, bytes[] memory ret) {
        ok = new bool[](to.length); ret = new bytes[](to.length);
        for (uint256 i; i < to.length; i++) { (ok[i], ret[i]) = to[i].call(data[i]); }
    }
    fallback() external payable {}
}
