# Odak etiketleme: her parçanın kilit karesi, üstünde %20'lik ızgara. odak.py etiket <model> <sayfa> | odak.py denet <model> <sayfa>
import sys,json,re,os,subprocess
sys.path.insert(0,'/home/claude/app3/data')
from PIL import Image,ImageDraw,ImageFont
V=json.load(open('/home/claude/app4/veri.json',encoding='utf8'));F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15);f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
duz=lambda t:re.sub(r'\{\d+\|([^}]*)\}',r'\1',t);kl=lambda k:V['A'][k].get('kl') or V['X'].get(k,k)
GER=re.compile(r'vida|soket|anten|kablo|tırna|mandal|kanca|braket|etiket|lehim|film|köşe|düğme|yapış|kilit|lastik|köprü|deli|anahtar|yuva|kapa[ğk]|modül|kart|sensör|pervane|motor|macun|ped|silikon|çerçeve|fan|mil|menteşe|uç|ucu|kol|gimbal|plastik|cam|ekran|ışık|batarya|tel|kasa|kabu|izle|gör|bak',re.I)
def liste(m):
    S={}
    for k,a in V['A'].items():
        c=kl(k)
        if c not in V['C'] or not re.match({'mini':r'[sumkpt]','mavic':'x','neo':'y'}[m],c):continue
        for y in a['y']:
            if y[0]>=0:S.setdefault((c,y[0]),duz(y[1]))
    return sorted(S.items(),key=lambda x:({'s':0,'k':1,'m':2}.get(re.sub('^[xy]','',x[0][0])[0],3),x[0]))
def ara(c,q):
    C=V['C'][c];s=C[q][0]
    if q+1<len(C):return s,C[q+1][0]
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/home/claude/app4/v-{c}.mp4'],capture_output=True,text=True).stdout);return s,d-.2
def kare(c,t):
    p=f'/tmp/kr/o_{c}_{int(t*100)}.jpg'
    if not os.path.exists(p):subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',f'/home/claude/app4/v-{c}.mp4','-frames:v','1','-vf','crop=iw:iw*9/16:0:0','-q:v','2',p],check=True)
    return Image.open(p).convert('RGB')
OD=json.load(open('/home/claude/app3/data/odak.json')) if os.path.exists('/home/claude/app3/data/odak.json') else {}
if __name__=='__main__':
    is_,m,sf=sys.argv[1],sys.argv[2],int(sys.argv[3]);L=liste(m);oran=float(sys.argv[4]) if len(sys.argv)>4 else .45
    if is_=='secili':L=[x for x in liste(m) if f'{x[0][0]}:{x[0][1]}' in sys.argv[5].split(',')]
    if is_=='denet':L=[x for x in L if OD.get(f'{x[0][0]}:{x[0][1]}')]
    n=16;P=L[sf*n:sf*n+n];w,h=480,270;W=Image.new('RGB',(4*w+12,4*(h+20)),'#fff');d=ImageDraw.Draw(W)
    for j,((c,q),t) in enumerate(P):
        x,y=(j%4)*(w+4),(j//4)*(h+20);s,e=ara(c,q);o=OD.get(f'{c}:{q}');tt=o[3] if o and len(o)>3 else s+(e-s)*oran
        im=kare(c,tt).resize((w,h),Image.LANCZOS);W.paste(im,(x,y+18));d.text((x+3,y),f'{c}:{q}',font=F,fill='#c00');d.text((x+70,y+3),t[:66],font=f2,fill='#000')
        if is_=='denet':
            r=o[2]*w;d.ellipse((x+o[0]*w-r,y+18+o[1]*h-r,x+o[0]*w+r,y+18+o[1]*h+r),outline='#ff5a00',width=3)
        else:
            ov=Image.new('RGBA',(w,h),(0,0,0,0));g=ImageDraw.Draw(ov)
            for z in range(1,10):
                al=105 if z%2==0 else 45;g.line((z*w/10,0,z*w/10,h),fill=(255,255,255,al));g.line((0,z*h/10,w,z*h/10),fill=(255,255,255,al))
                g.text((z*w/10+1,0),str(z),font=f2,fill=(255,255,0,230));g.text((1,z*h/10-6),str(z),font=f2,fill=(255,255,0,230))
            W.paste(Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'),(x,y+18))
    W.save('/tmp/kr/odak.jpg',quality=84);print(len(L),'parça, sayfa',sf,'/',(len(L)-1)//n)
