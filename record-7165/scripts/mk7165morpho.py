import json,subprocess
B=26738500
code=subprocess.check_output(["forge","inspect","Batch","deployedBytecode"],cwd="/home/user/workspace/repo/.amp/in/orb-backup/batch7165",text=True).strip()
def cd(sig,*a): return subprocess.check_output(["cast","calldata",sig,*map(str,a)],text=True).strip()
X="0x7165716571657165716571657165716571657165"
sets={"gnosissafe-c684c658":("0xc684c6587712e5e7bdf9fd64415f23bd2b05faec",["0x31a5684983eee865d943a696aac155363ba024f9","0x2371e134e3455e0593363cbf89d3b6cf53740618","0xdd0f28e19c1780eb6396170735d45153d261490d","0x79fd640000f8563a866322483524a4b48f1ed702","0xa8875aaebc4f830524e35d57f9772ffacbdd6c45","0x8eb67a509616cd6a7c1b3c8c21d48ff57df3d458","0xc54b4e08c1dcc199fdd35c6b5ab589ffd3428a8d","0x500331c9ff24d9d11aee6b07734aa72343ea74a5","0x8cb3649114051ca5119141a34c200d65dc0faa73"]),
"safe-0a0e559b":("0x0a0e559bc3b0950a7e448f0d4894db195b9cf8dd",["0xbeef047a543e45807105e51a8bbefcc5950fcfba","0xbeef01735c132ada46aa9aa4c54623caa92a64cb","0xa0804346780b4c2e3be118ac957d1db82f9d7484","0xbeefff209270748ddd194831b3fa287a5386f5bc","0xbeefb9f61cc44895d8aec381373555a64191a9c4","0xbeef050ecd6a16c4e7bffbb52ebba7846c4b8cd4"])}
runs=[]
for card,(safe,vaults) in sets.items():
    for v in vaults:
        to=[v]*7; data=[cd("owner()"),cd("guardian()"),cd("submitGuardian(address)",X),cd("guardian()"),cd("pendingGuardian()"),cd("submitTimelock(uint256)",86400),cd("timelock()")]
        runs.append(dict(id=f"morpho-{v[:10]}",card=card,block=B,to=safe,**{"from":safe},sig="run(address[],bytes[])",args=["["+",".join(to)+"]","["+",".join(data)+"]"],expect="ok",
            override={safe:{"code":code}},note="as the owner Safe: owner, guardian, submitGuardian(test), guardian, pendingGuardian, submitTimelock(1 day), timelock"))
json.dump(runs,open('/tmp/s7165/runs/morpho.json','w'),indent=0); print(len(runs))
