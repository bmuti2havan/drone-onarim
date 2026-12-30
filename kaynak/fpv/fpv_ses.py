# FPV sesleri: cümleleri üretir (uret) ya da paketler (paket)
import sys,os,re,json,subprocess
sys.path[:0]=['/home/claude/app3/data','/home/claude/app3','/home/claude/app3/ses']
os.chdir('/home/claude/app3/ses')
import okunus
okunus.SUB[:0]=[(r'\bmm\b','milimetrelik'),(r'\bO3’ü','O üçü'),(r'\bO3’ün','O üçün'),(r'\bO3’e','O üçe'),(r'\bO3’teki','O üçteki'),(r'\bO3\b','O üç'),(r'DShot’ı','di şatı'),(r'DShot300','di şat üç yüz'),(r'DShot','di şat'),(r'\bRPM\b','er pi em'),(r'\b6S’e','altı se’ye'),(r'\b6S\b','altı se'),(r'\bSBUS\b','es bas'),(r'\b4\.5V’a','dört buçuk volta'),(r'\b4\.5V\b','dört buçuk volt'),(r'\b10V\b','on volt'),(r'\bVBAT\b','vi bat'),(r'“Binding Phrase”','baynding freyz'),(r'10\.0\.0\.1','on nokta sıfır nokta sıfır nokta bir'),(r'ExpressLRS RX','ekspres el er es er iks'),(r'ExpressLRS','ekspres el er es'),(r'expresslrs','ekspres el er es'),(r'“OSD for DJI O3”','o es di for di ci ay o üç'),(r'“HD Freestyle”ı','eyç di firistaylı'),(r'“Serial”','siryıl'),(r'\bSerial\b','siryıl'),(r'“Motor direction is reversed”','motor direkşın iz rivörst'),(r'“Bidirectional DShot”ı','baydayrekşınıl di şatı'),(r'PID Tuning','pi ay di tyuning'),(r'FLIP OVER AFTER CRASH','flip ovır aftır kreş'),(r'FLIP OVER','flip ovır'),(r'“Activate”','aktiveyt'),(r'DJI Assistant 2','di ci ay asistan iki'),(r'“Consumer Drones Series”','konsümır drons siriz'),(r'Goggles 3','gogıls üç'),(r'Goggles 2','gogıls iki'),(r'FPV Goggles V2','ef pi vi gogıls vi iki'),(r'Integra','integra'),(r'USB-C','u es be ce'),(r'Wi-Fi','vay fay'),(r'7,4 ile 26,4 volt','yedi buçuk ile yirmi altı volt'),(r'7,4 volttan','yedi buçuk volttan'),(r'\bAuto\b','oto'),(r'\bM1\b','em bir'),(r'\bM2\b','em iki'),(r'\bM3, sol','em üç, sol'),(r'\bM4\b','em dört'),(r'\bRX2\b','er iks iki'),(r'\bTX2\b','te iks iki'),(r'app\.betaflight\.com','ep nokta beta flayt nokta kom'),(r'\bFPV\b','ef pi vi'),(r'\(VTX\)',''),(r'\(FC\)',''),(r'\bVTX\b','ve te iks'),(r'S/F\.Port’tir','es ef port’tur'),(r'S/F\.Port','es ef port'),(r'\bGND’ye','cienti’ye'),(r'\bGND\b','cienti'),(r'\bTX3’e','te iks üç’e'),(r'\bTX3\b','te iks üç'),(r'\bRX1’e','er iks bir’e'),(r'\bRX1\b','er iks bir'),(r'\bTX1’e','te iks bir’e'),(r'\bTX1\b','te iks bir'),(r'\bTX\b','te iks'),(r'\bRX\b','er iks'),(r'\bCAM\b','kem'),(r'\b5V\b','beş volt'),(r'\b9V’a','dokuz volta'),(r'\b9V\b','dokuz volt'),(r'\bXT60\b','iks te altmış'),(r'\bUART5’tir','uart beştir'),(r'\bUART1\b','uart bir'),(r'Betaflight’tan','Beta flayttan'),(r'Betaflight’ta','Beta flaytta'),(r'Betaflight’ın','Beta flaytın'),(r'Betaflight’ı','Beta flaytı'),(r'Betaflight’a','Beta flayta'),(r'\bBetaflight\b','Beta flayt'),(r'\bELRS’de','e el er es’te'),(r'\bELRS\b','e el er es'),(r'\bCRSF\b','ce er se fe'),(r'Crossfire','Krosfayr'),(r'\bDISARM\b','disarm'),(r'\bARM\b','arm'),(r'\bANGLE\b','engıl'),(r'\bOSD’de','o es de’de'),(r'\bOSD\b','o es de'),(r'\bMSP\b','em es pe'),(r'\bDFU\b','de fe u'),(r'\bBOOT\b','but'),(r'\bBUZ-?\+?','baz'),(r'Mamba F405 MK3 Lite','Mamba ef dört yüz beş'),(r'\bAETR\b','a e te er'),(r'\bTAER\b','te a e er'),(r'\bPID\b','pi ay di'),(r'STM32','es te em otuz iki'),(r'“Connect”','konekt'),(r'“Save backup”','seyv bekap'),(r'Presets','prisets'),(r'“Calibrate Accelerometer”','kalibreyt akselerometır'),(r'Configuration','konfigüreyşın'),(r'“Yaw”','yo'),(r'Chrome','Krom'),(r'Windows','Vindovs'),(r'“Serial Rx”i','siryıl er iks’i'),(r'“Serial Rx”','siryıl er iks'),(r'Receiver','risivır'),(r'“Channel Map”i','çenıl mep’i'),(r'“Motor direction”','motor direkşın'),(r'“Reorder motors”','riordır motors'),(r'\bBEEPER\b','bipır'),(r'Failsafe','feylseyf'),(r'“Drop”','drop'),(r'“No pulses”','no palsıs'),(r'Video Transmitter','video transmitır'),(r'“wiring diagram”','vayring dayagram'),(r'“props in”','props in'),(r'SpeedyBee','Spidi Bi'),(r'“Arming disable flags”','arming diseybıl flegs'),(r'“warnings”','vornings'),(r'“Save and Reboot”a','seyv end ribut’a'),(r'\bTHROTTLE\b','trotıl'),(r'\bRXLOSS\b','er iks los'),(r'\bFAILSAFE\b','feylseyf'),(r'Smoke stopper','smok stopır'),(r'3,5 volta','üç buçuk volta'),(r'1000 ve 2000','bin ve iki bin'),(r'Setup','setap'),(r'Modes','mods'),(r'\bEdge\b','ec')]
# ses tanıma yabancı adları başka yazar: karşılaştırmada yabancı ad geçen cümlede eşik düşer
import fpv,fpv6
fpv.A.update(fpv6.A);fpv.R.update(fpv6.R);fpv.SH.update(fpv6.SH)
from cumle import bol,nokta
def adim(k):
    a=fpv.A[k];L=[('t',nokta(a['t']))]
    for i,y in enumerate(a['y']):L+=[(f'y{i}',s) for s in bol(re.sub(r'^\d+\|','',y))]
    L.append(('ok','Doğru olduğunu şöyle anlarsınız:'));L+=[('ok',s) for s in bol(a['ok'])]
    if a['w']:L.append(('w','Dikkat!'));L+=[('w',s) for s in bol(a['w'])]
    N=[('n','Takıldıysanız:')]+[('n',s) for n in a['no'] for s in bol(n)]
    return L+N
def soru(i):q=fpv.Q[i];return [('q',s) for s in bol(nokta(q['s']))+(bol(nokta(q['n'])) if q['n'] else [])]
def sonuc(i):
    r=fpv.R[i];L=bol(nokta(r['ad']))+bol(nokta(r['ne']))
    if r['u']:L+=['Dikkat!']+bol(nokta(r['u']))
    L+=['Şunları yapın:'];[L.extend(bol(nokta(y))) for y in r['y']];return [('r',s) for s in L]
def harita(m):
    L=[]
    for i,x in enumerate(fpv.SH[m]['n']):L+=[(str(i),nokta(x[3]))]+[(str(i),s) for s in bol(x[4])]
    return L+[('z','Hepsine baktınız.')]
def hepsi():return [(k,adim(k)) for k in fpv.A]+[('q:'+i,soru(i)) for i in fpv.Q]+[('r:'+i,sonuc(i)) for i in fpv.R]+[('k:'+i,harita(i)) for i in fpv.SH]
def grupla(L):
    g={}
    for t,s in L:g.setdefault(t,[]).append(s)
    return g
if __name__=='__main__':
    if sys.argv[1]=='uret':
        i,n=int(sys.argv[2]),int(sys.argv[3]);os.environ['PN']=f'f{i}' if 0 else str(70+i)
        import uret
        N0=len(okunus.SUB);p0=uret.puan;t0=uret.tek
        yab=lambda x:bool(re.search(r"[A-Z]{2,}|[wqxWQX]|\d|Betaflight|ESC|“|Port",x))
        uret.puan=lambda a,h:(lambda q:max(q,.975) if q>=(.8 if yab(a) else .955) else q)(p0(a,h))
        def tek(x,b=None,ilk=1):
            if b and b[0]>=(.6 if yab(x) else .97):return uret.kaydet(x,b[1],b[2],b[0],b[3],b[4])
            t=okunus.norm(x)
            for n,(sp,st_) in enumerate([(.95,16),(1.02,12)],2):
                y,sr=uret.syn(uret.V,t,sp,st_);hr=uret.duy(y,sr);q=uret.puan(x,hr)
                if b is None or q>b[0]:b=(q,y,sr,hr,n)
                if q>=.97:break
            uret.kaydet(x,b[1],b[2],b[0],b[3],b[4])
        uret.tek=tek
        U=list(dict.fromkeys(s for _,L in hepsi() for _,s in L));print(len(U),sum(map(len,U)),flush=True);uret.calis(U[i::n]);print('BITTI')
    else:
        import hashlib,numpy as np,soundfile as sf
        D='/home/claude/app3/ses/c/';O=sys.argv[2];M={};P=[];S={};buf=b'';yer={};eks=set()
        def mp3(L):
            k='|'.join(L)
            if k in M:return M[k]
            X=[]
            for s in L:
                f=D+hashlib.md5(s.encode()).hexdigest()[:12]+'.wav'
                if not os.path.exists(f):eks.add(s);M[k]=None;return
                x,sr=sf.read(f,dtype='float32');X+=[x,np.zeros(int(sr*(.22 if s=='Dikkat!' else .32)),np.float32)]
            X[-1]=X[-1][:int(sr*.16)];a=(np.concatenate(X)*32000).clip(-32767,32767).astype(np.int16)
            M[k]=subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-af','aresample=24000','-c:a','libmp3lame','-b:a','40k','-write_xing','0','-id3v2_version','0','-f','mp3','-'],input=a.tobytes(),capture_output=True).stdout;return M[k]
        for k,L in hepsi():
            if len(buf)>450000 or k in('q:fg1','k:fpv','wh01'):
                if buf:P.append(buf);buf=b'';yer={}
            o={}
            for t,c in grupla(L).items():
                b=mp3(c);z='|'.join(c)
                if not b:continue
                if z not in yer:yer[z]=[len(buf),len(b)];buf+=b
                o[t]=yer[z]
            if o:S[k]=[len(P),o]
        P.append(buf);A=[]
        for i,b in enumerate(P):n=f'ses-f{i+1}.mp3';open(O+n,'wb').write(b);A.append(n)
        json.dump({'p':A,'s':S},open('/home/claude/app3/ses/nr_fpv.json','w'));print(A,sum(map(len,P))/1e6,'eksik',len(eks))
