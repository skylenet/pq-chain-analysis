import json
CANC="0xfd643c72710c63c0180259aba6b2d05451e3591a24e58b62239378085726f783"
PAUSER="0x65d7a28e3265b37a6474929f336521b332c1681b933f6cb9f3376673440d862a"
UNPAUSER="0x427da25fe773164f88948d3e215c94b6554e2ed5e5f203a821c9f2f6131cf75a"
R=[]
def rv(card,blk,T,P,C,tag):
    R.append(dict(id=f"c9-{tag}-revoke",card=card,block=blk,to=T,**{"from":P},sig="revokeRole(bytes32,address)",args=[CANC,C],expect="revert",note="the ordering Safe tries to take the other canceller's role away at once"))
    R.append(dict(id=f"c9-{tag}-still",card=card,block=blk,to=T,sig="hasRole(bytes32,address)",args=[CANC,C],expect="ok",note="the other canceller holds the role"))
    R.append(dict(id=f"c9-{tag}-admin",card=card,block=blk,to=T,sig="getRoleAdmin(bytes32)",args=[CANC],expect="ok",note="who administers the canceller role"))
for c in ("cometwithextendedassetlist-3afdc9bc","cometwithextendedassetlist-a17581a9","cometwithextendedassetlist-c3d688b6"):
    rv(c+"-oracle-committee-price",26738500,"0xefed08b791423c7d7937507cf840e86a7ddc11c1","0x8baccca3e83843555867b3865d7689d099406567","0xbbf3f1421d886e9b2c5d716b5192ac998af2012c",c.split('-')[1])
rv("etherfioftadapterupgradeable-cd2eb13d-dvn-escrow",26588000,"0x9f26d4c958fd811a1f59b01b86be7dffc9d20761","0xcdd57d11476c22d265722f68390b036f3da48c21","0x055a8b2b65d0ab4e0c17a0168d032464b7e97bdf","cd2e-second")
rv("etherfioftadapterupgradeable-cd2eb13d-dvn-escrow",26588000,"0xcd425f44758a08baab3c4908f3e3de5776e45d7a","0x2aca71020de61bb532008049e1bd41e451ae8adc","0x055a8b2b65d0ab4e0c17a0168d032464b7e97bdf","cd2e-third")
rv("liquiditypool-308861a4-validator-approval-key",26740000,"0x9f26d4c958fd811a1f59b01b86be7dffc9d20761","0xcdd57d11476c22d265722f68390b036f3da48c21","0x055a8b2b65d0ab4e0c17a0168d032464b7e97bdf","3088")
for c,tag in (("burnwithfromminttokenpool-37cad86f-ccip-commit-signers","37ca"),("burnwithfromminttokenpool-f00b3b06-ccip-commit-signers","f00b"),("lockreleasetokenpool-dbe041df-ccip-commit-signers","dbe0")):
    R.append(dict(id=f"c9-{tag}-cancellers",card=c,block=26700000,to="0x69ddea332723cf5407151aaf68b9b076557fca93",sig="getRoleMemberCount(bytes32)",args=[CANC],expect="any",note="how many accounts may cancel (enumerable timelocks only)"))
M="0x29ab878aed032e2e2c86ff4a9a9b05e3276cf1f8"
for a in ("0xc62ce6fdff7b1374971a5f6f04f4aabc464e1447","0x0ec6a4ed8bea13f939a9cb7bbe1871cee2b12046"):
    for sig,args in (("unpauseAll()",[]),("grantRole(bytes32,address)",[UNPAUSER,a]),("revokeRole(bytes32,address)",[PAUSER,"0x96fa4e22a56c4a7dbcb09eaacd0f2becd80e24ae"]),("revokeRole(bytes32,address)",[PAUSER,"0x432abccb04ddd86db9aa91fa3e03fb566270c9ff"])):
        R.append(dict(id=f"c9-e3cb-{a[:8]}-{sig.split('(')[0]}-{str(args[-1])[:8] if args else ''}",card="staking-e3cbd06d-validator-keys",block=26740000,to=M,**{"from":a},sig=sig,args=args,expect="revert",note="a forged service key tries to lift or take away the pause"))
    for role in (PAUSER,UNPAUSER):
        R.append(dict(id=f"c9-e3cb-{a[:8]}-has-{role[:8]}",card="staking-e3cbd06d-validator-keys",block=26740000,to=M,sig="hasRole(bytes32,address)",args=[role,a],expect="ok",note="does a forged service key hold a pause role"))
json.dump(R,open('/tmp/s7165/runs/c9.json','w'),indent=0); print(len(R))
