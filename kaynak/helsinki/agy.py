import json,sys,os
sys.setrecursionlimit(10000);K=json.load(open('secili.json'));f2=lambda d:max(.3,.008*max(0,d-150));say=[0,0]
def dn(o,uz,yerel):
    v=yerel or uz
    j={'boundingVolume':{'region':[round(x,10) for x in o['r'][:4]]+[round(x,1) for x in o['r'][4:]]},'geometricError':round(o['g'],3),'refine':'REPLACE'}
    if o['u']:
        if 'i' in o:j['content']={'uri':f"{o['i']}.b3dm"};say[0]+=1
        else:j['content']={'uri':o['u']};say[1]+=1
    c=[]
    for k in o['c']:
        ic='i' in k or (k['u'] is None and secli(k))
        if ic or (uz and o['g']>f2(o['d']) and o['d']<1500):c.append(dn(k,uz,ic))
    # yerine geçen çocukların tamamı yoksa hiçbirini alma
    if o['u'] and len(c)<len(o['c']):c=[]
    if c:j['children']=c
    return j
def secli(o):return 'i' in o or any(secli(c) for c in o['c'])
for ad,uz in(('yakin',0),('genis',1)):
    say[:]=[0,0];r=dn(K,uz,True);json.dump({'asset':{'version':'1.0'},'geometricError':K['g'],'root':r},open(f'{ad}.json','w'),separators=(',',':'));print(ad,say,os.path.getsize(ad+'.json')/1e6)
