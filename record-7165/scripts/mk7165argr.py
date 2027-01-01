import json,subprocess
def cd(sig,*a): return subprocess.check_output(["cast","calldata",sig,*map(str,a)],text=True).strip()
def sg(s): return subprocess.check_output(["cast","sig",s],text=True).strip()
GS,M="0x44da3a8051ba88eab0440db3779cab9d679ae76f","0x9d58779365b067d5d3fcc6e92d237acd06f1e6a1"
W={"proxy-0eef9ff2-guardian-recovery":"0x0eef9ff29a845403dc29ed4501ccffe406a16728","proxy-15cbeb60-guardian-recovery":"0x15cbeb60385208b96a020ec51930aeac87c27ee9",
"proxy-584eaaab-guardian-recovery":"0x584eaaabf2e13f5542b03548021a292b8f5da423","proxy-7307adab-guardian-recovery":"0x7307adab9570df1eea17114f7122d1b33a8dade1",
"proxy-a600c477-guardian-recovery":"0xa600c4778e32cadaadb82c8382443bbc769aef77"}
runs=[]
B=26588000
for card,w in W.items():
    runs.append(dict(id=f"argent-{w[:10]}-guardians",card=card,block=B,to=GS,sig="getGuardians(address)",args=[w],expect="ok"))
    runs.append(dict(id=f"argent-{w[:10]}-locked",card=card,block=B,to=M,sig="isLocked(address)",args=[w],expect="ok"))
w=W["proxy-0eef9ff2-guardian-recovery"]
for s in ["lock(address)","unlock(address)","executeRecovery(address,address)","cancelRecovery(address)","revokeGuardian(address,address)","multiCall(address,(address,uint256,bytes)[])","transferOwnership(address,address)"]:
    runs.append(dict(id=f"argent-reqsig-{s.split('(')[0]}",card="proxy-0eef9ff2-guardian-recovery",block=B,to=M,sig="getRequiredSignatures(address,bytes)",args=[w,sg(s)],expect="ok",note=f"signatures the module requires for {s}"))
json.dump(runs,open('/tmp/s7165/runs/argr.json','w'),indent=0); print(len(runs))
