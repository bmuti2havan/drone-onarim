# FPV içeriğini uygulamanın verisine katar, dosyaları siteye kopyalar
import json,os,re,shutil,glob
import fpv,fpv6
S='/home/claude/drone-onarim/';C='/home/claude/fpv/cik/';C6='/home/claude/v2/cik/'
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
    K6=json.load(open('/home/claude/v2/klip.json'));G6=json.load(open('/home/claude/v2/gorsel.json'))
    for k,a in {**fpv.A,**fpv6.A}.items():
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
    V['C'].update(K['C']);V['OD'].update(K['OD']);V['SV'].update(K['SV']);V['I'].update(G['I']);V['C'].update(K6['C']);V['OD'].update(K6['OD']);V['I'].update(G6['I'])
    V['J']['fpv6']={k:{z:v for z,v in o.items() if v not in('',[])} for k,o in fpv6.J.items()}
    for f in glob.glob(C+'v-z*.mp4')+glob.glob(C6+'v-w*.mp4'):V['VB'][os.path.basename(f)[2:-4]]=os.path.getsize(f)//1000
    V['P']['fpv']=[{**p,'ne':sz(p['ne']),'al':sz(p['al'])} for p in fpv.P];V['T']={**{k:{**v,'f':1} for k,v in {**fpv.T,**fpv6.T}.items()},**V['T']} if not set(V['T'])&set({**fpv.T,**fpv6.T}) else {**V['T'],**{k:{**v,**({} if k in V['T'] else {'f':1})} for k,v in {**fpv.T,**fpv6.T}.items()}};V['P']['fpv6']=[{**p,'ne':sz(p['ne']),'al':sz(p['al'])} for p in fpv6.P]
    V['Q'].update({i:{**q,'n':sz(q['n'])} for i,q in fpv.Q.items()})
    V['R'].update({i:{z:v for z,v in {**r,'ne':sz(r['ne']),'y':[sz(x) for x in r['y']]}.items() if v not in('',[],0)} for i,r in {**fpv.R,**fpv6.R}.items()})
    V['SH'].update(fpv.SH);V['SH'].update(fpv6.SH);w,h=G['I']['h-fpv'][1:3]
    KY=[('fkamera','Kamera','M540 235L755 245 745 440 530 430z',(645,300)),('fkol','Kollar','M240 190L330 235 540 470 480 540 200 210zM1085 190L1130 280 800 560 740 460zM480 720L510 800 175 1080 140 1000zM740 720L820 800 1060 1100 990 1160 710 830z',(370,335)),('fmotor','Motorlar','M163 15a88 88 0 1 0 1 0zM1175 90a88 88 0 1 0 1 0zM85 1010a88 88 0 1 0 1 0zM1080 1112a88 88 0 1 0 1 0z',(1175,178)),('fkart','Kartlar','M500 510L775 510 775 790 490 790z',(610,655)),('fvtx','Görüntü vericisi','M490 850L710 850 690 1120 480 1120z',(590,960)),('fpil','Pil soketi','M490 1140L640 1140 600 1390 465 1385z',(535,1320))]
    V['KV']['fpv']=dict(vb=f'0 0 {w} {h}',w=w,h=h,b=[[a,b,d,list(n)] for a,b,d,n in KY]);V['BO'].update(fpv.BO)
    V['KT']['fpv']=[[f,W,H,ad,ac,st,[list(n) for n in N]] for (f,ad,ac,st,N),(W,H) in zip(fpv.KT,G['K'])]
    V['AC'].update({k:{} for k in ()});V['AK'].update({'olcu':[]})
    KK=[dict(i=i,ad=ad,ilk=il,c=c,o=o,a=0) for i,ad,il,c,o in fpv.KK];gen=[k for k in V['K'] if k['i'] in fpv.KGEN]
    V['SR']=V['SR']+[list(x) for x in fpv.SR]
    lis=lambda L:[[x[0],x[1],x[2],x[3],x[4],x[5],x[7],x[6]] for x in L]
    KL=KK+[k for k in V['K'] if k['i'] in fpv.KGEN];ort=dict(H=fpv.H,G=[list(x) for x in fpv.G],BK=[list(x) for x in fpv.BK],K=KL)
    SES=[[a,l] for a,l in fpv.ISIK if 'ses' in a];ELR=['ELRS alıcının ışığı',[['','','Sabit yanıyor','Kumandaya bağlı','Hazır'],['','','Yavaş yanıp sönüyor','Kumandayı arıyor','Kumandayı açın, eşleşme cümlesine bakın'],['','','Çok hızlı yanıp sönüyor','Wi-Fi ayar kipinde','Ayarı yapıp pili çıkarın, yeniden takın']]]
    V['FP']=dict(fpv=dict(s=fpv.SIRA,l=lis(fpv.L),r=list(fpv.R),g=['fmotor','ffc','fkamera'],b='Sıfırdan 4S analog FPV kurun',a='Parçalardan ilk uçuşa sekiz aşama. Her adımda gösterim, ses ve kontrol var.',m='Beş inçlik, yeni başlayana uygun bir FPV drone için. Aldıkça işaretleyin.',d=dict(ort,B=fpv.B,L={'fpv':[[a,l] for a,l in fpv.ISIK]})),
     fpv6=dict(s=fpv6.SIRA,l=lis(fpv6.L),r=[x for x in fpv.R if x not in('fkanal','fkamtel','fcizgi','ftakla')]+list(fpv6.R),g=['g6motor','gfc','go3'],b='Sıfırdan 6S dijital FPV kurun',a='DJI O3 görüntülü, güçlü bir drone. Gövdeden ilk uçuşa sekiz aşama.',m='Beş inçlik, 6S pilli, DJI O3 görüntülü drone için. Aldıkça işaretleyin.',k=fpv6.KON,d=dict(ort,B=fpv6.B,L={'fpv6':[ELR]+SES})))
    V['SR']+=[list(x) for x in fpv6.SR]
    w,h=G6['I']['h-fpv6'][1:3];KY=[('fkamera','Kamera kafesi','M640 60L870 60 870 440 640 440z',(755,250)),('fkol','Kollar','M250 260L330 210 630 500 630 640 470 560zM1250 230L1170 210 870 480 880 640 1010 560zM250 980L330 1030 630 780 630 640 470 720zM1250 980L1180 1030 880 780 880 640 1030 720z',(370,350)),('fmotor','Motorlar','M150 6a140 140 0 1 0 1 0zM1365 0a135 135 0 1 0 1 0zM150 940a140 140 0 1 0 1 0zM1370 936a138 138 0 1 0 1 0z',(1365,135)),('fkart','Kartlar','M635 470L865 470 865 790 635 790z',(750,625)),('fvtx','Verici ve alıcı','M635 805L865 805 865 960 635 960z',(750,880)),('fpil','Pil soketi','M635 975L865 975 865 1175 635 1175z',(750,1075))]
    V['KV']['fpv6']=dict(vb=f'0 0 {w} {h}',w=w,h=h,b=[[a,b,d,list(n)] for a,b,d,n in KY])
    V['KT']['fpv6']=[[f,W,H,ad,ac,st,[list(n) for n in N]] for (f,ad,ac,st,N),(W,H) in zip(fpv6.KT,G6['K'])]
    pk=lambda m:[{**k,'c':k['c']} for k in m]
    f='/home/claude/app3/ses/nr_fpv.json'
    if os.path.exists(f):
        N=json.load(open(f));b=len(V['NR']['p']);V['NR']=dict(p=V['NR']['p']+N['p'],s={**V['NR']['s'],**{k:[b+v[0],v[1]] for k,v in N['s'].items()}})
    for f in glob.glob(C+'*')+glob.glob(C6+'*'):shutil.copy(f,S)
    return S
def site(h,js):
    a="“Drone Kalibrasyon” ayrı bir Android uygulamasıdır, bu sayfadan kurulmaz.";assert a in js
    js=js.replace(a,'“Drone Kalibrasyon” ayrı bir Android uygulamasıdır. <a href="apk/Drone-Kalibrasyon.apk" download>APK dosyasını indirin.</a>')
    h=h.replace('<title>Drone onarım rehberi, gerçek görseller</title>','<title>Drone onarım ve FPV kurulum rehberi</title>').replace('Tamir matı açılıyor','Çalışma matı açılıyor')
    h=h.replace('<style>','<script src="cihaz.js"></script>\n<style>',1)
    return h,js
