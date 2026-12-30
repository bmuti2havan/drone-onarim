# FPV içeriğini uygulamanın verisine katar, dosyaları siteye kopyalar
import json,os,re,shutil,glob
import fpv
S='/home/claude/drone-onarim/';C='/home/claude/fpv/cik/'
def ekle(V,isaret0,hareket):
    n0=len(V['S']);SZ=sorted([(n0+i,re.compile(r)) for i,(a,r,t) in enumerate(fpv.SZ)],key=lambda x:-len(fpv.SZ[x[0]-n0][0]));V['S']+=[[a,t] for a,r,t in fpv.SZ]
    ESK=re.compile(r'^(ESC kartı|Lehim pastası|Bakır örgü|Kısa devre|Kalibrasyon)$')
    def isaret(t,g):
        if not t:return t
        for i,r in SZ:
            if i in g:continue
            for m in r.finditer(t):
                b=t[:m.start()]
                if b.count('{')>b.count('}'):continue
                t=t[:m.start()]+'{%d|%s}'%(i,m[0])+t[m.end():];g.add(i);break
        return t
    sz=lambda t:isaret(t,set())
    K=json.load(open('/home/claude/fpv/klip.json'));G=json.load(open('/home/claude/fpv/gorsel.json'))
    for k,a in fpv.A.items():
        g=set();y=[]
        for s in a['y']:
            m=re.match(r'(\d+)\|(.*)',s,re.S);h='lehim' if re.search('lehimle|lehimi (ver|erit)',(m[2] if m else s)) else ''
            y.append(([int(m[1]),isaret(m[2],g)] if m else [-1,isaret(s,g)])+([h] if h else []))
        o=dict(t=a['t'],e=a['e'],dk=a['dk'],v=0,y=y,ok=isaret(a['ok'],g),no=[isaret(n,g) for n in a['no']])
        if a['w']:o['w']=isaret(a['w'],g)
        if a['i']:o['i']=isaret(a['i'],g)
        if a['mola']:o['mola']=1
        if a['im']:o['im']=a['im']
        V['A'][k]=o
    V['J']['fpv']={k:{z:v for z,v in o.items() if v not in('',[])} for k,o in fpv.J.items()}
    V['C'].update(K['C']);V['OD'].update(K['OD']);V['SV'].update(K['SV']);V['I'].update(G['I'])
    for f in glob.glob(C+'v-z*.mp4'):V['VB'][os.path.basename(f)[2:-4]]=os.path.getsize(f)//1000
    V['P']['fpv']=[{**p,'ne':sz(p['ne']),'al':sz(p['al'])} for p in fpv.P];V['T']={**V['T'],**fpv.T}
    V['Q'].update({i:{**q,'n':sz(q['n'])} for i,q in fpv.Q.items()})
    V['R'].update({i:{z:v for z,v in {**r,'ne':sz(r['ne']),'y':[sz(x) for x in r['y']]}.items() if v not in('',[],0)} for i,r in fpv.R.items()})
    V['SH'].update(fpv.SH);w,h=G['I']['h-fpv'][1:3]
    KY=[('fkamera','Kamera','M540 235L755 245 745 440 530 430z',(645,300)),('fkol','Kollar','M240 190L330 235 540 470 480 540 200 210zM1085 190L1130 280 800 560 740 460zM480 720L510 800 175 1080 140 1000zM740 720L820 800 1060 1100 990 1160 710 830z',(370,335)),('fmotor','Motorlar','M163 15a88 88 0 1 0 1 0zM1175 90a88 88 0 1 0 1 0zM85 1010a88 88 0 1 0 1 0zM1080 1112a88 88 0 1 0 1 0z',(1175,178)),('fkart','Kartlar','M500 510L775 510 775 790 490 790z',(610,655)),('fvtx','Görüntü vericisi','M490 850L710 850 690 1120 480 1120z',(590,960)),('fpil','Pil soketi','M490 1140L640 1140 600 1390 465 1385z',(535,1320))]
    V['KV']['fpv']=dict(vb=f'0 0 {w} {h}',w=w,h=h,b=[[a,b,d,list(n)] for a,b,d,n in KY]);V['BO'].update(fpv.BO)
    V['KT']['fpv']=[[f,W,H,ad,ac,st,[list(n) for n in N]] for (f,ad,ac,st,N),(W,H) in zip(fpv.KT,G['K'])]
    V['AC'].update({k:{} for k in ()});V['AK'].update({'olcu':[]})
    KK=[dict(i=i,ad=ad,ilk=il,c=c,o=o,a=0) for i,ad,il,c,o in fpv.KK];gen=[k for k in V['K'] if k['i'] in fpv.KGEN]
    V['SR']=V['SR']+[list(x) for x in fpv.SR]
    V['FP']=dict(s=fpv.SIRA,l=[list(x[:1])+list(x[1:3])+[x[3],x[4],x[5],x[7],x[6]] for x in fpv.L],r=list(fpv.R),d=dict(B=fpv.B,H=fpv.H,L={'fpv':[[a,l] for a,l in fpv.ISIK]},G=[list(x) for x in fpv.G],BK=[list(x) for x in fpv.BK],K=KK+[{**k,'c':k['c']} for k in V['K'] if k['i'] in fpv.KGEN]+[]))
    f='/home/claude/app3/ses/nr_fpv.json'
    if os.path.exists(f):
        N=json.load(open(f));b=len(V['NR']['p']);V['NR']=dict(p=V['NR']['p']+N['p'],s={**V['NR']['s'],**{k:[b+v[0],v[1]] for k,v in N['s'].items()}})
    for f in glob.glob(C+'*'):shutil.copy(f,S)
    return S
def site(h,js):
    a="“Drone Kalibrasyon” ayrı bir Android uygulamasıdır, bu sayfadan kurulmaz.";assert a in js
    js=js.replace(a,'“Drone Kalibrasyon” ayrı bir Android uygulamasıdır. <a href="apk/Drone-Kalibrasyon.apk" download>APK dosyasını indirin.</a>')
    h=h.replace('<title>Drone onarım rehberi, gerçek görseller</title>','<title>Drone onarım ve FPV kurulum rehberi</title>').replace('Tamir matı açılıyor','Çalışma matı açılıyor')
    return h,js
