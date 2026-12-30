import numpy as np,json
A=np.load('hazir.npz');V,T,C,F,SY=A['V'],A['T'],A['C'],A['F'],A['SY'];
# drone'un gerçekten bulunduğu yerler boş olmalı
from yukle import kameralar
from scipy.spatial import cKDTree
KM=sorted(kameralar(),key=lambda k:k[0]);KC=np.array([k[4] for k in KM]);YOL=[KC]
for a,b in zip(KC[:-1],KC[1:]):
    d_=np.linalg.norm(b-a)
    if d_<1.6:YOL.append(a+(b-a)*np.linspace(0,1,int(d_/.12)+2)[1:-1,None])
for a,b in (((-23,8,-19.2),(-21.2,7.9,-18)),((-21.2,7.9,-18),(-20.4,7.8,-16.6)),((-20.4,7.8,-16.6),(-19.5,7.8,-15.8)),((37,15.9,-18.4),(33,15.7,-17.8)),((32,15,-15.2),(33.2,15.6,-17.6)),((33.2,15.6,-17.6),(35.5,15.9,-18))):
    a=np.array([a[0],-a[2],a[1]]);b=np.array([b[0],-b[2],b[1]]);YOL.append(a+(b-a)*np.linspace(0,1,20)[:,None])
YOL=np.concatenate(YOL);YT=cKDTree(YOL)
def bosalt(V,F,r=.52):
    q=np.concatenate([V[F],(V[F]+V[np.roll(F,1,1)])/2,V[F].mean(1,keepdims=True)],1);d=YT.query(q.reshape(-1,3),distance_upper_bound=1.,workers=2)[0].reshape(-1,7).min(1);return d>r
bk=bosalt(V,F);print('açılan',(~bk).sum());F=F[bk];SY=SY[bk]
c=V[F].mean(1);cell=np.floor((c[:,0]+105)/75).astype(int)*100+np.floor((c[:,1]+100)/75).astype(int);key=SY.astype(int)*100000+cell
P=np.stack([V[:,0],V[:,2],-V[:,1]],1);out=[];f=open('ag.bin','wb');off=0
lin2=np.clip(C/2.,0,1)
for k in np.unique(key):
    t=F[key==k];u,q=np.unique(t,return_inverse=True);d=dict(sy=int(k//100000) if k>=0 else -1,v=len(u),i=q.size)
    if (SY[key==k][0])<0:d['sy']=-1
    for n,a in(('p',P[u].astype('<f4')),('t',T[u].astype('<f4')),('c',(np.sqrt(lin2[u] if d['sy']>=0 else np.clip(C[u],0,1))*255).round().astype('u1')),('q',q.astype('<u4').ravel())):b=a.tobytes();b+=b'\0'*(-len(b)%4);f.write(b);d[n]=[off,len(b)];off+=len(b)
    out.append(d)
json.dump(out,open('ag.json','w'));print(len(out),off/1e6)
# çarpışma ağı: sadeleştirilmiş
import fast_simplification as fs
S=np.load('son.npz');v,g=S['V'],S['F'];nic=int(S['nic']);a,b=fs.simplify(v,g[:nic],target_reduction=1-230000/nic,agg=4);u,q=np.unique(g[nic:],return_inverse=True);a2,b2=fs.simplify(v[u],q.reshape(-1,3).astype('i4'),target_reduction=.85,agg=3)
W=np.concatenate([a,a2]);G=np.concatenate([b,b2+len(a)]);G=G[bosalt(W,G)]
G=G.astype('<u4');W=np.stack([W[:,0],W[:,2],-W[:,1]],1);W16=np.round(W/.004).clip(-32767,32767).astype('<i2');open('carp.bin','wb').write(np.array([len(W16),len(G)],'<u4').tobytes()+W16.tobytes()+(b'\0\0' if W16.size%2 else b'')+G.tobytes());print('çarpışma',len(W),len(G))
