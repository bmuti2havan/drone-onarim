# İçerik + arayüz -> /home/claude/app4/index.html, veri.json
import sys,json,re,os,shutil,glob,importlib.util,subprocess
sys.path[:0]=['/home/claude/app3/data','/home/claude/app3']
import adim_mini,adim_mavic,adim_neo,ek_adim,isler,ariza,hata,isik,aksilik,alet,sozluk,dusme,bilgi,parca,ek_is,hareket,soket,aci,emin,odak,kat
FPV=os.environ.get('FPV')=='1';O='/home/claude/app4/'  # FPV=1: GitHub sitesi (FPV bölümü dahil) /home/claude/drone-onarim'e yazılır
old=json.load(open('/home/claude/app3/data/old.json'));CP,RP=old['CP'],old['RP']
A={**adim_mini.A,**adim_mavic.A,**adim_neo.A,**ek_adim.A}
SZ=[(i,re.compile(r)) for i,(a,r,t) in enumerate(sozluk.S)];SZ.sort(key=lambda x:-len(sozluk.S[x[0]][0]))
def isaret(t,g):
    if not t:return t
    for i,r in SZ:
        if i in g:continue
        for m in r.finditer(t):
            b=t[:m.start()]
            if b.count('{')>b.count('}'):continue
            t=t[:m.start()]+'{%d|%s}'%(i,m[0])+t[m.end():];g.add(i);break
    return t
SPF={}
for n,pf in(('SP',''),('SPX','x'),('SPN','y')):
    for b,X in old[n].items():
        for i,x in enumerate(X):
            SPF[pf+{'sokum':'s','montaj':'m','kol':'k','test':'t','pervane':'p','kurulum':'u'}[b]+f'{i+1:02}']=[z for z in x if z in RP and z!='aletler']
for k,n in(('s01','batarya'),('ys01','z-Nyuva'),('s04','z-soket')):SPF[k].remove(n);SPF[k].insert(0,n)
SPF.update({'m07u':['ustkapak','z-anten'],'m06k':['z-soket','kablo'],'g01':['gkamera','gkol1','gkol2','gkol3','gmotor','gstator','gsogutucu','kablo','yrubber'],'s02':['z-guc'],'xs02':['z-Mderin','Mgovde']})
for k_ in('ys08','ym05'):SPF.setdefault(k_,[]).append('z-Nescarka')
for k in('p02','p03','p04','xp03','t06','xt07','yt06','xt04','t04','xt03'):SPF.pop(k,None)
Q={}
for k,a in A.items():
    g=set();w=isaret(a['w'],g);y=[]
    for s in a['y']:
        m=re.match(r'(\d+)\|(.*)',s,re.S);h=hareket.bul(k,len(y),m[2] if m else s);y.append(([int(m[1]),isaret(m[2],g)] if m else [-1,isaret(s,g)])+([h] if h else []))
    o=dict(t=a['t'],e=a['e'],dk=a['dk'],v=a['v'],y=y,ok=isaret(a['ok'],g),no=[isaret(n,g) for n in a['no']])
    if w:o['w']=w
    if SPF.get(k):o['im']=SPF[k]
    if a['i']:o['i']=isaret(a['i'],g)
    for z in('mola',):
        if a[z]:o[z]=1
    if a['p']:o['p']=[[p.split(':')[0],int(p.split(':')[1]) if ':' in p else 0] for p in a['p']]
    for z in('kl','ar','gr','bag'):
        if a.get(z):o[z]=a[z]
    Q[k]=o
def sz(t):return isaret(t,set())
J={m:{k:{**{z:v for z,v in o.items() if v not in('',[])},'nz':ek_is.NZ[m].get(k,'')} for k,o in L.items()} for m,L in isler.J.items()}
R={}
for i,r in ariza.R.items():
    g=set();R[i]={z:v for z,v in dict(ad=r['ad'],ne=isaret(r['ne'],g),y=[isaret(x,g) for x in r['y']],z=r['z'],is_=r['is_'],sv=r['sv'],d=r['d'],u=r['u']).items() if v not in('',[],0)}
QQ={i:{**q,'n':sz(q['n']),'h':emin.H[i]} for i,q in ariza.Q.items()}
K=[{**k,'c':[sz(c) for c in k['c']]} for k in aksilik.K]
P={m:[{**p,'ne':sz(p['ne']),'al':sz(p['al'])} for p in L] for m,L in parca.P.items()}
bo=json.load(open('/home/claude/app3/gor/boyut.json'));I={}
for n,(f,w,h) in bo.items():
    r=RP.get(n);I[n]=[f,w,h,(r[0] if r else {'h-mini':'Mini 5 Pro, parçalarına ayrılmış','h-mavic':'Mavic 3, parçalarına ayrılmış','h-neo':'Neo 2 ve anakartı','z-Nescarka':'ESC kartı, harfler kablo rengini söyler'}.get(n,'')),0 if n.startswith('z-') else 1]
YAD={'ykolos':'Ön sol kol','ykolon':'Ön sağ kol','ykolasol':'Arka sol kol','ykolas':'Arka sağ kol','ymentese':'Ön kol menteşesi','yroll':'Gimbal roll kolu','yrollmotor':'Gimbal roll motoru','yptz':'Gimbal sinyal kablosu','yklips':'Gimbal klipsi','yrubber':'Gimbal lastiği','ysunger':'Gimbal süngeri','ykoruyucu':'Gimbal koruyucusu','yanakart':'Anakart','yesc':'ESC kartı','yflex':'ESC kablosu','yimu':'IMU','yhoparlor':'Hoparlör','ysogutucu':'Soğutucu','yustkapak':'Üst kapak','yaltkasa':'Alt kapak','ykasa':'Orta gövde','ypervane':'Pervane takımı','ybatplus':'Batarya Plus','yhub':'Şarj istasyonu'}
Y={}
for y in old['YP']:
    r=RP.get(y[0]);Y[y[0]]=[(r[0] if r else YAD.get(y[0],y[0])),y[1],y[2]]
# kaynak videodaki saniyeler
def mod(p):
    s=importlib.util.spec_from_file_location('d'+str(abs(hash(p))),p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m.SEG
sec=lambda t:(lambda m,s:int(m)*60+float(s))(*t.split(':')) if isinstance(t,str) else t
YT={'mini':'GEct7l3StX8','kv':'EBtGNKQbq9A','mv':'aabp8euq3oE','v5':'AfDm5nnfpvc','nv':'LUCMukPBjKM','n2':'RnAd5P9i1sQ'};SV={}
for f in('segs','segx'):
    for k,L in json.load(open(f'/home/claude/vid/{f}.json')).items():SV[k]=[YT['mini'],[int(sec(c[0])) for c in L]]
for d in('mv','nv','n2','kv','v5'):
    for k,L in mod(f'/home/claude/{d}/data.py').items():SV[k]=[YT[d],[int(sec(c[0])) for c in L]]
VB={os.path.basename(f)[2:-4]:os.path.getsize(f)//1000 for f in glob.glob('/home/claude/app2/v-*.mp4')}
X={'p01':'s01','xp01':'xs01','yp01':'ys01'}
ALTY=[('Lehim sıvısı kullanın','Lehim pastası kullanın'),('lehim ve flux alın','lehim ve lehim pastası alın'),('flux sürün','lehim pastası sürün'),('Dronu ','Drone’u '),('T5 ile sökün','T5 uçla sökün')]
def alty(x):
    for a,b in ALTY:x=x.replace(a,b)
    return x
C={}
for k,L in CP.items():
    s=SV.get(k);C[k]=[[t,alty(x)] for t,x in L]
    if s and len(s[1])!=len(L):print('kaynak sayısı farklı',k,len(s[1]),len(L))
SV={k:v for k,v in SV.items() if k in C}
print('kaynağı olmayan klip',[k for k in C if k not in SV])
nr=json.load(open('/home/claude/app3/ses/nr.json')) if os.path.exists('/home/claude/app3/ses/nr.json') else {}
def orta(d):
    E=[]
    for s in d.split('M'):
        n=list(map(float,re.findall(r'-?\d+\.?\d*',s)))
        if len(n)<6:continue
        X,Y=n[0::2],n[1::2];a=cx=cy=0
        for i in range(len(X)):
            j=(i+1)%len(X);c=X[i]*Y[j]-X[j]*Y[i];a+=c;cx+=(X[i]+X[j])*c;cy+=(Y[i]+Y[j])*c
        if a:E.append((abs(a/2),cx/(3*a),cy/(3*a)))
    return E
NOK={('mini','kol'):1,('mini','pervane'):0,('mavic','kol'):1,('mavic','pervane'):0}
def nokta_(m,b,d):
    E=orta(d);e=E[NOK[(m,b)]] if (m,b) in NOK else max(E);return [round(e[1]),round(e[2])]
KV={m:dict(vb=v[0],w=v[3],h=v[2],b=[[r[0],r[1],r[2],nokta_(m,r[0],r[2])] for r in v[4]]) for m,v in old['KV'].items()}
V=dict(A=Q,J=J,B=ariza.B,Q=QQ,R=R,IS=ariza.IS,H=hata.H,L=isik.L,K=K,T=alet.T,S=[[a,t] for a,r,t in sozluk.S],D=[list(d[:5]) for d in dusme.D],G=bilgi.G,BK=bilgi.B,SR=bilgi.S,P=P,C=C,SV=SV,X=X,I=I,Y=Y,KV=KV,VB=VB,BO=ek_is.BO,AK=ek_is.AK,E={i:{**hareket.E[i],'v':{m:list(v) for m,v in hareket.E[i]['v'].items()}} for i in hareket.SIRA},SH=soket.SH,AC=aci.kur(Q,X,C),OD=odak.kur(C),KT=kat.kur(I,Q,P,O),NR=nr)
if FPV:
    import fpv_ekle;O=fpv_ekle.ekle(V,isaret,hareket)
s=json.dumps(V,ensure_ascii=False,separators=(',',':'));open(O+'veri.json','w',encoding='utf8').write(s)
F='/home/claude/app3/fonts/'
for a,b in(('x-fontsource-variable-atkinson-hyperlegible-next-5.3.1/package/files/atkinson-hyperlegible-next-latin-wght-normal','yazi-a'),('x-fontsource-variable-atkinson-hyperlegible-next-5.3.1/package/files/atkinson-hyperlegible-next-latin-ext-wght-normal','yazi-ax'),('x-fontsource-variable-sofia-sans-condensed-5.3.1/package/files/sofia-sans-condensed-latin-wght-normal','yazi-s'),('x-fontsource-variable-sofia-sans-condensed-5.3.1/package/files/sofia-sans-condensed-latin-ext-wght-normal','yazi-sx')):shutil.copy(F+a+'.woff2',O+b+'.woff2')
for f in ([] if FPV else glob.glob('/home/claude/app2/d-*')):
    if not os.path.exists(O+os.path.basename(f)):shutil.copy(f,O)
for f in ([] if FPV else glob.glob('/home/claude/app2/v-*.mp4')):
    if not os.path.exists(O+os.path.basename(f)):os.link(f,O+os.path.basename(f))
js='\n'.join(open(f,encoding='utf8').read() for f in sorted(glob.glob('/home/claude/app3/src/*.js')));css=open('/home/claude/app3/src/style.css',encoding='utf8').read();h=open('/home/claude/app3/src/sayfa.html',encoding='utf8').read()
js='const FPV_VAR='+('true' if FPV else 'false')+';\n'+js
if FPV:h,js=fpv_ekle.site(h,js)
h=h.replace('/*CSS*/',css).replace('/*JS*/',js);open(O+'index.html','w',encoding='utf8').write(h);open('/tmp/app4.js','w',encoding='utf8').write(js)
t=sum(os.path.getsize(O+f) for f in os.listdir(O) if os.path.isfile(O+f));print('veri',len(s)//1024,'KB, sayfa',len(h)//1024,'KB, dosya',len(os.listdir(O)),'toplam',round(t/1e6,1),'MB (sınır 268,4)')
