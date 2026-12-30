import numpy as np,open3d as o3d,cv2,time
from yukle import kameralar
from bak import sahne,isin
t=time.time();A=np.load('son.npz');V,F=A['V'],A['F'];s=sahne([(V,F[:len(F)-int(A['n3'])])]);K=kameralar();I=set(l.split()[0] for l in open('interior.txt') if l[0]!='#' and l.strip());bl=set(l.strip() for l in open('blurred.txt'))
W,H=4096,2048;az=(np.arange(W)+.5)/W*2*np.pi-np.pi;el=np.pi/2-(np.arange(H)+.5)/H*np.pi
AZ,EL=np.meshgrid(az,el);Dd=np.stack([np.cos(EL)*np.cos(AZ),np.cos(EL)*np.sin(AZ),np.sin(EL)],-1).astype('f4')
sec=[]
for j,k in enumerate(K):
    if k[0] in I or k[0] in bl:continue
    d=k[1][2];e=np.degrees(np.arcsin(d[2]))
    if k[4][2]>22 and e>-33:sec.append((j,np.degrees(np.arctan2(d[1],d[0])),e,k[4][2]))
print(len(sec),flush=True)
# her yöne en çok birkaç foto: ufku en çok ve binasız görenler
N=np.zeros((H,W,3),'f4');Wt=np.zeros((H,W),'f4');say=0;top=[]
for j,a,e,z in sec:
    k=K[j];w,h=256,192;r=isin(k[1],k[2],k[3][0],k[3][2],k[3][3],w,h,16);hit=np.isfinite(s.cast_rays(o3d.core.Tensor(r))['t_hit'].numpy());m=cv2.erode((~hit).astype('u1'),np.ones((9,9)));top.append((m.mean(),j,a,e,z,m))
top.sort(key=lambda x:-x[0]);print([(round(x[0],2),round(x[2]),round(x[3]),round(x[4])) for x in top[:12]])
kul=np.zeros(36,int);R=[]
for x in top:
    b=int((x[2]%360)//10)
    if kul[b]<4 and x[0]>.12:kul[b]+=1;R.append(x)
print(kul,len(R));LG=[]
for x in R:
    k=K[x[1]];I_=cv2.imread('foto/'+k[0][:-4]+'.jpg').astype('f4')/255;I_=np.where(I_<.04045,I_/12.92,((I_+.055)/1.055)**2.4).astype('f4');q=Dd@k[1].T.astype('f4');zz=q[...,2];f=k[3][0]/2;u=q[...,0]/np.maximum(zz,1e-3)*f+k[3][2]/2;v=q[...,1]/np.maximum(zz,1e-3)*f+k[3][3]/2
    dt=cv2.distanceTransform(np.pad(x[5],1),cv2.DIST_L2,5)[1:-1,1:-1];dt=np.minimum(dt/30,1).astype('f4');M=cv2.remap(dt,(u/8).astype('f4'),(v/8).astype('f4'),cv2.INTER_LINEAR,borderValue=0)*(zz>.2);C=cv2.remap(I_,u.astype('f4'),v.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    w=np.where(EL>.03,np.maximum(M,0)**4,np.maximum(M,0)**30)*(1+x[4]/60)+1e-9*(M>.02)
    # parlaklık eşitle: örtüşen yerde ortak kazanç
    o=(Wt>1e-3)&(w>1e-3)
    if o.sum()>4000:g=np.clip(np.median(N[o].sum(-1)/Wt[o])/max(np.median(C[o].sum(-1)),1e-3),.6,1.6);C*=g
    N+=C*w[...,None];Wt+=w
P=N/np.maximum(Wt,1e-12)[...,None];ok=Wt>2e-10;np.savez('pano.npz',P=P.astype('f2'),ok=ok)
S=np.where(P<.0031308,P*12.92,1.055*np.maximum(P,1e-5)**(1/2.4)-.055);S[~ok]=0;cv2.imwrite('pano0.jpg',(S*255).clip(0,255).astype('u1'));print(ok[900:1024].mean(),ok[:900].any(1).argmax(),time.time()-t)
