import json,subprocess
def k(s): return subprocess.check_output(["cast","keccak",s],text=True).strip()
ops=["SET_SECURITY_COUNCIL","SET_COMMITTEE_THRESHOLD","KEY_ROTATION","ADD_OPERATOR","REMOVE_OPERATOR","ROTATE_OPERATOR"]
runs=[]
for card,mgr,blk in (("contract-5108fcbd","0x5108fcbdd62b56d6b383ed9145b9594c0539d23e",26590000),("measurementprofileregistry-c25556d1","0x8d4a4a0a1046fd6689cf92e344ad679b96fd2f95",26590000),("contract-4a4fe24f","0x4a4fe24fa148a78d534edb4332c6e88f8ec9ab20",26700000)):
    for o in ops:
        runs.append(dict(id=f"tplus-{mgr[:8]}-{o}",card=card,block=blk,to=mgr,sig="delayBounds(bytes32)",args=[k("CredentialManager."+o)],expect="ok",note=f"delay bounds of {o}"))
    runs.append(dict(id=f"tplus-{mgr[:8]}-council",card=card,block=blk,to=mgr,sig="getSecurityCouncil()",expect="ok",note="council members and threshold"))
    runs.append(dict(id=f"tplus-{mgr[:8]}-committee",card=card,block=blk,to=mgr,sig="getCommitteeConfig()",expect="ok",note="committee"))
for m in ["0x569f75fd60920867f27b6a61d77f3dd83ea1babe","0x5a036ff893f9937623a36aa9cd902af4625fe83a","0x6d6481b2aabccf07f8e4419379ce260499a31b40","0x3f87820e0edfe03902ea87574fd4c613037604e3"]:
    runs.append(dict(id=f"tplus-riskmember-op-{m[:8]}",card="registry-bf2326fa",block=26590000,to="0x8d4a4a0a1046fd6689cf92e344ad679b96fd2f95",sig="isOperator(address)",args=[m],expect="ok",note="is a risk council member an operator of the credential manager"))
json.dump(runs,open('/tmp/s7165/runs/tplus.json','w'),indent=0); print(len(runs))
