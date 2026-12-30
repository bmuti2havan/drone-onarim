import numpy as np
from yol import D,yol
import heapq
# geçitte en ferah yol: x boyunca (y,z) ızgarası, en dar yer en geniş olsun
X=np.arange(-34,24,1.);Yy=np.arange(1.6,6.2,.4);Z=np.arange(-9,4.1,.5);G=np.array([[[x,y,z] for y in Yy for z in Z] for x in X]);d=D(G.reshape(-1,3)).reshape(len(X),-1)
n=d.shape[1];yz=G[0][:,1:];dd=np.linalg.norm(yz[:,None]-yz[None],axis=2)<=1.12
B=d[0].copy();P=[]
for i in range(1,len(X)):
    m=np.where(dd,B[:,None]+d[i-1][:,None]*.001,-1);j=m.argmax(0);P.append(j);B=np.minimum(B[j],d[i])
k=B.argmax();print('en dar',B[k]);R=[k]
for j in P[::-1]:R.append(j[R[-1]])
R=R[::-1];[print(X[i],yz[R[i]].round(1),d[i,R[i]].round(1),end=' | ') for i in range(0,len(X),4)]
