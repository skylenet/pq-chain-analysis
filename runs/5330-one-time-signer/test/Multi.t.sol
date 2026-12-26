// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import "./OneTimeSigner.t.sol";

interface WX {
    function owner() external view returns (address);
    function transferOwnership(address) external;
    function acceptOwnership() external;
    function regOracle(address) external;
    function unregOracle(address) external;
    function oracles(address) external view returns (bool);
    function updateThreshold(uint8) external returns (bool);
    function threshold() external view returns (uint8);
    function thisChainId() external view returns (uint8);
    function claim(bytes calldata, bytes[] calldata) external returns (address);
    function rfox() external view returns (address);
}

interface BV {
    function owner() external view returns (address);
    function acceptOwnership() external;
    function addSigner(address) external;
    function removeSigner(address) external;
    function setThreshold(uint256) external;
    function setRedeemFee(uint256) external;
    function k() external view returns (uint256);
    function getSigners() external view returns (address[] memory);
    function supportedTokensList() external view returns (address[] memory);
    function fees(address) external view returns (uint256);
    function redeemFee() external view returns (uint256);
    function redeem(uint256, address, string calldata, address, bytes[] calldata) external;
}

interface TL {
    function schedule(address, uint256, bytes calldata, bytes32, bytes32, uint256) external;
    function execute(address, uint256, bytes calldata, bytes32, bytes32) external payable;
    function getMinDelay() external view returns (uint256);
}

struct FulfillTx { uint256 amount; string fromUser; address toUser; string fromChain; uint256 nonce; }

interface BA {
    function hasRole(bytes32, address) external view returns (bool);
    function grantRole(bytes32, address) external;
    function renounceRole(bytes32, address) external;
    function setRelayers(address[] calldata, uint256) external;
    function getRelayers() external view returns (address[] memory);
    function relayerConsensusThreshold() external view returns (uint256);
    function fulfill(FulfillTx calldata, bytes[] calldata) external;
    function supportedChainList() external view returns (bytes32[] memory);
    function exchangeRateFrom(bytes32) external view returns (uint256);
    function feeSend() external view returns (uint256);
    function feeFulfill() external view returns (uint256);
    function setFee(uint256, uint256) external;
    function TOKEN() external view returns (address);
}

struct WithdrawData {
    bytes32 bridgeId; uint256 bridgeIndex; address sender; uint256 chainId; uint256 sourceChainId;
    address sourceBridgeAddress; address tokenAddress; uint256 amount; bytes[] signatures;
}

interface DB {
    function hasRole(bytes32, address) external view returns (bool);
    function grantRole(bytes32, address) external;
    function revokeRole(bytes32, address) external;
    function renounceRole(bytes32, address) external;
    function bridge(WithdrawData calldata) external;
    function withdraw(bytes32) external payable;
    function supportedTokens(address) external view returns (uint256, bool, bool);
    function domainHash() external view returns (bytes32);
}

// ethwaxbridge-f60ab4a1: the owner hands its ownership to PQ (two steps), which unregisters every oracle the owner ever
// registered. One batch sets the threshold to 1, registers the made-up oracle, claims, and restores both.
contract EthWaxTest is Base {
    WX b = WX(0xF60AB4A139FcA6bb30B20c5ac5BBbff64Bf1b080);
    address[7] old = [0x0D27709B149fb6D5011A373e3f0ab23a506E1631, 0x57Cdab13237Dd92411546689792A07f45270dF2D,
        0x51E5f1572616425B3eC5E2177ef3fC92dd9868F4, 0xF4b9A6Dcc93CC1fa900748d47C606d42ca1AE511,
        0x8EF5A500FB6C442eB69A2B559718D219A086c35a, 0x6ae266bA6Ccc073D5105745BeB2D4217a7F5B1a2,
        0x57e32304C0ec326e25075DFeDA2BB850f30920A6];

    function le(uint256 x, uint256 n) internal pure returns (bytes memory o) { o = new bytes(n); for (uint256 i; i < n; i++) o[i] = bytes1(uint8(x >> (8 * i))); }

    function sd(uint256 id, uint256 q, address to) internal view returns (bytes memory) {
        return bytes.concat(le(id, 8), le(block.timestamp, 4), le(1, 8), le(q, 8), le(0x584f4652, 8), bytes1(b.thisChainId()),
            bytes20(to), new bytes(12));
    }

    function test_ethwaxbridge_f60ab4a1() public {
        IERC20 t = IERC20(b.rfox());
        uint256 bal = t.balanceOf(address(b));
        uint256 q = bal / 1e10;
        emit log_named_uint("held", bal);
        PQ w = new PQ(pk(0));
        vm.prank(b.owner());
        b.transferOwnership(address(w));
        uint256 n;
        for (uint256 i; i < old.length; i++) if (b.oracles(old[i])) n++;
        emit log_named_uint("oracles registered at the block, of the 7 the owner ever registered", n);
        address[] memory to = new address[](n + 1);
        bytes[] memory data = new bytes[](n + 1);
        to[0] = address(b); data[0] = abi.encodeCall(WX.acceptOwnership, ());
        uint256 j = 1;
        for (uint256 i; i < old.length; i++) if (b.oracles(old[i])) { to[j] = address(b); data[j++] = abi.encodeCall(WX.unregOracle, (old[i])); }
        batch(w, to, data);
        bytes[] memory ks = new bytes[](1);
        ks[0] = keySig(eth(keccak256(sd(777001, q, X))));
        refused(address(b), abi.encodeCall(WX.claim, (sd(777001, q, X), ks)), "an ordinary ECDSA key's signature");

        bytes memory data1 = sd(777002, q, R);
        (address m, bytes32 r, bytes32 s, uint8 v) = made(eth(keccak256(data1)));
        bytes[] memory sigs = new bytes[](1);
        sigs[0] = rsv(r, s, v);
        address[] memory pt = new address[](5);
        for (uint256 i; i < 5; i++) pt[i] = address(b);
        bytes[] memory pd = new bytes[](5);
        pd[0] = abi.encodeCall(WX.updateThreshold, (1));
        pd[1] = abi.encodeCall(WX.regOracle, (m));
        pd[2] = abi.encodeCall(WX.claim, (data1, sigs));
        pd[3] = abi.encodeCall(WX.unregOracle, (m));
        pd[4] = abi.encodeCall(WX.updateThreshold, (3));
        bytes[] memory bad = new bytes[](5);
        for (uint256 i; i < 5; i++) bad[i] = pd[i];
        bad[2] = abi.encodeCall(WX.claim, (sd(777002, q, X), sigs));
        tampered(w, pt, pd, bad);
        batch(w, pt, pd);
        require(t.balanceOf(R) == q * 1e10 && t.balanceOf(address(b)) == bal - q * 1e10, "not paid");
        require(!b.oracles(m) && b.threshold() == 3, "made-up oracle left");
        emit log_named_uint("paid to the receiver", t.balanceOf(R));
        emit log_named_uint("left, below the claim's 1e10 unit", t.balanceOf(address(b)));
        bytes memory data2 = sd(777003, 1, X);
        (, r, s, v) = made(eth(keccak256(data2)));
        sigs[0] = rsv(r, s, v);
        refused(address(b), abi.encodeCall(WX.claim, (data2, sigs)), "a made-up signature sent straight to the bridge, after the batch");
    }
}

// bridgevault-6c70c6a2: the owner is a timelock whose proposer and executor is the Safe 0xdb1a35b0; after its two-day
// delay it hands ownership to PQ. PQ replaces the four signers with three addresses nobody has a key for. One batch sets
// k to 1, and for each token adds a made-up signer, redeems the users' part and removes it, then restores k.
contract BridgeVaultTest is Base {
    BV b = BV(0x6c70c6A2b6B2b0d40e826bFDe89fE2e081Ca408B);
    TL tl = TL(0x99D3cF6a9FfeB0192ff2805659f6Ce6539B415d5);
    address constant SAFE = 0xDB1a35B0C8Bb727A8ce5314B4fCCa874614138BB;

    function d(uint256 a, address to, string memory op, address tk) internal view returns (bytes32) {
        return eth(keccak256(abi.encodePacked(uint8(0), a, to, op, tk, block.chainid)));
    }

    function test_bridgevault_6c70c6a2() public {
        PQ w = new PQ(pk(0));
        bytes memory call = abi.encodeWithSignature("transferOwnership(address)", address(w));
        uint256 delay = tl.getMinDelay();
        vm.prank(SAFE);
        tl.schedule(address(b), 0, call, bytes32(0), bytes32("5330"), delay);
        vm.warp(block.timestamp + delay + 1);
        vm.prank(SAFE);
        tl.execute(address(b), 0, call, bytes32(0), bytes32("5330"));
        emit log_named_uint("timelock delay waited, seconds", delay);
        if (b.owner() != address(w)) batch(w, one(address(b)), _one(abi.encodeCall(BV.acceptOwnership, ())));
        require(b.owner() == address(w), "owner");

        address[] memory sg = b.getSigners();
        address[] memory lt = new address[](3 + sg.length);
        bytes[] memory ld = new bytes[](3 + sg.length);
        for (uint256 i; i < 3; i++) { lt[i] = address(b); ld[i] = abi.encodeCall(BV.addSigner, (address(uint160(0xdead01 + i)))); }
        for (uint256 i; i < sg.length; i++) { lt[3 + i] = address(b); ld[3 + i] = abi.encodeCall(BV.removeSigner, (sg[i])); }
        batch(w, lt, ld);
        emit log_named_uint("old signers removed", sg.length);

        address[] memory tk = b.supportedTokensList();
        uint256 n;
        for (uint256 i; i < tk.length; i++) if (IERC20(tk[i]).balanceOf(address(b)) > b.fees(tk[i])) n++;
        address[] memory to = new address[](2 + 3 * n + 1);
        bytes[] memory data = new bytes[](2 + 3 * n + 1);
        uint256[] memory want = new uint256[](tk.length);
        to[0] = address(b); data[0] = abi.encodeCall(BV.setRedeemFee, (0));
        to[1] = address(b); data[1] = abi.encodeCall(BV.setThreshold, (1));
        uint256 j = 2;
        for (uint256 i; i < tk.length; i++) {
            uint256 a = IERC20(tk[i]).balanceOf(address(b)) - b.fees(tk[i]);
            if (a == 0) continue;
            want[i] = a;
            string memory op = string(abi.encodePacked("pq", bytes1(uint8(65 + i))));
            (address m, bytes32 r, bytes32 s, uint8 v) = made(d(a, R, op, tk[i]));
            bytes[] memory sigs = new bytes[](1);
            sigs[0] = rsv(r, s, v);
            to[j] = address(b); data[j++] = abi.encodeCall(BV.addSigner, (m));
            to[j] = address(b); data[j++] = abi.encodeCall(BV.redeem, (a, R, op, tk[i], sigs));
            to[j] = address(b); data[j++] = abi.encodeCall(BV.removeSigner, (m));
        }
        to[j] = address(b); data[j] = abi.encodeCall(BV.setThreshold, (3));
        bytes[] memory ks = new bytes[](3);
        ks[0] = keySig(d(1, X, "k1", tk[0])); ks[1] = ks[0]; ks[2] = ks[0];
        refused(address(b), abi.encodeCall(BV.redeem, (1, X, "k1", tk[0], ks)), "an ordinary ECDSA key's signature");
        bytes[] memory bad = new bytes[](data.length);
        for (uint256 i; i < data.length; i++) bad[i] = data[i];
        bad[0] = abi.encodeCall(BV.setRedeemFee, (1));
        tampered(w, to, data, bad);
        batch(w, to, data);
        for (uint256 i; i < tk.length; i++) {
            if (want[i] == 0) continue;
            require(IERC20(tk[i]).balanceOf(R) == want[i] && IERC20(tk[i]).balanceOf(address(b)) == b.fees(tk[i]), "not paid");
            emit log_named_address("token", tk[i]);
            emit log_named_uint("  paid to the receiver", want[i]);
            emit log_named_uint("  left: booked fees", b.fees(tk[i]));
        }
        require(b.k() == 3 && b.getSigners().length == 3, "made-up signer left");
        (, bytes32 r2, bytes32 s2, uint8 v2) = made(d(1, X, "pq9", tk[0]));
        ks[0] = rsv(r2, s2, v2); ks[1] = ks[0]; ks[2] = ks[0];
        refused(address(b), abi.encodeCall(BV.redeem, (1, X, "pq9", tk[0], ks)), "a made-up signature sent straight to the vault, after the batch");
    }

    function _one(bytes memory x) internal pure returns (bytes[] memory y) { y = new bytes[](1); y[0] = x; }
}

// bridgeassisttransferupgradeable-1b2322a5: the manager Safe 0x0a5a...779a grants its manager and admin roles to PQ and
// renounces them. PQ replaces the relayers with one address nobody has a key for. One batch sets the fulfil fee to 0,
// installs the made-up relayer, fulfils the whole balance and puts the keyless relayer back.
contract BridgeAssistTest is Base {
    BA b = BA(0x1B2322a56f43DBDcB19fcd97527EeB734EEeD119);
    address constant SAFE = 0x0A5a73CDC010BeD0b58EC9023dcF210D078A779a;
    bytes32 constant MANAGER = keccak256("MANAGER_ROLE");

    function d(FulfillTx memory x) internal view returns (bytes32) {
        bytes32 ds = keccak256(abi.encode(keccak256("EIP712Domain(string name,string version,uint256 chainId,address verifyingContract)"),
            keccak256("BridgeAssist"), keccak256("1.0"), block.chainid, address(b)));
        bytes32 sh = keccak256(abi.encode(keccak256("FulfillTx(uint256 amount,string fromUser,address toUser,string fromChain,uint256 nonce)"),
            x.amount, keccak256(bytes(x.fromUser)), x.toUser, keccak256(bytes(x.fromChain)), x.nonce));
        return keccak256(abi.encodePacked("\x19\x01", ds, sh));
    }

    function str(bytes32 x) internal pure returns (string memory) {
        uint256 n;
        while (n < 32 && x[n] != 0) n++;
        bytes memory o = new bytes(n);
        for (uint256 i; i < n; i++) o[i] = x[i];
        return string(o);
    }

    function test_bridgeassist_1b2322a5() public {
        IERC20 t = IERC20(b.TOKEN());
        uint256 bal = t.balanceOf(address(b));
        emit log_named_uint("held", bal);
        PQ w = new PQ(pk(0));
        bool admin = b.hasRole(bytes32(0), SAFE);
        vm.startPrank(SAFE);
        b.grantRole(MANAGER, address(w));
        if (admin) b.grantRole(bytes32(0), address(w));
        b.renounceRole(MANAGER, SAFE);
        if (admin) b.renounceRole(bytes32(0), SAFE);
        vm.stopPrank();
        emit log_named_uint("the Safe also held the admin role", admin ? 1 : 0);
        address[] memory k1 = new address[](1);
        k1[0] = DEAD;
        batch(w, one(address(b)), _one(abi.encodeCall(BA.setRelayers, (k1, 1))));

        string memory ch = str(b.supportedChainList()[0]);
        uint256 rate = b.exchangeRateFrom(bytes32(bytes(ch)));
        uint256 a = bal / rate;
        FulfillTx memory kx = FulfillTx(a, "k", X, ch, 1);
        bytes[] memory s1 = new bytes[](1);
        s1[0] = keySig(d(kx));
        refused(address(b), abi.encodeCall(BA.fulfill, (kx, s1)), "an ordinary ECDSA key's signature");

        FulfillTx memory px = FulfillTx(a, "pq", R, ch, 1);
        (address m, bytes32 r, bytes32 s, uint8 v) = made(d(px));
        s1[0] = rsv(r, s, v);
        address[] memory mk = new address[](1);
        mk[0] = m;
        bool fee = b.feeFulfill() != 0;
        uint256 n = fee ? 4 : 3;
        address[] memory to = new address[](n);
        bytes[] memory data = new bytes[](n);
        uint256 j;
        if (fee) { to[j] = address(b); data[j++] = abi.encodeCall(BA.setFee, (b.feeSend(), 0)); }
        to[j] = address(b); data[j++] = abi.encodeCall(BA.setRelayers, (mk, 1));
        to[j] = address(b); data[j++] = abi.encodeCall(BA.fulfill, (px, s1));
        to[j] = address(b); data[j++] = abi.encodeCall(BA.setRelayers, (k1, 1));
        bytes[] memory bad = new bytes[](n);
        for (uint256 i; i < n; i++) bad[i] = data[i];
        bad[n - 2] = abi.encodeCall(BA.fulfill, (FulfillTx(a, "pq", X, ch, 1), s1));
        tampered(w, to, data, bad);
        batch(w, to, data);
        require(t.balanceOf(R) == a * rate && t.balanceOf(address(b)) == bal - a * rate, "not paid");
        require(b.getRelayers()[0] == DEAD, "made-up relayer left");
        emit log_named_uint("paid to the receiver", t.balanceOf(R));
        emit log_named_uint("left, below one unit of the exchange rate", t.balanceOf(address(b)));
        FulfillTx memory zx = FulfillTx(1, "pq", X, ch, 2);
        (, r, s, v) = made(d(zx));
        s1[0] = rsv(r, s, v);
        refused(address(b), abi.encodeCall(BA.fulfill, (zx, s1)), "a made-up signature sent straight to the bridge, after the batch");
    }

    function _one(bytes memory x) internal pure returns (bytes[] memory y) { y = new bytes[](1); y[0] = x; }
}

// dbridge-a7c14010: the admin 0xfaf28f1b grants its admin role to PQ and renounces it. PQ revokes the three relayers.
// One batch grants the relayer role to the made-up address and to PQ itself (bridge needs a relayer as sender), sends
// bridge with that one made-up signature three times (the code does not require distinct signers), withdraws, and
// revokes both roles.
contract DBridgeTest is Base {
    DB b = DB(0xa7C14010afA616fa23A2Bb0A94d76Dd57dde644d);
    address constant ADMIN = 0xfAf28f1b60F70048d4744db7358f0773ad2D9022;
    address constant VOW = 0x1BBf25e71EC48B84d773809B4bA55B6F4bE946Fb;
    bytes32 constant RELAYER = keccak256("RELAYER_ROLE");
    address[3] rel = [0x0414b0Da467B79d47A37eBF48794354b59eD2d8E, 0x24c71FcFa175CBCfadA4cc1E9C84D7DEad31B3Bf,
        0xC96E3f653cd8103E19c89381133ca91b34e6D231];

    function d(bytes32 id, address snd, uint256 a) internal view returns (bytes32) {
        return keccak256(abi.encodePacked("\x19\x01", b.domainHash(), keccak256(abi.encode(
            keccak256(abi.encodePacked("BridgeToken(bytes32 bridgeId,address sender,uint256 chainId,address tokenAddress,uint256 amount)")),
            id, snd, block.chainid, VOW, a))));
    }

    function wd(address snd, uint256 a, uint256 idx, bytes memory sig) internal view returns (WithdrawData memory x, bytes32 id) {
        id = keccak256(abi.encodePacked(snd, address(0x5330), block.chainid, VOW, a, idx));
        bytes[] memory sigs = new bytes[](3);
        sigs[0] = sig; sigs[1] = sig; sigs[2] = sig;
        x = WithdrawData(id, idx, snd, block.chainid, 56, address(0x5330), VOW, a, sigs);
    }

    function test_dbridge_a7c14010() public {
        IERC20 t = IERC20(VOW);
        uint256 bal = t.balanceOf(address(b));
        (uint256 fee,, bool mintable) = b.supportedTokens(VOW);
        emit log_named_uint("held", bal);
        emit log_named_uint("VOW mintable here", mintable ? 1 : 0);
        emit log_named_uint("platform fee, wei", fee);
        for (uint256 i; i < 3; i++) require(b.hasRole(RELAYER, rel[i]), "relayer list");
        PQ w = new PQ(pk(0));
        vm.deal(address(w), fee);
        vm.startPrank(ADMIN);
        b.grantRole(bytes32(0), address(w));
        b.renounceRole(bytes32(0), ADMIN);
        vm.stopPrank();
        address[] memory lt = new address[](3);
        bytes[] memory ld = new bytes[](3);
        for (uint256 i; i < 3; i++) { lt[i] = address(b); ld[i] = abi.encodeCall(DB.revokeRole, (RELAYER, rel[i])); }
        batch(w, lt, ld);

        (WithdrawData memory kx,) = wd(X, bal, 1, "");
        kx.signatures[0] = keySig(d(kx.bridgeId, X, bal)); kx.signatures[1] = kx.signatures[0]; kx.signatures[2] = kx.signatures[0];
        vm.prank(rel[0]);
        refused(address(b), abi.encodeCall(DB.bridge, (kx)), "an ordinary ECDSA key's signature, from a revoked relayer");

        (WithdrawData memory px, bytes32 pid) = wd(R, bal, 2, "");
        (address m, bytes32 r, bytes32 s, uint8 v) = made(d(pid, R, bal));
        px.signatures[0] = rsv(r, s, v); px.signatures[1] = px.signatures[0]; px.signatures[2] = px.signatures[0];
        address[] memory to = new address[](6);
        for (uint256 i; i < 6; i++) to[i] = address(b);
        uint256[] memory val = new uint256[](6);
        val[3] = fee;
        bytes[] memory data = new bytes[](6);
        data[0] = abi.encodeCall(DB.grantRole, (RELAYER, m));
        data[1] = abi.encodeCall(DB.grantRole, (RELAYER, address(w)));
        data[2] = abi.encodeCall(DB.bridge, (px));
        data[3] = abi.encodeCall(DB.withdraw, (pid));
        data[4] = abi.encodeCall(DB.revokeRole, (RELAYER, m));
        data[5] = abi.encodeCall(DB.revokeRole, (RELAYER, address(w)));
        bytes[] memory bad = new bytes[](6);
        for (uint256 i; i < 6; i++) bad[i] = data[i];
        bad[1] = abi.encodeCall(DB.grantRole, (RELAYER, X));
        tampered(w, to, data, bad);
        batchv(w, to, val, data);
        require(t.balanceOf(R) == bal && t.balanceOf(address(b)) == 0, "not paid");
        require(!b.hasRole(RELAYER, m) && !b.hasRole(RELAYER, address(w)), "made-up relayer left");
        emit log_named_uint("paid to the receiver", t.balanceOf(R));
        (WithdrawData memory zx, bytes32 zid) = wd(X, 1, 3, "");
        (, r, s, v) = made(d(zid, X, 1));
        zx.signatures[0] = rsv(r, s, v); zx.signatures[1] = zx.signatures[0]; zx.signatures[2] = zx.signatures[0];
        vm.prank(rel[0]);
        refused(address(b), abi.encodeCall(DB.bridge, (zx)), "a made-up signature sent straight to the bridge, after the batch");
    }
}
