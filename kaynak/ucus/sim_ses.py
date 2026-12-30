# Uçuş alanı cümleleri: üretir ve tek tek mp3 yapar
import sys,os,re,json,subprocess,hashlib
sys.argv=['x','yok','0','1'];os.chdir('/home/claude/app3/ses');sys.path.insert(0,'.');sys.path.insert(0,'..')
import okunus,importlib.util
import fpv_ses
from cumle import bol
okunus.SUB[:0]=[(r'\bACRO\b','akro'),(r'“ARM”','arm'),(r'\bARM\b','arm')]
os.environ['PN']='72';import uret
yab=lambda x:bool(re.search(r'ARM|ACRO|FPV',x));p0=uret.puan;uret.puan=lambda a,h:(lambda q:max(q,.975) if q>=(.8 if yab(a) else .955) else q)(p0(a,h))
L=json.load(open('/tmp/sim_cumle.json'));P=list(dict.fromkeys(s for t in L for s in bol(t)));print(len(L),len(P),flush=True);uret.calis(P)
import numpy as np,soundfile as sf
C='/home/claude/sim/cikti/';M={}
for i,t in enumerate(L):
    X=[]
    for s in bol(t):
        x,sr=sf.read('c/'+hashlib.md5(s.encode()).hexdigest()[:12]+'.wav',dtype='float32');X+=[x,np.zeros(int(sr*.28),np.float32)]
    a=(np.concatenate(X)*32000).clip(-32767,32767).astype(np.int16)
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-af','aresample=24000','-c:a','libmp3lame','-b:a','40k',C+f's-{i}.mp3'],input=a.tobytes(),check=True);M[t]=i
json.dump(M,open(C+'ses.json','w'),ensure_ascii=False);print('BITTI')
