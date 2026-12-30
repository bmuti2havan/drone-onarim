import numpy as np,open3d as o3d,sys,cv2
from yukle import kameralar
from bak import sahne,isin
A=np.load('son.npz');V,F=A['V'],A['F'];U=np.load('uv.npz');UV,SY=U['UV'],U['SY'];s=sahne([(V,F)]);K=kameralar();n=SY.max()+1;AT=[cv2.imread(f'atlas{i}.png') for i in range(n)];O=[]
def ciz(R,t,f,w=640,h=480,fo=None):
    o=4096/w;r=isin(R,t,f,2048,1536,w,h,o);a=s.cast_rays(o3d.core.Tensor(r));p=a['primitive_ids'].numpy();hit=p<len(F);b=a['primitive_uvs'].numpy();I=np.full((h,w,3),(200,170,140),'u1');q=p[hit];bb=b[hit];uv=UV[q,0]*(1-bb.sum(1,keepdims=True))+UV[q,1]*bb[:,:1]+UV[q,2]*bb[:,1:];c=np.zeros((len(q),3),'u1')
    for i in range(n):
        m=SY[q]==i;x=(uv[m]*4096).astype(int).clip(0,4095);c[m]=AT[i][x[:,1],x[:,0]]
    c[SY[q]<0]=(255,0,255);I[hit]=c;return I
for n_ in sys.argv[2:]:
    n_,dx,dy,dz=(n_.split(',')+['0','0','0'])[:4];k=next(k for k in K if k[0].startswith('DJI_20261011'+n_));t=k[2]-np.array([float(dx),float(dy),float(dz)]);O.append(np.vstack([cv2.resize(cv2.imread('foto/'+k[0][:-4]+'.jpg'),(640,480)),ciz(k[1],t,k[3][0]*.8)]))
cv2.imwrite(sys.argv[1],np.hstack(O))
