import json, urllib.request, sys, time
M = json.load(open('/tmp/lzm.json'))
EID = {}
for k, v in M.items():
    for d in v.get('deployments') or []:
        if str(d.get('version')) == '2' and d.get('eid'):
            EID[int(d['eid'])] = (v.get('chainDetails', {}).get('chainName') or k, k, [r['url'] for r in v.get('rpcs') or [] if r.get('url')])
TOPIC = "0x238399d427b947898edb290f5ff0f9109849b1c3ba196a42e35f00c50a54b98b"
ids = "deadtoken-f0197f10 contract-7488b23f opportunityovault-4c921bf9 whypeoft-d83e3d56 brs-00000062 confluxoft-c1697720 contract-8a47e412 cybrooft-d58826d2 earnausdoft-a6916b65 gametokensecurev2-2a7f6a31 modeoft-084382d1 myoft-01b603be myoft-020940df myoft-1e44f98c nestvaultoft-f991a58e pelloftadapter-8c08b6c2 pumperoft-d86800d5 twinbridgeadapter-5eaa8760 xdcoft-11a72d2a xpintoken-139a3222".split()
import yaml
out = {}
for cid in ids:
    h = yaml.safe_load(open(f"triage/{cid}-dvn-mint.md").read().split("\n---\n")[0])
    a = h['contract']['address']
    url = f"https://api.routescan.io/v2/network/mainnet/evm/1/etherscan/api?module=logs&action=getLogs&address={a}&topic0={TOPIC}&fromBlock=0&toBlock=latest&page=1&offset=200"
    try:
        d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read())
    except Exception as e:
        print(cid, "ERR", e); continue
    rows = d.get('result') if isinstance(d.get('result'), list) else []
    peers = {}
    for r in rows:
        data = r['data'][2:]
        eid = int(data[0:64], 16); p = '0x' + data[64:128]
        peers[eid] = p  # last wins
    out[cid] = {str(k): v for k, v in peers.items()}
    print(cid, a, len(peers))
    for eid, p in sorted(peers.items()):
        name, key, rpcs = EID.get(eid, ('?', '?', []))
        addr = '0x' + p[-40:] if p[:24] == '0'*24 else p
        print(f"   {eid} {name} ({key}) {addr}")
    time.sleep(0.3)
json.dump(out, open('/tmp/peers.json', 'w'), indent=1)
