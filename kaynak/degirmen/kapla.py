# yüzeye fotoğraf kaplama: her üçgene en iyi fotoğraf, sonra parçaları kare sayfalara dizme
import numpy as np,open3d as o3d,time,sys,cv2,scipy.sparse as sp
from scipy.sparse.csgraph import connected_components as cc
from yukle import kameralar
from bak import sahne
t0=time.time();A=dict(np.load('son.npz'));V,F=A['V'],A['F'];K=kameralar();s=sahne([(V,F)]);n=len(F)
c=V[F].mean(1);N=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);ar=np.linalg.norm(N,axis=1)/2;N/=2*ar[:,None]+1e-12
LM=np.where(np.arange(n)>=n-int(A['n3']),210,90);KB=6;S=np.zeros((n,KB),'f4');J=np.full((n,KB),-1,'i2')
def izd(k,X):
    R,t,p=k[1],k[2],k[3];q=X@R.T+t;z=q[:,2];x=q[:,0]/z;y=q[:,1]/z;r=x*x+y*y;d=1+r*(p[4]+r*(p[5]+r*p[8]));return (x*d+2*p[6]*x*y+p[7]*(r+2*x*x))*p[0]+p[2],(y*d+p[6]*(r+2*y*y)+2*p[7]*x*y)*p[1]+p[3],z
bl=set(l.strip() for l in open('blurred.txt'));NB=[]
for j,k in enumerate(K):
    v=k[4]-c;L=np.linalg.norm(v,axis=1);cs=(v*N).sum(1)/L;z=(c-k[4])@k[1][2]
    m=np.where((cs>.17)&(z>.6)&(L<LM))[0]
    if not len(m):continue
    x,y,z=izd(k,c[m]);ok=(x>50)&(x<4046)&(y>50)&(y<3022)&(z>.6);m=m[ok];x,y=x[ok],y[ok]
    if not len(m):continue
    g=v[m]/L[m,None];o=c[m]+N[m]*.02+g*.03;a=s.cast_rays(o3d.core.Tensor(np.concatenate([o,g],1).astype('f4')))['t_hit'].numpy();m2=a>L[m]-.4;m=m[m2];x,y=x[m2],y[m2]
    # puan: üçgenin fotoğrafta kapladığı alan (1 cm hedefte doyar), dik bakış, kenardan uzaklık
    RS=np.where(m>=n-int(A['n3']),14,95);res=(k[3][0]/2/L[m])*np.sqrt(cs[m]);q=np.minimum(res,RS)/RS;kn=np.minimum(np.minimum(x,4096-x)/600,np.minimum(y,3072-y)/500).clip(.25,1)
    p=(q**1.0*cs[m]**.6*kn**.5*(.55 if k[0] in bl else 1)).astype('f4');NB.append((m.astype('i4'),np.clip(p*250,1,255).astype('u1'),j));b=S[m];i=b.argmin(1);h=p>b[np.arange(len(m)),i];S[m[h],i[h]]=p[h];J[m[h],i[h]]=j
    if j%200==0:print(j,len(m),time.time()-t0,flush=True)
np.savez('puan.npz',S=S,J=J);fa=np.concatenate([x[0] for x in NB]);sc=np.concatenate([x[1] for x in NB]);jj=np.concatenate([np.full(len(x[0]),x[2],'i2') for x in NB]);np.savez('liste.npz',f=fa,s=sc,j=jj);print('liste',len(fa));print('fotosuz',(S.max(1)<=0).mean(),time.time()-t0)
