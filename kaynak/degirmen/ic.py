import open3d as o3d,numpy as np,time,sys,os
from scipy.spatial import cKDTree
t=time.time();X=[-39,-19,0,21,45];i=int(sys.argv[1])
pc=o3d.io.read_point_cloud('nok.ply');P=np.asarray(pc.points);m=(P[:,0]>X[i]-2)&(P[:,0]<X[i+1]+2)&(P[:,1]>-37)&(P[:,1]<28);pc=pc.select_by_index(np.where(m)[0]);del P;print(i,len(pc.points),flush=True)
m,d=o3d.geometry.TriangleMesh.create_from_point_cloud_poisson(pc,depth=11,linear_fit=False,n_threads=2);d=np.asarray(d)
V=np.asarray(m.vertices);F=np.asarray(m.triangles);T=cKDTree(np.asarray(pc.points));D,_=T.query(V,k=6,workers=2)
print(m,time.time()-t,np.percentile(D[:,5],[50,80,90,95]),flush=True)
c=V[F].mean(1);nz=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);yt=np.abs(nz[:,2])>.75*np.linalg.norm(nz,axis=1);k=(c[:,0]>=X[i])&(c[:,0]<X[i+1])&(D[F].max(1)[:,3]<np.where(yt,1.1,.34));F=F[k];u,q=np.unique(F,return_inverse=True)
np.savez(f'ic{i}.npz',V=V[u].astype('f4'),F=q.reshape(-1,3).astype('i4'),Y=yt[k],D=D[u,3].astype('f4'));print(len(u),len(F),flush=True)
