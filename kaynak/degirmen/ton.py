import numpy as np,cv2,scipy.sparse as sp,time
from scipy.sparse.linalg import cg
from scipy.spatial import cKDTree
t=time.time();A=np.load('son.npz');V,F=A['V'],A['F'];U=np.load('uv.npz');UV,SY=U['UV'],U['SY'];c=np.load('etk2.npz')['c'];n=len(F);ns=SY.max()+1
lin=lambda x:np.where(x<.04045,x/12.92,((x+.055)/1.055)**2.4)
ok=SY>=0;fk=np.where(ok)[0];key=c[fk].astype('i8')[:,None]*len(V)+F[fk];uq,inv=np.unique(key,return_inverse=True);inv=inv.reshape(-1,3);m=len(uq);vid=uq%len(V)
uv=np.zeros((m,2),'f4');sy=np.zeros(m,'i2');uv[inv.ravel()]=UV[fk].reshape(-1,2);sy[inv.ravel()]=np.repeat(SY[fk],3)
R=np.zeros((m,3),'f4')
for i in range(ns):
    I=lin(cv2.boxFilter(cv2.imread(f'atlas{i}.png').astype('f4')/255,-1,(9,9))[:,:,::-1]);k=sy==i;x=(uv[k]*4096).astype(int).clip(0,4095);R[k]=I[x[:,1],x[:,0]]
L=np.log(R+.012)
# dikiş çiftleri: aynı köşe, farklı parça
o=np.argsort(vid,kind='stable');v=vid[o];q=np.where(v[1:]==v[:-1])[0];a,b=o[q],o[q+1];E=np.unique(np.sort(np.r_[inv[:,[0,1]],inv[:,[1,2]],inv[:,[2,0]]],1),axis=0);print('köşe',m,'dikiş',len(a),time.time()-t,flush=True)
D=sp.csr_matrix((np.r_[np.ones(len(a)),-np.ones(len(a))],(np.r_[np.arange(len(a))]*1 if 0 else np.r_[np.arange(len(a)),np.arange(len(a))],np.r_[a,b])),shape=(len(a),m))
G=sp.csr_matrix((np.r_[np.ones(len(E)),-np.ones(len(E))],(np.r_[np.arange(len(E)),np.arange(len(E))],np.r_[E[:,0],E[:,1]])),shape=(len(E),m))
M=(D.T@D)*1.+(G.T@G)*6.+sp.eye(m)*.0015;pre=sp.diags(1/M.diagonal());X=np.zeros((m,3),'f4')
d=np.clip(L[b]-L[a],-1.6,1.6)
for ch in range(3):X[:,ch],inf=cg(M.tocsr(),D.T@d[:,ch],rtol=1e-4,maxiter=900,M=pre);print(ch,inf,time.time()-t,flush=True)
g=np.exp(np.clip(X,-1.1,.95));print('dikiş farkı',abs(d).mean(),'→',abs(D@X-d).mean())
# fotosuz: en yakın ölçülmüş noktanın rengi
Q=np.load('nok.npz');P=Q['P'];w=(abs(P[:,0])<115)&(abs(P[:,1])<110);T=cKDTree(P[w]);PC=lin(Q['C'][w]/255.);fy=np.where(~ok)[0];uu,iv=np.unique(F[fy],return_inverse=True);_,j=T.query(V[uu],k=10,workers=2);col=PC[j].mean(1)
# birleşik köşe dizisi
VV=np.concatenate([V[vid],V[uu]]);TT=np.concatenate([uv,np.zeros((len(uu),2),'f4')]);CC=np.concatenate([g,col]);FF=np.zeros((n,3),'i4');FF[fk]=inv;FF[fy]=iv.reshape(-1,3)+m
np.savez('hazir.npz',V=VV.astype('f4'),T=TT,C=CC.astype('f4'),F=FF,SY=SY,nic=A['nic']);print(len(VV),time.time()-t)
