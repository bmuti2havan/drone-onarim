# parçaları fotoğraftan kesip sayfalara dizer
import numpy as np,cv2,time,sys
from yukle import kameralar
from kapla_izd import izd
t=time.time();PX=float(sys.argv[1]);SAY=4096;A=np.load('son.npz');V,F=A['V'],A['F'];d=np.load('etk2.npz');lab,c=d['lab'],d['c'];K=kameralar();n=len(F)
import collections
fi=np.where(lab>=0)[0];o=fi[np.argsort(c[fi],kind='stable')];cs=c[o];st=np.r_[0,np.where(cs[1:]!=cs[:-1])[0]+1,len(o)]
UV=np.zeros((n,3,2),'f4');SY=np.full(n,-1,'i2')
P=[]
# köşe uv: foto pikseli (yarım boy: /2)
byl=np.argsort(lab[o],kind='stable');lo=lab[o][byl];ss=np.r_[0,np.where(lo[1:]!=lo[:-1])[0]+1,len(lo)]
for i in range(len(ss)-1):
    f=o[byl[ss[i]:ss[i+1]]];x,y,z=izd(K[lo[ss[i]]],V[F[f]].reshape(-1,3).astype('f8'));UV[f]=np.stack([x/2,y/2],1).reshape(-1,3,2)
UV=np.clip(UV,[2,2],[2045,1533])
ar3=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2;e1=UV[:,1]-UV[:,0];e2=UV[:,2]-UV[:,0];ar2=abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0])/2
for i in range(len(st)-1):
    f=o[st[i]:st[i+1]];u=UV[f].reshape(-1,2);a=np.floor(u.min(0)-1.5);b=np.ceil(u.max(0)+1.5);a=np.maximum(a,0);b=np.minimum(b,[2048,1536]);g=np.sqrt(ar3[f].sum()/max(ar2[f].sum(),1e-6)) # m/piksel
    cg=(V[F[f]].mean((0,1)));ic=(-39<cg[0]<45)and(-37<cg[1]<28);hed=PX if ic else PX*.38 if f[0]<n-int(A['n3']) else PX*.13
    s=min(1,hed*g);w,h=(b-a)
    P.append([i,a,b,s,max(4,int(np.ceil(w*s))+2),max(4,int(np.ceil(h*s))+2)])
al=sum(p[4]*p[5] for p in P);print('parça',len(P),'alan sayfa',al/SAY**2,time.time()-t,flush=True)
# raf dizimi (ufuk çizgisi)
P.sort(key=lambda p:-p[5]);say=[]
class Sky:
    def __init__(s):s.x=[0];s.y=[0];s.w=[SAY]
    def koy(s,w,h):
        en=(1e9,0,0);
        for i in range(len(s.x)):
            x=s.x[i]
            if x+w>SAY:break
            y=0;r=w;j=i
            while r>0:y=max(y,s.y[j]);r-=s.w[j];j+=1
            if y+h<=SAY and (y+h,s.w[i])<en[:2]:en=(y+h,s.w[i],i,x,y)
        if len(en)<5:return None
        _,_,i,x,y=en;s.x.insert(i,x);s.y.insert(i,y+h);s.w.insert(i,w);j=i+1;r=w
        while j<len(s.x) and s.x[j]<x+w:
            q=x+w-s.x[j]
            if s.w[j]<=q:s.x.pop(j);s.y.pop(j);s.w.pop(j)
            else:s.x[j]+=q;s.w[j]-=q
        j=0
        while j<len(s.x)-1:
            if s.y[j]==s.y[j+1]:s.w[j]+=s.w[j+1];s.x.pop(j+1);s.y.pop(j+1);s.w.pop(j+1)
            else:j+=1
        return x,y
# bölgeye göre sayfa: yakın parçalar aynı sayfada dursun
def bolge(p):
    f=o[st[p[0]]:st[p[0]+1]];q=V[F[f[len(f)//2]]].mean(0);ic=(-39<q[0]<45)and(-37<q[1]<28);return (0 if ic else 1)
P.sort(key=lambda p:(bolge(p),-p[5]));acik=[];sinir=None
for p in P:
    b=bolge(p)
    if b!=sinir:sinir=b;ilk=len(say)
    for si in range(ilk,len(say)):
        if p[4]*p[5]<say[si].bos*1.0:
            r=say[si].koy(p[4],p[5])
            if r:break
            if p[4]*p[5]<200:say[si].bos=0
    else:
        say.append(Sky());say[-1].bos=1e9;si=len(say)-1;r=say[si].koy(p[4],p[5])
    p+= [si,*r]
print('sayfa',len(say),time.time()-t,flush=True)
np.save('kazanc.npy',np.ones((len(K),3)))if len(sys.argv)<3 else 0;KZ=np.load('kazanc.npy')
S=[np.zeros((SAY,SAY,3),'u1') for _ in say];M=[np.zeros((SAY,SAY),'u1') for _ in say]
P.sort(key=lambda p:lab[o[st[p[0]]]]);son=None
for p in P:
    i,a,b,s,w,h,si,x,y=p;f=o[st[i]:st[i+1]];l=lab[f[0]]
    if l!=son:son=l;I=cv2.imread('foto/'+K[l][0][:-4]+'.jpg');I=np.clip(I.astype('f4')*KZ[l][::-1],0,255).astype('u1') if abs(KZ[l]-1).max()>.004 else I
    k=I[int(a[1]):int(b[1]),int(a[0]):int(b[0])];sx=(w-2)/k.shape[1];sy=(h-2)/k.shape[0];r=cv2.resize(k,(w-2,h-2),interpolation=cv2.INTER_AREA if s<.95 else cv2.INTER_LINEAR);S[si][y:y+h,x:x+w]=cv2.copyMakeBorder(r,1,1,1,1,cv2.BORDER_REPLICATE)
    UV[f]=((UV[f]-a)*[sx,sy]+1+[x,y])/SAY;SY[f]=si
for i,q in enumerate(S):cv2.imwrite(f'atlas{i}.png',q,[cv2.IMWRITE_PNG_COMPRESSION,1])
np.savez('uv.npz',UV=UV,SY=SY);print('bitti',time.time()-t)
