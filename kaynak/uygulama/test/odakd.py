# odak denetimi: her odak kendi anındaki karede, küçük kareler. odakd.py <sayfa> [boy]
import sys,json
sys.argv=[sys.argv[0]]+sys.argv[1:];A=sys.argv[1:];sys.argv=['x','etiket','mini','0'];sys.path.insert(0,'/home/claude/app3/test')
import odak as o
from PIL import Image,ImageDraw,ImageFont
V=json.load(open('/home/claude/app4/veri.json',encoding='utf8'));T={}
for m in('mini','mavic','neo'):
    for (c,q),t in o.liste(m):T[(c,q)]=t
L=[(c,q,v) for (c,q) in T for v in [V['OD'].get(c,{}).get(str(q))] if v];n=63;sf=int(A[0]);P=L[30+sf*n:30+sf*n+n]
w,h=272,153;W=Image.new('RGB',(7*w+24,9*(h+17)),'#fff');d=ImageDraw.Draw(W);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12);f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',10)
for j,(c,q,v) in enumerate(P):
    x,y=(j%7)*(w+4),(j//7)*(h+17);im=o.kare(c,v[3]).resize((w,h),Image.LANCZOS);W.paste(im,(x,y+15));r=v[2]/100*w;cx,cy=x+v[0]/100*w,y+15+v[1]/100*h
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline='#ff5a00',width=3);d.text((x+2,y),f'{c}:{q}',font=f,fill='#c00');d.text((x+52,y+2),T[(c,q)][:38],font=f2,fill='#000')
W.save('/tmp/kr/denet.jpg',quality=80);print(len(L),(len(L)-1)//n)
