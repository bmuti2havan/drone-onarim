# Sitedeki dosyaların listesi: özet, boyut, paket, yol. Uygulama bununla indirir ve güncellenir.
import os,sys,json,hashlib,math,time
S='/home/claude/drone-onarim/';sys.setrecursionlimit(9999)
K=json.load(open('/home/claude/hel/secili.json'));KX=111320*math.cos(math.radians(60.166));KY=111400
def ic(o,la,lo,R):
    w,s,e,n=[math.degrees(x) for x in o['r'][:4]];return max((w-lo)*KX,(lo-e)*KX,(s-la)*KY,(la-n)*KY)<R
def yer(la,lo):
    # telefon ve “Hızlı” ayarının halkaları, üst parçalar dahil
    A=set()
    for H in ([(4000,45),(160,1.5),(50,.5),(350,5),(800,12),(1600,20),(2500,20)],[(4000,45),(120,2.5),(40,.8),(300,8),(800,20)]):
        def g(o):
            if 'i' in o:A.add(o['i'])
            c=[k for k in o['c'] if 'i' in k or k['u'] is None]
            if c and len(c)==len(o['c']) and any(ic(o,la,lo,R*1.02) and o['g']>gg*.98 for R,gg in H):
                for k in c:g(k)
        g(K)
    return A
HH={'h1':yer(60.16955,24.95225),'h2':yer(60.18640,24.97080),'h3':yer(60.14330,24.98420)}
def grup(p):
    a=os.path.basename(p)
    if p.startswith('ucus/helsinki/') and a.endswith('.b3dm'):return ','.join(g for g,s in HH.items() if int(a[:-5]) in s) or '-'
    if p.startswith('ucus/degirmen/b'):return 'd'
    if p.startswith('ucus/degirmen/') and a!='gok.webp':return 'dm'
    if a.startswith('v-') and a.endswith('.mp4'):return {'x':'v2','y':'v3','w':'v4','z':'v5'}.get(a[2],'v1')
    return 'c'
L=[]
for d,_,F in os.walk(S):
    r=os.path.relpath(d,S)
    if r.split('/')[0] in('.git','kaynak','apk','fpv'):continue
    for f in F:
        p=os.path.normpath(os.path.join(r,f))
        if p in('README.md','.nojekyll','dosyalar.txt'):continue
        b=open(S+p,'rb').read();L.append((p,hashlib.sha256(b).hexdigest()[:20],len(b),grup(p)))
L.sort();oz=hashlib.sha256(repr(L).encode()).hexdigest();e=S+'dosyalar.txt';sur=int(time.strftime('%Y%m%d%H'))
if os.path.exists(e):
    t=open(e).read().split('\n');eski=[x.split(' ',3) for x in t if x and x[0]!='#' or ' ' in x]
    if [f'{h} {n} {g} {p}' for p,h,n,g in L]==[x for x in t if x and not x.startswith('surum') and x!='#son']:print('değişmedi');sys.exit()
    es=[int(x.split(' ')[1]) for x in t if x.startswith('surum')][0];sur=max(sur,es+1)
open(e,'w').write(f'surum {sur} - #surum\n'+''.join(f'{h} {n} {g} {p}\n' for p,h,n,g in L)+'#son\n')
T={}
for p,h,n,g in L:
    for x in g.split(','):T.setdefault(x,[0,0]);T[x][0]+=1;T[x][1]+=n
print(sur,len(L),{k:(a,round(b/1e6,1)) for k,(a,b) in sorted(T.items())})
