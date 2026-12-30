import numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy.ndimage import uniform_filter as uf
R=np.random.default_rng(7);N=512
E='node_modules/@dgreenheck/ez-tree/src/';C='cikti/'
def gur(o,s=N,p=1.0):  # döşenebilir gürültü (1/f)
    f=np.fft.fftfreq(s)*s;k=np.hypot(*np.meshgrid(f,f));k[0,0]=1;a=np.where((k>=o[0])&(k<=o[1]),k**-p,0)
    x=np.fft.ifft2(np.fft.fft2(R.normal(size=(s,s)))*a).real;return (x-x.min())/(x.max()-x.min())
def yaz(a,ad,q=82):Image.fromarray(np.clip(a,0,255).astype('u1')).save(C+ad+'.webp',quality=q,method=6)
def renk(t,*c):  # t 0..1, renk durakları
    c=np.array(c,float);x=t*(len(c)-1);i=np.clip(x.astype(int),0,len(c)-2);f=(x-i)[...,None];return c[i]*(1-f)+c[i+1]*f
# beton: kalıp izleri, lekeler, akıntı
b=gur((1,60),p=1.1);i=gur((40,250),p=.4);a=renk(b*.65+i*.35,(112,108,101),(150,146,138),(182,178,169))
ak=gur((3,30),p=.8);akx=np.repeat(ak[:1],N,0);yy=np.linspace(0,1,N)[:,None];a*= (1-np.clip(akx-.6,0,1)*1.3*(1-yy))[...,None]
for y in(0,170,341):a[y:y+2]*=.72;a[y+2:y+4]*=1.07
for x in(0,256):a[:,x:x+2]*=.78
for y in(60,230,400):
    for x in(64,192,320,448):
        yy2,xx2=np.ogrid[:N,:N];a[(yy2-y)**2+(xx2-x)**2<20]*=.5
yaz(a,'beton')
# tuğla
a=np.zeros((N,N,3));h=32;w=128;m=gur((20,250),p=.5);a[:]=np.array((158,150,140))*(.8+.3*m[...,None])
for r in range(N//h):
    for c in range(-1,N//w+1):
        x=c*w+(w//2 if r%2 else 0);y=r*h;t=R.uniform(-1,1);col=np.array((158+t*24,82+t*16,58+t*10))*R.uniform(.82,1.12)
        for q in range(x+3,x+w-3):a[y+3:y+h-3,q%N]=col*(.78+.42*m[y+3:y+h-3,q%N])[...,None]
yaz(np.array(Image.fromarray(np.clip(a,0,255).astype('u1')).filter(ImageFilter.GaussianBlur(.7))),'tugla')
# oluklu sac: gri taban (renk malzemeden)
x=np.arange(N);o=(np.sin(x/N*2*np.pi*16)*.5+.5)**.7;t=gur((2,120),p=1);s=.62+.38*o[None,:].repeat(N,0);a=np.stack([s*238]*3,-1);ps=np.clip((t-.64)*5,0,1)*np.clip(gur((20,200),p=.6)*1.6-.3,0,1)
a=a*(1-ps[...,None])+renk(t,(70,36,18),(140,74,36),(166,96,52))*ps[...,None]*(.6+.4*o[None,:,None]);yaz(a,'sac')
# asfalt / çakıl
g=gur((60,256),p=.1);b=gur((1,20),p=1.3);yaz(renk(g*.7+b*.3,(52,52,53),(84,83,82),(128,126,122)),'asfalt')
v=np.full((N,N),9e9);pt=R.uniform(0,N,(1500,2));tn=R.uniform(.55,1.1,1500);kim=np.zeros((N,N),int);yy,xx=np.mgrid[:N,:N]
for q,(px,py) in enumerate(pt):
    x0=np.arange(int(px)-22,int(px)+23)%N;y0=np.arange(int(py)-22,int(py)+23)%N;Xg,Yg=np.meshgrid(np.arange(-22,23),np.arange(-22,23));d=np.hypot(Xg-(px%1),Yg-(py%1));s=v[np.ix_(y0,x0)];mk=d<s;s[mk]=d[mk];v[np.ix_(y0,x0)]=s;k2=kim[np.ix_(y0,x0)];k2[mk]=q;kim[np.ix_(y0,x0)]=k2
c=np.array((150,142,130));a=c*tn[kim][...,None]*(1.12-np.clip(v/11,0,1)**2*.7)[...,None]*(.85+.3*gur((40,256),p=.3))[...,None];yaz(a,'cakil')
# çim ve toprak
im=np.asarray(Image.open(E+'app/public/grass.jpg').convert('RGB')).astype(float);l=im.mean((0,1));a=im/l;a=1+(a-1)*1.25;yaz(a*np.array((104,121,60)),'cim',70)
im=np.asarray(Image.open(E+'app/public/dirt_color.jpg').convert('RGB')).astype(float);yaz(1.0*(im/im.mean((0,1))*.85+.15)*np.array((138,112,84)),'toprak',66)
for k,s in(('oak','mese'),('pine','cam'),('ash','dis')):
    im=Image.open(E+f'lib/assets/leaves/{k}_color.png').convert('RGBA');A=np.asarray(im).astype(float);al=A[...,3:]/255
    # saydam yerlerin rengini yaprağa doldur (kenar beyazlaması olmasın)
    r=A[...,:3]*al;w=al.copy();
    for z in(4,16,64):
        rb=uf(r,(2*z+1,2*z+1,1));wb=uf(w,(2*z+1,2*z+1,1));mk=(w<.05);r=np.where(mk,rb,r);w=np.where(mk,wb,w)
    o=np.concatenate([r/np.maximum(w,1e-3),A[...,3:]],-1);Image.fromarray(np.clip(o,0,255).astype('u1')).resize((512,512),Image.LANCZOS).save(C+f'yaprak-{s}.webp',quality=86,exact=True)
for k,s in(('oak','mese'),('pine','cam')):Image.open(E+f'lib/assets/bark/{k}_color_1k.jpg').convert('RGB').resize((512,512),Image.LANCZOS).save(C+f'kabuk-{s}.webp',quality=80)
# ot demeti: ince çim yaprakları
im=Image.new('RGBA',(512,256),(96,120,50,0));d=ImageDraw.Draw(im)
for q in range(170):
    x=R.uniform(20,492);h=R.uniform(80,240)*(1-abs(x-256)/420);e=R.uniform(-46,46);w=R.uniform(3,6.5);c=np.array((118,142,62))*R.uniform(.62,1.25)+R.uniform(-8,18);c=tuple(int(np.clip(z,0,255)) for z in c)
    P=[(x+e*(t**2),256-h*t,w*(1-t)) for t in np.linspace(0,1,9)];d.polygon([(a-b,y) for a,y,b in P]+[(a+b,y) for a,y,b in P[::-1]],fill=c+(255,))
im.save(C+'ot.webp',quality=88,exact=True)
# bina cephesi: 3.2 x 3 m, dört kat x dört pencere
P=160;W=H2=640;a=np.zeros((H2,W,3));sv=gur((2,200),640,.8);a[:]=(236,232,224);a*=(.88+.16*sv)[...,None]
im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)
for r in range(4):
    for c in range(4):
        x=c*P;y=r*P;tp=(r*3+c*5)%4;w=62 if tp!=2 else 92;h=78 if tp!=2 else 108;x0=x+(P-w)//2;y0=y+34;k=(210,206,198) if tp!=1 else (120,84,58)
        d.rectangle([x0-6,y0-6,x0+w+6,y0+h+6],fill=k);
        for yy in range(h):
            t=yy/h;g=int(38+46*(1-t)+R.integers(0,5));d.line([x0,y0+yy,x0+w,y0+yy],fill=(g-6,g+4,g+14))
        if R.random()<.6:
            pw=int(w*R.uniform(.25,.5));q=int(R.uniform(150,200));d.rectangle([x0,y0,x0+pw,y0+h],fill=(q,q-6,q-16))
        d.line([x0+w//2,y0,x0+w//2,y0+h],fill=k,width=4);d.rectangle([x0-10,y0+h+6,x0+w+10,y0+h+13],fill=(190,186,178))
        if tp==2:
            d.rectangle([x+14,y+118,x+P-14,y+150],fill=(214,210,202));d.line([x+14,y+118,x+P-14,y+118],fill=(150,147,140),width=3);[d.line([q,y+120,q,y+148],fill=(160,157,150),width=2) for q in range(x+18,x+P-14,9)]
        if tp==3 and R.random()<.8:d.rectangle([x+P-34,y+104,x+P-8,y+124],fill=(225,226,226));d.ellipse([x+P-30,y+107,x+P-16,y+121],fill=(90,92,94))
    d.line([0,r*P+1,W,r*P+1],fill=(196,192,184),width=3)
im.filter(ImageFilter.GaussianBlur(.6)).save(C+'cephe.webp',quality=84)
# kiremit
a=np.zeros((512,512,3));m=gur((6,250),p=.6);yy,xx=np.mgrid[:512,:512];s=.55+.45*np.abs(np.sin(xx/512*np.pi*16));t=((yy%32)/32);k=(np.floor(xx/32)*7+np.floor(yy/32)*13)%11/11;a=np.array((186,96,62))*(s*(.72+.36*t)*(.8+.25*k)*(.8+.35*m))[...,None];yaz(a,'kiremit')
