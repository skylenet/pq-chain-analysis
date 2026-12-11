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
