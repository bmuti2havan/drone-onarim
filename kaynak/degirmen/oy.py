import numpy as np,open3d as o3d,time
from yukle import kameralar
from bak import sahne,isin
d=np.load('hep.npz');V,F=d['V'],d['F'];s=sahne([(V,F)]);P=np.load('nok.npz')['P'];P=P[(abs(P[:,0])<90)&(abs(P[:,1])<85)&(P[:,2]>-7)&(P[:,2]<62)][::2];K=kameralar();I=set(l.split()[0] for l in open('interior.txt') if l[0]!='#' and l.strip())
ih=np.zeros(len(F),'i4');de=np.zeros(len(F),'i4');gor=np.zeros(len(F),'i4');w,h,o=512,384,8;t=time.time()
Pt=P.T.astype('f4')
for n,k in enumerate(K):
    if k[0] not in I and n%2:continue
    q=k[1].astype('f4')@Pt+k[2].astype('f4')[:,None];z=q[2];m=(z>.25)&(z<70);q=q[:,m];z=q[2];f,cx,cy=k[3][0],k[3][2],k[3][3];x=(q[0]/z*f+cx)/o;y=(q[1]/z*f+cy)/o;m=(x>=0)&(x<w)&(y>=0)&(y<h);x=x[m].astype('i4');y=y[m].astype('i4');z=z[m]
    Z=np.full(w*h,1e9,'f4');np.minimum.at(Z,y*w+x,z);Z=Z.reshape(h,w)
    # yakınında belirgin daha öndeki nokta varsa bu nokta arkada kalmış sayılır
    M=Z.copy()
    for a in range(-4,5):
        for b in range(-4,5):
            if a or b:M=np.minimum(M,np.roll(Z,(a,b),(0,1)))
    ok=(Z<1e8)&(Z<M*1.06+.05)
    r=isin(k[1],k[2],f,cx,cy,w,h,o);a=s.cast_rays(o3d.core.Tensor(r));T=a['t_hit'].numpy();pid=a['primitive_ids'].numpy();hit=np.isfinite(T)
    v=ok&hit&(T<Z-np.maximum(.65,Z*.045));e=ok&hit&(abs(T-Z)<np.maximum(.3,Z*.015));np.add.at(ih,pid[v],1);np.add.at(de,pid[e],1);np.add.at(gor,pid[hit],1)
    if n%300==0:print(n,time.time()-t,v.sum(),e.sum(),flush=True)
np.savez('oy.npz',ih=ih,de=de,gor=gor);print((ih>0).sum(),(de>0).sum(),(gor>0).sum(),len(F))
