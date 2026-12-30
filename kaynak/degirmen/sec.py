import numpy as np,scipy.sparse as sp,time
from scipy.sparse.csgraph import connected_components as cc
t=time.time();A=np.load('son.npz');V,F=A['V'],A['F'];n=len(F);nj=1882
L=np.load('liste.npz');key=L['f'].astype('i8')*nj+L['j'];o=np.argsort(key);key=key[o];sk=L['s'][o].astype('f4')/250;del L,o
def puan(f,j):
    k=f.astype('i8')*nj+j;i=np.searchsorted(key,k);i[i>=len(key)]=0;return np.where((key[i]==k)&(j>=0),sk[i],-9.)
E=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1);f=np.tile(np.arange(n),3);k=E[:,0].astype('i8')*len(V)+E[:,1];o=np.argsort(k,kind='stable');k=k[o];f=f[o];q=np.where(k[1:]==k[:-1])[0];a,b=f[q],f[q+1]
nb=np.full((n,3),-1,'i4');say=np.zeros(n,'i4')
for x,y in((a,b),(b,a)):
    o=np.argsort(x,kind='stable');x=x[o];y=y[o];s=np.r_[0,np.cumsum(np.bincount(x,minlength=n))];r=np.arange(len(x))-s[x]+say[x];ok=r<3;nb[x[ok],r[ok]]=y[ok];say+=np.bincount(x,minlength=n)
P=np.load('puan.npz');S,J=P['S'],P['J'].astype('i4');best=J[np.arange(n),S.argmax(1)];bs=np.maximum(S.max(1),1e-3);lab=best.copy();r=np.random.default_rng(1);ar=np.arange(n)
for lam in (.15,.3,.45,.6):
  for it in range(45):
    C=np.concatenate([lab[:,None],np.where(nb>=0,lab[nb],-1),best[:,None]],1);N=np.where(nb>=0,lab[nb],-5)
    G=np.stack([puan(ar,C[:,i])/bs+lam*(N==C[:,[i]]).sum(1)+(0.02 if i==0 else 0) for i in range(5)],1);y=C[ar,G.argmax(1)];h=r.random(n)<.55;h&=(best>=0);lab[h]=y[h]
  e=lab[a]==lab[b];g=sp.coo_matrix((np.ones(e.sum()),(a[e],b[e])),shape=(n,n));m,c=cc(g,False);s=np.bincount(c[lab>=0]);s=s[s>0];print(lam,'parça',len(s),'<6:',(s<6).sum(),s[s<6].sum(),'foto',len(np.unique(lab)),'puan',(puan(ar,lab)/bs)[lab>=0].mean(),time.time()-t,flush=True)
np.savez('etk.npz',lab=lab,c=c);np.savez('kom.npz',a=a,b=b)
