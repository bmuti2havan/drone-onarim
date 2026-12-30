# eşleşmeleri yan yana kare olarak basar: solda hareketin kendi görüntüsü, sağda eşi
import sys,json,subprocess,os
sys.path.insert(0,'/home/claude/app3/data');import aci
from PIL import Image,ImageDraw,ImageFont
V=json.load(open('/home/claude/app4/veri.json',encoding='utf8'));F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
def klip(k):return V['A'][k].get('kl') or V['X'].get(k,k)
def ara(c,q):C=V['C'][c];return C[q][0],(C[q+1][0] if q+1<len(C) else None)
def kare(c,t,w=318):
    p=f'/tmp/kr/a_{c}_{int(t*100)}.jpg'
    if not os.path.exists(p):subprocess.run(['ffmpeg','-v','error','-y','-ss',str(round(t,2)),'-i',f'/home/claude/app4/v-{c}.mp4','-frames:v','1','-vf','crop=iw:iw*9/16:0:0,scale=640:-2','-q:v','3',p],check=True)
    return Image.open(p).convert('RGB').resize((w,int(w*9/16)),Image.LANCZOS)
def cift(a,b,ad):
    k,i=a.split('.');y=V['A'][k]['y'][int(i)];q=y[0];c=klip(k)
    if q<0:q=max(0,max([z[0] for z in V['A'][k]['y'][:int(i)]] or [0]))
    s,e=ara(c,q);e=e or s+3;sol=kare(c,s+min(1.2,(e-s)*.45))
    if '.' in b:kb,ib=b.split('.');cb=klip(kb);qb=V['A'][kb]['y'][int(ib)][0]
    else:cb,qb=b.split(':');qb=int(qb)
    s,e=ara(cb,qb);e=e or s+3;s1=kare(cb,s+.3);s2=kare(cb,s+(e-s)*.6)
    W=Image.new('RGB',(318*3+4,206),'#fff');W.paste(sol,(0,27));W.paste(s1,(320,27));W.paste(s2,(640,27));d=ImageDraw.Draw(W);d.text((4,3),f'{a} -> {b}',font=F,fill='#c00');return W
L=[(a,b) for a,b in (aci.O.items() if sys.argv[1]=='O' else aci.B)];n=int(sys.argv[2]);m=int(sys.argv[3]);L=L[n:n+m]
I=[cift(a,b,'') for a,b in L];S=2;h=(len(I)+S-1)//S
W=Image.new('RGB',(S*966,h*210),'#888')
for j,im in enumerate(I):W.paste(im,((j%S)*966,(j//S)*210))
W.save(sys.argv[4],quality=80);print(W.size,len(aci.O),len(aci.B))
