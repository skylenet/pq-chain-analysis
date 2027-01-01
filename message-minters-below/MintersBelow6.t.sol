// SPDX-License-Identifier: MIT
pragma solidity ^0.8.4;
struct W { address addr; uint256 x; uint256 y; uint256 k; }
interface Vm { function createSelectFork(string calldata, uint256) external returns (uint256); function envString(string calldata) external returns (string memory); function prank(address) external; function startPrank(address) external; function stopPrank() external; function deal(address, uint256) external; function warp(uint256) external; function roll(uint256) external; function store(address, bytes32, bytes32) external; function load(address, bytes32) external view returns (bytes32); function sign(uint256, bytes32) external returns (uint8, bytes32, bytes32); function createWallet(uint256) external returns (W memory); function addr(uint256) external returns (address); function mockCall(address, bytes calldata, bytes calldata) external; function clearMockedCalls() external; }
interface T { function balanceOf(address) external view returns (uint256); function transfer(address, uint256) external returns (bool); function approve(address, uint256) external returns (bool); function totalSupply() external view returns (uint256); function decimals() external view returns (uint8); }
abstract contract Base {
    Vm constant vm = Vm(address(uint160(uint256(keccak256("hevm cheat code"))))); event log_named_uint(string k, uint256 v); event log_named_address(string k, address v); event log_named_bytes(string k, bytes v); event log(string s);
    address constant ME = address(0xC0FFEE77);
    function setUp() public virtual { vm.createSelectFork(vm.envString("RPC"), 26738500); }
    function sg(uint256 k, bytes32 h) internal returns (bytes memory) { (uint8 v, bytes32 r, bytes32 s) = vm.sign(k, h); return abi.encodePacked(r, s, v); }
    function es(bytes32 h) internal pure returns (bytes32) { return keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", h)); }
}


struct EP { uint32 vid; address target; bytes callData; uint256 expiration; bytes signatures; } struct Ul { uint64 c; uint8 rc; uint8 oc; uint8 ot; address[] r; address[] o; } struct Or { uint32 e; bytes32 s; uint64 n; }
interface Dv { function vid() external view returns (uint32); function quorum() external view returns (uint64); function signerSize() external view returns (uint64); function setSigner(address, bool) external; function hashCallData(uint32, address, bytes calldata, uint256) external view returns (bytes32); function quorumChangeAdmin(EP calldata) external; function execute(EP[] calldata) external; }
interface Lb { function getUlnConfig(address, uint32) external view returns (Ul memory); function verify(bytes calldata, bytes32, uint64) external; function commitVerification(bytes calldata, bytes32) external; }
interface En { function getReceiveLibrary(address, uint32) external view returns (address, bool); function inboundNonce(address, uint32, bytes32) external view returns (uint64); function lzReceive(Or calldata, address, bytes32, bytes calldata, bytes calldata) external payable; function delegates(address) external view returns (address); }
interface Oa { function peers(uint32) external view returns (bytes32); function token() external view returns (address); function sharedDecimals() external view returns (uint8); }
abstract contract Lz is Base {
    En constant EP2 = En(0x1a44076050125825900e736c501f859c50fE728c); uint256[] ks; uint256 keys;
    function k(uint256 i) internal pure returns (uint256) { return uint256(keccak256(abi.encode("pq dvn", i))); }
    function sorted(uint256 n) internal { delete ks; for (uint256 i; i < n; i++) ks.push(k(i)); for (uint256 i; i < n; i++) for (uint256 j = i + 1; j < n; j++) if (vm.addr(ks[j]) < vm.addr(ks[i])) (ks[i], ks[j]) = (ks[j], ks[i]); }
    function sgn(bytes32 h) internal returns (bytes memory r) { for (uint256 i; i < ks.length; i++) r = abi.encodePacked(r, sg(ks[i], es(h))); }
    mapping(address => bool) set_;
    function forgeDvn(address d, address lib, bytes memory hd, bytes32 ph) internal returns (bool) {
        uint64 q; try Dv(d).quorum() returns (uint64 x) { q = x; } catch { emit log_named_address("  NOT a LayerZero DVN contract", d); return false; }
        sorted(q); uint32 v = Dv(d).vid(); uint256 ex = block.timestamp + 1 days; bytes memory cd; if (!set_[d]) { set_[d] = true; cd = abi.encode(ME); bytes memory sig0 = sgn(Dv(d).hashCallData(v, d, cd, ex)); vm.prank(ME); try Dv(d).quorumChangeAdmin(EP(v, d, cd, ex, sig0)) { revert("unlisted keys took a DVN"); } catch {}
        for (uint256 i; i < q; i++) { vm.prank(d); try Dv(d).setSigner(vm.addr(ks[i]), true) {} catch {} } keys += q; vm.prank(ME); Dv(d).quorumChangeAdmin(EP(v, d, cd, ex, sig0)); }
        cd = abi.encodeCall(Lb.verify, (hd, ph, type(uint64).max)); EP[] memory p = new EP[](1); p[0] = EP(v, lib, cd, ex, sgn(Dv(d).hashCallData(v, lib, cd, ex))); vm.prank(ME); Dv(d).execute(p); emit log_named_address("  DVN forged", d); emit log_named_uint("    quorum", q); return true; }
    function chosen(Ul memory u) internal pure returns (address[] memory r) { r = new address[](u.r.length + u.ot); for (uint256 i; i < u.r.length; i++) r[i] = u.r[i]; for (uint256 i; i < u.ot; i++) r[u.r.length + i] = u.o[i]; }
    function take(address app, uint32 eid, uint256 want, bool short_) internal returns (uint256 got) {
        T t = T(Oa(app).token()); uint256 held = t.balanceOf(app); uint256 rate = 10 ** (uint256(t.decimals()) - Oa(app).sharedDecimals()); uint256 sd = (want == 0 ? held : want) / rate; emit log_named_uint("held, whole tokens", held / 10 ** t.decimals());
        bytes memory m = abi.encodePacked(bytes32(uint256(uint160(ME))), uint64(sd)); got = deliver(app, eid, m, short_, t); }
    function deliver(address app, uint32 eid, bytes memory m, bool short_, T t) internal returns (uint256) {
        bytes32 peer = Oa(app).peers(eid); require(peer != 0, "no peer"); uint64 n = EP2.inboundNonce(app, eid, peer) + 1; (address lib,) = EP2.getReceiveLibrary(app, eid); bytes32 g = keccak256(abi.encodePacked("pq", app, n)); bytes memory hd = abi.encodePacked(uint8(1), n, eid, peer, uint32(30101), bytes32(uint256(uint160(app)))); bytes32 ph = keccak256(abi.encodePacked(g, m));
        Ul memory u = Lb(lib).getUlnConfig(app, eid); address[] memory c = chosen(u); emit log_named_uint("required", u.r.length); emit log_named_uint("optional needed", u.ot); keys = 0; bool all_ = true;
        (bool ok,) = lib.call(abi.encodeCall(Lb.commitVerification, (hd, ph))); require(!ok, "committed with no proof"); for (uint256 i; i < c.length - (short_ ? 1 : 0); i++) if (!forgeDvn(c[i], lib, hd, ph)) { all_ = false; vm.prank(c[i]); Lb(lib).verify(hd, ph, type(uint64).max); }
        (ok,) = lib.call(abi.encodeCall(Lb.commitVerification, (hd, ph))); if (short_) { require(!ok, "one verifier short passed"); emit log("one verifier short: refused"); return 0; } require(ok, "commit"); emit log_named_uint("signer keys forged", keys); emit log_named_uint("every verifier forged from keys", all_ ? 1 : 0);
        uint256 b = t.balanceOf(ME); vm.prank(ME); bytes memory e; (ok, e) = address(EP2).call(abi.encodeCall(En.lzReceive, (Or(eid, peer, n), app, g, m, ""))); if (!ok) emit log_named_bytes("delivery refused", e); uint256 got = t.balanceOf(ME) - b; emit log_named_uint("forger got, whole tokens", got / 10 ** t.decimals()); return got; }
}

interface E1 { function getInboundNonce(uint16, bytes calldata) external view returns (uint64); }
interface U1 { function getUlnConfig(address, uint32) external view returns (Ul memory); function getExecutor(address, uint32) external view returns (address); function commitVerification(bytes calldata, uint256) external; }
interface V1 { function trustedRemoteLookup(uint16) external view returns (bytes memory); function sharedDecimals() external view returns (uint8); }
interface Pr { function setPeer(uint32, bytes32) external; function owner() external view returns (address); }
interface Vt { function vault() external view returns (address); }
contract MintersBelow6 is Lz {
    E1 constant EP1 = E1(0x66A71Dcef29A0fFBDBE3c6a460a3B5BC225Cd675); address constant U301 = 0x245B6e8FFE9ea5Fc301e32d16F66bD4C2123eEfC;
    struct Pk { bytes hd; bytes32 g; bytes m; bytes32 ph; }
    function pkt(address app, uint16 cid, uint64 sd) internal view returns (Pk memory k) { return pktM(app, cid, abi.encodePacked(uint8(0), bytes32(uint256(uint160(ME))), sd)); }
    function pktM(address app, uint16 cid, bytes memory m) internal view returns (Pk memory k) {
        bytes memory path = V1(app).trustedRemoteLookup(cid); require(path.length == 40, "no trusted remote");
        uint64 n = EP1.getInboundNonce(cid, path) + 1;
        k.m = m; k.g = keccak256(abi.encodePacked("pq", app, n));
        k.hd = abi.encodePacked(uint8(1), n, uint32(cid), bytes32(uint256(uint160(bytes20(path)))), uint32(101), bytes32(uint256(uint160(app))));
        k.ph = keccak256(abi.encodePacked(k.g, k.m)); }
    function v1(address app, uint16 cid, uint64 sd, bool short_) internal returns (uint256) { return v1k(app, cid, pkt(app, cid, sd), short_, T(app)); }
    function v1k(address app, uint16 cid, Pk memory k, bool short_, T t) internal returns (uint256) {
        Ul memory u = U1(U301).getUlnConfig(app, cid); address[] memory c = chosen(u);
        emit log_named_uint("required", u.r.length); emit log_named_uint("optional needed", u.ot); keys = 0;
        for (uint256 i; i < c.length - (short_ ? 1 : 0); i++) require(forgeDvn(c[i], U301, k.hd, k.ph), "not a DVN");
        return commit(app, cid, k, short_, t); }
    function commit(address app, uint16 cid, Pk memory k, bool short_, T t) internal returns (uint256) {
        address ex = U1(U301).getExecutor(app, cid); uint256 b = t.balanceOf(ME); vm.prank(ex);
        (bool ok, bytes memory e) = U301.call(abi.encodeCall(U1.commitVerification, (abi.encodePacked(k.hd, k.g, k.m), 500000)));
        if (short_) { require(!ok, "one verifier short passed"); emit log("one verifier short: refused"); return 0; }
        if (!ok) { emit log_named_bytes("commit refused", e); return 0; }
        uint256 got = t.balanceOf(ME) - b; emit log_named_uint("forger got, whole tokens", got / 10 ** t.decimals()); return got; }
    // The message states an amount in the token's shared decimals; a first message of one unit shows what one unit mints here.
    function goV1(address app, uint16 cid) internal { T t = T(app); uint256 s = t.totalSupply(); emit log_named_uint("supply, whole tokens", s / 10 ** t.decimals());
        v1(app, cid, 1, true); uint256 unit = v1(app, cid, 1, false); emit log_named_uint("one shared unit mints, raw", unit); require(unit > 0, "nothing minted");
        uint256 s1 = t.totalSupply(); uint256 g = v1(app, cid, uint64(s / unit), false); emit log_named_uint("RAW GOT", g); emit log_named_uint("supply grew, raw", t.totalSupply() - s1); require(g > 0, "nothing minted"); }
    function test_83e817e1() public { goV1(0x83e817E1574e2201a005EC0f7e700ED5606F555E, 110); }
    function test_0b7f0e51() public { goV1(0x0B7f0e51Cd1739D6C96982D55aD8fA634dd43A9C, 110); }
    function test_193f4a4a() public { goV1(0x193f4A4a6ea24102F49b931DEeeb931f6E32405d, 110); }

    // UNA: an OFT of the first version, whose message is abi.encode(uint16 0, bytes to, uint amount) in the token's own decimals, and which is capped.
    function test_0b6f3ea2() public { address a = 0x0B6f3eA2814F3FFf804bA5D5c237aebbc364fba9; T t = T(a); uint256 s = t.totalSupply(); uint256 room = Cp(a).cap() - s;
        emit log_named_uint("supply, whole tokens", s / 1e18); emit log_named_uint("room under the cap, whole tokens", room / 1e18);
        v1k(a, 184, pktM(a, 184, abi.encode(uint16(0), abi.encodePacked(ME), room)), true, t);
        uint256 over = v1k(a, 184, pktM(a, 184, abi.encode(uint16(0), abi.encodePacked(ME), room + 1)), false, t); require(over == 0, "over the cap minted"); emit log("one more than the cap: not minted");
        uint256 g = v1k(a, 184, pktM(a, 184, abi.encode(uint16(0), abi.encodePacked(ME), room)), false, t); emit log_named_uint("RAW GOT", g); require(g == room, "mint"); emit log_named_uint("supply now, whole tokens", t.totalSupply() / 1e18); }
    // XVS: the bridge mints XVS, at most a USD limit per message and per day from BSC, through an oracle price.
    function test_888e3176() public { address a = 0x888E317606b4c590BBAD88653863e8B345702633; T x = T(0xd3CC9d8f3689B83c91b7B59cAB4946B063EB894A);
        uint256 p = Or1(Xp(a).oracle()).getPrice(address(x)); uint256 one = Xp(a).chainIdToMaxSingleReceiveTransactionLimit(102); uint256 day = Xp(a).chainIdToMaxDailyReceiveLimit(102);
        emit log_named_uint("price, 18 decimals", p); emit log_named_uint("per message, USD", one / 1e18); emit log_named_uint("per day, USD", day / 1e18); emit log_named_uint("supply, whole tokens", x.totalSupply() / 1e18);
        uint64 sd = uint64(one * 1e18 / p / 1e10);
        v1k(a, 102, pkt(a, 102, sd), true, x);
        uint256 over = v1k(a, 102, pkt(a, 102, sd + 1000), false, x); require(over == 0, "over the limit minted"); emit log("over the per-message limit: not minted");
        uint256 tot; for (uint256 i; i < 12; i++) { uint256 g = v1k(a, 102, pkt(a, 102, sd), false, x); if (g == 0) break; tot += g; }
        emit log_named_uint("RAW GOT in one day", tot); require(tot > 0, "nothing minted"); emit log_named_uint("supply now, whole tokens", x.totalSupply() / 1e18); }
}
interface Cp { function cap() external view returns (uint256); }
interface Xp { function oracle() external view returns (address); function chainIdToMaxSingleReceiveTransactionLimit(uint16) external view returns (uint256); function chainIdToMaxDailyReceiveLimit(uint16) external view returns (uint256); }
interface Or1 { function getPrice(address) external view returns (uint256); }
