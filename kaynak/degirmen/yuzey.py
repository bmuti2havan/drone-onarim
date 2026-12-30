import numpy as np,open3d as o3d,time
from scipy.spatial import cKDTree
from yukle import kameralar
t=time.time();d=np.load('nok.npz');P=d['P'].astype('f8');C=d['C'];m=(abs(P[:,0])<85)&(abs(P[:,1])<80)&(P[:,2]>-6)&(P[:,2]<70);P=P[m];C=C[m]
pc=o3d.geometry.PointCloud(o3d.utility.Vector3dVector(P));pc.colors=o3d.utility.Vector3dVector(C/255.)
pc,i=pc.remove_statistical_outlier(12,2.2);print(len(pc.points),time.time()-t,flush=True)
pc.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(.35,24));P=np.asarray(pc.points);N=np.asarray(pc.normals).copy()
K=kameralar();cc=np.array([k[4] for k in K]);R=np.array([k[1] for k in K]);T=np.array([k[2] for k in K]);F=np.array([k[3][0] for k in K])
tr=cKDTree(cc);vote=np.zeros(len(P));NN=48
for a in range(0,len(P),200000):
    p=P[a:a+200000];n=N[a:a+200000];D,J=tr.query(p,k=NN)
    for k in range(NN):
        j=J[:,k];q=np.einsum('nij,nj->ni',R[j],p)+T[j];z=q[:,2];ok=(z>.3)&(abs(q[:,0]/z)<2048/F[j]*.98)&(abs(q[:,1]/z)<1536/F[j]*.98)
        v=cc[j]-p;L=np.linalg.norm(v,axis=1);cs=(v*n).sum(1)/L;vote[a:a+len(p)]+=np.where(ok&(abs(cs)>.12),np.sign(cs)*abs(cs)/np.maximum(L,1.5)**2,0)
N[vote<0]*=-1;pc.normals=o3d.utility.Vector3dVector(N);print('oy yok',(vote==0).mean(),time.time()-t,flush=True)
o3d.io.write_point_cloud('nok.ply',pc)
