exec(open('ham/doku.py').read().split('# beton: kalıp')[0])
from scipy.ndimage import gaussian_filter as gf, sobel
C='cikti/';N=1024
def g(o,p=1.):return gur(o,N,p)
def rgb(*c):return np.array(c,float)
yy,xx=np.mgrid[:N,:N]
# dökülen sıva: boya > sıva > tuğla/beton katmanları, su izi, yosun, çatlak
b1=g((2,90),1.05);b2=g((3,200),.95);ince=g((60,480),.35);orta=g((8,120),.8)
boya=rgb(196,190,172)*(.82+.26*orta+.10*ince)[...,None]
siva=rgb(150,143,132)*(.72+.35*orta+.22*ince)[...,None]
tb=np.asarray(Image.open(C+'tugla.webp').resize((512,512))).astype(float);tb=np.tile(tb,(2,2,1))*(.62+.35*ince)[...,None]
m1=np.clip((b1-.50)*28,0,1);m2=np.clip((b1*.75+b2*.25-.615)*30,0,1)
a=boya*(1-m1[...,None])+siva*m1[...,None];a=a*(1-m2[...,None])+tb*m2[...,None]
# katman kenarında gölge ve ışık
for m,k in((m1,.55),(m2,.75)):
    s=gf(m,1.6);gy=sobel(s,0);a*=(1-np.clip(gy,-1,1)*k*.35)[...,None];a*=(1-.28*np.clip(gf(m,5)*(1-m)*2.2,0,1))[...,None]
ak=np.repeat(gf(g((6,90),.7),[0,2])[:1],N,0);iz=np.clip((ak-.60)*5,0,1)*np.clip(1-yy/N*1.1,0,1)*(.6+.5*gf(ince,[14,1]));a*=(1-.42*np.clip(iz,0,1))[...,None]
al=np.clip((yy/N-.72)*3,0,1)*np.clip(b2*1.7-.35,0,1);a=a*(1-.55*al[...,None])+rgb(74,84,52)*(.55*al)[...,None]
kir=np.abs(g((3,40),1.0)-.5);cz=np.clip(1-kir*150,0,1)*np.clip(g((2,12),1)*2.4-.9,0,1);a*=(1-.72*cz)[...,None]
yaz(a,'yikik',84)
# yanmış / isli iç yüzey ve moloz
a=rgb(120,116,108)*(.55+.6*orta+.3*ince)[...,None];y=np.clip((b1-.45)*3.2,0,1);a*=(1-.62*y)[...,None];yaz(np.array(Image.fromarray(np.clip(a,0,255).astype('u1')).resize((512,512),Image.LANCZOS)),'isli',82)
# terk edilmiş panel bina cephesi: 12.8 x 12 m
S=1024;a=np.asarray(Image.open(C+'yikik.webp').convert('RGB')).astype(float);a=a*.93+6;im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im,'RGBA');P=256
for r in range(4):
    for c in range(4):
        x=c*P;y=r*P;tp=(r*3+c*2+(r==2))%4;bal=tp==2;w=112 if not bal else 150;h=118 if not bal else 176;x0=x+(P-w)//2+int(R.integers(-4,5));y0=y+56
        d.rectangle([x0-7,y0-7,x0+w+7,y0+h+7],fill=(92,86,76,150))
        for yy in range(h):
            g=int(16+16*(yy/h)+R.integers(0,4));d.line([x0,y0+yy,x0+w,y0+yy],fill=(g,g,g-2,255))
        q=R.random();ck=(136,126,108,255) if R.random()<.6 else (108,92,72,255)
        if q<.72:
            d.rectangle([x0,y0,x0+w,y0+h],outline=ck,width=5)
            if R.random()<.8:d.line([x0+w//2,y0,x0+w//2,y0+h],fill=ck,width=5)
            if R.random()<.5:d.line([x0,y0+h//3,x0+w//2,y0+h//3],fill=ck,width=4)
            if R.random()<.55:
                sx=x0+(w//2 if R.random()<.5 else 0);p=[(sx+4,y0+5),(sx+w//2-4,y0+5),(sx+w//2-4,y0+int(h*R.uniform(.3,.9))),(sx+int(w*.3),y0+int(h*R.uniform(.2,.6))),(sx+4,y0+int(h*R.uniform(.4,.95)))];d.polygon(p,fill=(96,112,116,200))
        elif q<.8:d.rectangle([x0,y0,x0+w,y0+h],fill=(118,98,72,255))
        d.rectangle([x0-10,y0+h+4,x0+w+10,y0+h+12],fill=(150,144,130,255));k=int(R.integers(30,90));d.rectangle([x0+8,y0+h+12,x0+14,min(y+P,y0+h+12+k)],fill=(60,54,44,90))
        if bal and R.random()<.85:
            d.rectangle([x+30,y+150,x+P-30,y+246],fill=(146,138,120,255));[d.line([z,y+154,z,y+242],fill=(104,96,82,255),width=3) for z in range(x+38,x+P-30,14)];d.rectangle([x+26,y+144,x+P-26,y+152],fill=(120,82,54,255))
        elif bal:[d.line([z,y+170,z+int(R.integers(-3,4)),y+240],fill=(100,58,34,255),width=3) for z in range(x+34,x+P-30,18)]
    d.line([0,r*P+2,S,r*P+2],fill=(70,64,56,200),width=6)
for c in range(4):d.line([c*P+1,0,c*P+1,S],fill=(78,72,64,170),width=5)
im.convert('RGB').filter(ImageFilter.GaussianBlur(.7)).save(C+'cephe2.webp',quality=82)
