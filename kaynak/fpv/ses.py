import sys,os,re,subprocess,json
sys.path[:0]=['/home/claude/fpv','/home/claude/tts','/home/claude/app3','/home/claude/app3/ses']
os.chdir('/home/claude/app3/ses'); os.environ['PN']='7'
import okunus
okunus.SUB[:0]=[(r'\bFPV\b','ef pi vi'),(r'\(VTX\)',''),(r'\(FC\)',''),(r'\bTX\b','te iks'),(r'\bRX\b','er iks'),(r'\bBetaflight\b','Beta flayt')]
okunus.GERI[:0]=[('te iks','tx'),('er iks','rx'),('beta flayt','betaflight')]
import uret,metin
L=[a[4] for a in metin.ADIM]
uret.calis(L)
os.makedirs('/home/claude/drone-onarim/fpv',exist_ok=True)
for i,s in enumerate(L):
    subprocess.run(['ffmpeg','-v','error','-y','-i',uret.D+uret.ad(s)+'.wav','-c:a','libmp3lame','-q:a','5',f'/home/claude/drone-onarim/fpv/ses-{i+1:02}.mp3'],check=True)
    q,n,hr=uret.S.get(s,[0,0,'']); print(i+1,q,'|',hr if q<.97 else '')
