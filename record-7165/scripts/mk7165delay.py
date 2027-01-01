import json
B=26738500
rows=[("gnosissafe-9284205b","0xa1eb95d7f36b20b3965c3ccd524dd0e6de05269a","0xbdf6f43ee3adfa4b7bb21d940a6455f7ddb59cca","0x9284205bb73efd293e310b12a37788114a7724a9",2419200),
("safe-c367f7e8","0x686713194286381d586b0c66aa55a638065a45d4","0xcab0abba8db20c209f8b4d9c3e6cdfa07073a369","0xc367f7e88a5684a7712c29282fb41765281df68f",259200),
("gnosissafe-3a583b2f","0x1efa8c5c18799f13f19a9628b2ac01ffb3c3d12d","0x108e438029c34bcb245238fb16ef7f591baba89a","0x3a583b2f552c8eb81e6fc1baa04362930e716232",4838400),
("gnosissafe-506109c8","0xde034cad2f21be4bac3cd9000c94ea1a312184db","0x9e8449a4a9d14a98f2e1507d104216086962928b","0x506109c8c43b1838a466f37dc3f57019fa0537ca",4838400),
("safe-03d49699","0xe1828e83b0910b1bb9662e7d07a1081f47712ca6","0x18133ccd5f5b090d775668fa05b2996c180da7c6","0x03d4969997a6f6cf8b8695c33087aa175a8463d6",4838400),
("safe-8d3b0d58","0x615822a3f89959b7291974650a318987a6328032","0x09085809fb3e4b58a83a187adfd91a2eff3fa41d","0x8d3b0d586b0bc51d94dabc5ac47973444d727413",2419200),
("safe-94b4f73c","0x3d5d734f5cc2d516b87c6be69698c4812163bd26","0x7da740d237575470b19284ec013fb5ea1f680f00","0x94b4f73c243dd07de627ad22c279cb6cad1f722b",172800),
("safe-b3897eb4","0xf4b08651a1e66307e71dccfc7bbd8e535c09c038","0x42be00ea202f3e7e8176e298f021e57d0a2f80b2","0xb3897eb4c1d10db64c4bf67192dfec3eca9828e0",4838400)]
runs=[]
for card,d,q,safe,cd in rows:
    k=card.split('-')[1]
    for fn,args in (("setTxNonce(uint256)",[1]),("setTxCooldown(uint256)",[0]),("transferOwnership(address)",[q]),("setTxExpiration(uint256)",[60])):
        runs.append(dict(id=f"{k}-q-{fn.split('(')[0]}",card=card,block=B,to=d,**{"from":q},sig=fn,args=args,expect="revert",note="the queuing key tries to stop the owners' skip"))
    runs.append(dict(id=f"{k}-owner-cooldown",card=card,block=B,to=d,**{"from":safe},sig="setTxCooldown(uint256)",args=[cd],expect="ok",note="the Safe passes the same owner check"))
json.dump(runs,open('/tmp/s7165/runs/delay.json','w'),indent=0); print(len(runs))
