import json,subprocess
code=subprocess.check_output(["forge","inspect","Batch","deployedBytecode"],cwd="/home/user/workspace/repo/.amp/in/orb-backup/batch7165",text=True).strip()
def cd(sig,*a): return subprocess.check_output(["cast","calldata",sig,*map(str,a)],text=True).strip()
runs=[]
K,KO="0x7548fcd0191a3372c00943e2f8ba21a3218ddeb5","0x7b99bed47a9faba58a431d5456d5edfde012d3a3"
runs.append(dict(id="kyo-same-key",card="kyodepository-7548fcd0-settlement-signer",block=26732540,to=KO,**{"from":KO},sig="run(address[],bytes[])",
  args=[f"[{K},{K},{K},{K}]","["+",".join([cd("settlementSigners(address)",KO),cd("setPaused(bool)","true"),cd("setPaused(bool)","false"),cd("paused()")])+"]"],
  expect="ok",override={KO:{"code":code}},note="the signer's own account: is it a signer, pause, lift the pause, read the flag"))
T,TO="0xedb0c764f813fe4622eadd202af77ca8ab16973c","0x93713d9da791a369b9a2a32630f5dde645e8e625"
runs.append(dict(id="tokengateway-same-key",card="tokengateway-edb0c764-signer-key",block=26700000,to=TO,**{"from":TO},sig="run(address[],bytes[])",
  args=[f"[{T},{T},{T},{T}]","["+",".join([cd("signers(address)",TO),cd("pause()"),cd("unpause()"),cd("paused()")])+"]"],
  expect="ok",override={TO:{"code":code}},note="the owner's own account: is it a signer, pause, lift the pause, read the flag"))
json.dump(runs,open('/tmp/s7165/runs/same.json','w'),indent=0); print(len(runs))
