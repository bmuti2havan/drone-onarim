import numpy as np,scipy.sparse as sp,time
from scipy.sparse.csgraph import connected_components as cc
from yukle import kameralar
t=time.time();A=np.load('son.npz');V,F=A['V'],A['F'];n=len(F);k=np.load('kom.npz');a,b=k['a'],k['b'];lab=np.load('etk.npz')['lab'].copy();K=kameralar();C=np.array([x[4] for x in K]);RR=np.array([x[1] for x in K]);TT=np.array([x[2] for x in K]);ff=np.array([x[3][0] for x in K]);c0=V[F].mean(1);N=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
X=np.r_[a,b];Y=np.r_[b,a]
def par(mn):
    e=(lab[a]==lab[b])&(lab[a]>=0);g=sp.coo_matrix((np.ones(e.sum()),(a[e],b[e])),shape=(n,n));m,c=cc(g,False);s=np.bincount(c);return c,s[c]
for it in range(26):
    mn=[4,8,14,24][min(3,it//5)];c,s=par(mn);kc=(s<mn)|(lab<0);by=~kc
    m=kc[X]&by[Y];f=X[m];l=lab[Y[m]];w=s[Y[m]]
    q=np.einsum('nij,nj->ni',RR[l],c0[f])+TT[l];z=q[:,2];v=C[l]-c0[f];cs=(v*N[f]).sum(1)/np.linalg.norm(v,axis=1);ok=(z>.6)&(abs(q[:,0]/z*ff[l])<1950)&(abs(q[:,1]/z*ff[l])<1440)&(cs>-.35 if it<18 else cs>-.1)
    # fotosuz geniş alana yayılma: yalnız ilk halkalar
    if it>9:ok&=lab[f]>=0
    f,l,w,cs=f[ok],l[ok],w[ok],cs[ok];o=np.lexsort((cs,f));f,l=f[o],l[o];u,i=np.unique(f[::-1],return_index=True);lab[u]=l[::-1][i]
    if it%5==4:print(it,(lab<0).mean(),len(np.unique(par(1)[0][lab>=0])),time.time()-t,flush=True)
c,s=par(1);k=s<4;lab[k]=-1;c,s=par(1);u,cid=np.unique(c,return_inverse=True);print('son parça',len(np.unique(cid[lab>=0])),'fotosuz',(lab<0).mean());np.savez('etk2.npz',lab=lab,c=cid)
