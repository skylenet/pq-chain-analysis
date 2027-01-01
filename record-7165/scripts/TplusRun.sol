// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;
interface IHub {
    function getSecurityCouncil() external view returns (address[] memory, uint256);
    function scheduleOperation(bytes32, bytes calldata, uint256, uint256, address[] calldata, bytes[] calldata) external returns (bytes32);
    function executeOperation(bytes32, bytes32, bytes calldata, address[] calldata, bytes[] calldata) external;
}
/// Schedules an operation with the committee's signatures and executes it in the same call, without council
/// signatures; returns the council before and after.
contract TplusRun {
    function go(address hub, bytes32 opType, bytes calldata params, uint256 nonce, uint256 deadline, address[] calldata signers, bytes[] calldata sigs)
        external returns (address[] memory before, uint256 thrBefore, bytes32 opId, address[] memory afterC, uint256 thrAfter)
    {
        (before, thrBefore) = IHub(hub).getSecurityCouncil();
        opId = IHub(hub).scheduleOperation(opType, params, nonce, deadline, signers, sigs);
        IHub(hub).executeOperation(opId, opType, params, new address[](0), new bytes[](0));
        (afterC, thrAfter) = IHub(hub).getSecurityCouncil();
    }
}
