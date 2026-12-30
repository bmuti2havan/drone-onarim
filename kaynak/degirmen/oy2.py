import numpy as np,fast_simplification as fs,time,scipy.sparse as sp
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import connected_components as cc
t=time.time();d=np.load('hep.npz');V,F,nic=d['V'],d['F'],int(d['nic']);o=np.load('oy.npz');n=len(V)
A=sp.csr_matrix((np.ones(F.size,'f4'),(F.ravel(),np.repeat(np.arange(len(F)),3))),shape=(n,len(F)))
def yay(x,it=2):
    x=x.astype('f4')
    for _ in range(it):x=(A.T@(A@x))/9
    return x
ih,de,gor=yay(o['ih']),yay(o['de']),yay(o['gor'],3)
NZ=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);NZ=NZ[:,2]/(np.linalg.norm(NZ,axis=1)+1e-12);NZ=yay(NZ,2);c=V[F].mean(1);sil=(ih>de*1.6)&(ih>.25)&(np.abs(NZ)<.6)
P=np.load('nok.npz')['P'];D=cKDTree(P[(abs(P[:,0])<90)&(abs(P[:,1])<85)]).query(c,workers=2)[0]
yok=(gor<.02)&(D>.12);icte=np.arange(len(F))<nic
print('oyulan',sil.sum(),'görülmeyen',yok.sum())
k=~(sil&icte)&~(yok&icte)
F=F[k];icte=icte[k]
def temiz(F,mn):
    g=sp.coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(n,n));_,l=cc(g,False);s=np.bincount(l[F[:,0]],minlength=l.max()+1);return s[l[F[:,0]]]>mn
m=temiz(F,1200)|~icte;F=F[m];icte=icte[m];print(len(F),icte.sum(),time.time()-t,flush=True)
def taubin(V,F,it):
    E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]];g=sp.csr_matrix((np.ones(len(E)*2,'f4'),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(V),)*2);g.data[:]=1;dg=np.maximum(np.asarray(g.sum(1)).ravel(),1)[:,None]
    e=np.sort(E,1);kk=e[:,0].astype('i8')*len(V)+e[:,1];u,ct=np.unique(kk,return_counts=True);kn=np.zeros(len(V),bool);b=u[ct==1];kn[b//len(V)]=1;kn[b%len(V)]=1
    X=V.astype('f4').copy()
    for i in range(it):
        for l in(.55,-.57):q=(g@X)/dg-X;q[kn]*=0;X+=l*q
    return X
R=[]
for w,h in((icte,850000),(~icte,10**9)):
    f=F[w];u,q=np.unique(f,return_inverse=True);v=V[u];f=q.reshape(-1,3).astype('i4');v=taubin(v,f,6) if h<1e8 else v
    if h<1e8:v,f=fs.simplify(v.astype('f4'),f,target_reduction=max(0,1-h/len(f)),agg=5);v=taubin(v,f,1)
    R.append((v,f));print(len(v),len(f),time.time()-t,flush=True)
np.savez('son.npz',V=np.concatenate([R[0][0],R[1][0]]).astype('f4'),F=np.concatenate([R[0][1],R[1][1]+len(R[0][0])]).astype('i4'),nic=len(R[0][1]),n3=d['n3'])
