import json,re,collections
F=json.load(open('/tmp/s6053/final.json')); cards={o['id']:o for o in json.load(open('/tmp/s6053/cards.json'))}
P=lambda s:[x.strip() for x in s.split() if x.strip()]
# hand labels from reading each candidate's named setter (source, or the run where there is none)
S1=P('''aliordurablemedium-45ce9f08 apetimismlaunchpadnft-9a5d13f0 deri-a487bf43 riemannnft-5e7655cf lightweightstate-b11d49e8 routerseaport-b0a0ff30
vault-12366-36c54110 vaultimplv1-16d03098 tantinbridge-88bbadef diamond-e93c996c deltafeeds-6dd5bdfd trueprofilelogic-000d2d31''')
S2=P('''guard-61b6b8c7 market-41587349 nftbridgetransfers-3a470598 polcbridgetransfers-0a0b052d relaymanagereth-2e6f7e74 swapboxmultisigdex-3784695e
multisigbridge-843ecfdb withdrawanddepositerc20-35ad4b0b withdrawanddepositerc20-71d86ea3 withdrawanddepositerc20pbc-36a0e44c gldt-084b8b98
blobstreamo-c69f4374 contract-12410315 managedvalidator-908e465d minter-9123077a multisigcontrol-164d322b nebula-bc5a6045 seelebridge-cad5a42d
verifiernetwork-d56e4eab''')
S2W=P('''multisigcoldstd-3394cd27 multisigcoldstd-35c675f5 multisigcoldstd-368ab6b6 multisigissuer-9169942b ownbitmultisigproxy-a7e55efa multisigcold-fe9f7f7b
dominiumowner-91b96315''')
S3=P('anastasisopenedition-7bf21451 bvbbox-2ce8e902 flappiez-2bf83afc ghost-160c404b gratefuldead-a6dad779 registry-cafea2c5')
S4=P('contract-1d5fb204 credentialmanager-8d4a4a0a nitroverifier-fdb04b67 oxideportal-6d5cddb8 deputypausemodule-76fc2f97')
OWN=P('''holderoptimized-8077c429 bitcoinsafeowner-1e30ce1b emissary-6d104cb9 emissary-cdbfa7cb proxy-1c61d49e unicloaksafe-ce29aaa9 multisig-18a02bdb
multisign-83f7f1c6 multisign-860a80bd multisign-97e9d0b0 multisign-b60fa2ad multisign-b723d5ef multisign-c2a26188 multisign-d65556e9''')
PASS=P('''fewoworldpaint-06911466 niftyerc721token-022440f5 niftyerc721token-b57cde6a superminter-00000000 stakemanagerproxy-5e3ef299 bridge-5427fefa''')
UNS=P('''contract-2cb43101 contributorimplementation-b0da10de eternitytetra-0046ad4f futureicons-90423144 polygonl1switchboard-03d51955 keeperregistry2-1-6593c7de
ecdsappsoracle-366d88f0''')
full=lambda p:[k for k in cards if k.startswith(p+'-rotate')]
lab={}
for name,lst in (('S1',S1),('S2',S2),('S2W',S2W),('S3',S3),('S4',S4),('own-wallet',OWN),('pass',PASS),('unsettled',UNS)):
    for p in lst:
        ks=full(p); assert ks,p
        for k in ks: lab[k]=name
out={}
for k,v in F.items():
    t=v[0]
    if k in lab: t=lab[k]
    elif k.startswith('dvn-') and t=='fail-quorum': t='S2'
    elif t in('fail-quorum','fail-signed-setter','signed-setter?'): t='to-read'
    out[k]=(t,v[1])
json.dump(out,open('/tmp/s6053/shapes.json','w'))
c=collections.Counter(v[0] for v in out.values()); print(c)
for t in ('S1','S2','S2W','S3','S4','to-read'):
    ids=sorted(k for k,v in out.items() if v[0]==t)
    print(t,len(ids),'usd',sum(int(cards[k]['v'].get('usd') or 0) for k in ids),[k.split('-rotate')[0] for k in ids][:60])
