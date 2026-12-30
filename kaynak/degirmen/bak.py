import numpy as np,open3d as o3d,sys
from PIL import Image
from yukle import kameralar
from scipy.spatial import cKDTree
def sahne(L):
    s=o3d.t.geometry.RaycastingScene()
    for V,F in L:s.add_triangles(o3d.core.Tensor(V.astype('f4')),o3d.core.Tensor(F.astype('u4')))
    return s
def isin(R,t,fx,cx,cy,w,h,o):
    u,v=np.meshgrid((np.arange(w)+.5)*o,(np.arange(h)+.5)*o);d=np.stack([(u-cx)/fx,(v-cy)/fx,np.ones_like(u)],-1)@R;c=-R.T@t;return np.concatenate([np.broadcast_to(c,d.shape),d],-1).astype('f4')
if __name__=='__main__':
    L=[(lambda d:(d['V'],d['F']))(np.load(f)) for f in sys.argv[2].split(',')];s=sahne(L);K=kameralar();O=[]
    for n in sys.argv[3:]:
        k=next(k for k in K if '_'+n+'_' in k[0] or k[0].startswith(n));r=isin(k[1],k[2],k[3][0],k[3][2],k[3][3],512,384,8);a=s.cast_rays(o3d.core.Tensor(r));N=a['primitive_normals'].numpy();T=a['t_hit'].numpy();c=np.abs((N*r[...,3:]/np.linalg.norm(r[...,3:],axis=-1,keepdims=True)).sum(-1));g=np.where(np.isfinite(T),40+200*c,0).astype('u1')
        O.append(np.vstack([np.array(Image.open('foto/'+k[0][:-4]+'.jpg').resize((512,384))),np.repeat(g[...,None],3,2)]))
    Image.fromarray(np.hstack(O)).save(sys.argv[1])
