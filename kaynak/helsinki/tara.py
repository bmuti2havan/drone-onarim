import json,subprocess,math,os,hashlib,sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin
B='https://kartta.hel.fi/3d/mesh/Helsinki_2024/';Y=[(60.16955,24.95225),(60.18640,24.97080),(60.14330,24.98420)];os.makedirs('j',exist_ok=True)
KX=111320*math.cos(math.radians(60.166));KY=111400
def al(u):
    f='j/'+hashlib.md5(u.encode()).hexdigest()
    for k in range(5):
        if os.path.exists(f):
            try:return json.load(open(f))
            except Exception:os.remove(f)
        subprocess.run(['curl','-s','-f','--compressed','--max-time','60','-o',f,u])
    raise Exception(u)
def uz(r):
    w,s,e,n=[math.degrees(x) for x in r[:4]];b=1e9
    for la,lo in Y:
        dx=max(w-lo,0,lo-e)*KX;dy=max(s-la,0,la-n)*KY;b=min(b,math.hypot(dx,dy))
    return b
say=[0]
def isle(t,u):
    # düğümü ağaca çevir; dış listeleri aç
    r=t['boundingVolume'].get('region') or t.get('content',{}).get('boundingVolume',{}).get('region');d=uz(r);c=t.get('content') or {};uri=c.get('uri') or c.get('url');o=dict(r=r,g=t['geometricError'],d=d,u=None,c=[]);dis=[]
    if d>2700:
        return None,[]
    if uri and uri.endswith('.json'):dis.append((o,urljoin(u,uri)))
    elif uri:o['u']=urljoin(u,uri)
    for k in t.get('children',[]):
        x,q=isle(k,u)
        if x:o['c'].append(x);dis+=q
    return o,dis
u0=B+'tileset.json';kok,sira=isle(al(u0)['root'],u0);ex=ThreadPoolExecutor(16);tur=0
while sira:
    J=list(ex.map(lambda x:al(x[1]),sira));y=[]
    for (o,u),j in zip(sira,J):
        x,q=isle(j['root'],u)
        if x:o['c'].append(x);y+=q
    tur+=1;print(tur,len(sira),len(y),flush=True);sira=y
json.dump(kok,open('agac.json','w'))
import collections
S=collections.Counter()
def gez(o,der=0):
    if o['u']:
        S['top']+=1
        for R,mn in((250,.4),(350,.4),(350,.8),(450,.8)):
            pass
    for c in o['c']:gez(c)
gez(kok);print(S,os.path.getsize('agac.json')/1e6)
