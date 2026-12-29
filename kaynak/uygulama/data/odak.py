# Videoda bakılacak yer. odak.txt satırı: klip:parça x y r [an]; x,y,r karenin yüzdesi (r genişliğe göre), an parçanın yüzde kaçında (yoksa 45)
import json,os,re,subprocess
K=os.path.dirname(os.path.abspath(__file__))
def sure(c):
    f=K+'/../gor/sure.json';S=json.load(open(f)) if os.path.exists(f) else {}
    if c not in S:
        S[c]=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/home/claude/app4/v-{c}.mp4'],capture_output=True,text=True).stdout),2);json.dump(S,open(f,'w'))
    return S[c]
def kur(C):
    R={}
    for l in open(K+'/odak.txt',encoding='utf8'):
        if not l.strip():continue
        a=l.split();c,q=a[0].split(':');q=int(q);x,y,r=map(int,a[1:4]);an=int(a[4]) if len(a)>4 else 45
        assert c in C and q<len(C[c]),l;s=C[c][q][0];e=C[c][q+1][0] if q+1<len(C[c]) else sure(c)-.2
        assert 2<=x<=98 and 2<=y<=98 and 4<=r<=20,l
        R.setdefault(c,{})[str(q)]=[x,y,r,round(s+(e-s)*an/100,2)]
    return R
