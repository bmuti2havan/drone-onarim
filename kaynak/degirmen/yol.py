import numpy as np,open3d as o3d
b=open('carp.bin','rb').read();nv,nf=np.frombuffer(b[:8],'<u4');W=np.frombuffer(b[8:8+nv*6],'<i2').reshape(-1,3)*.004;o=8+nv*6;o+=o%4;G=np.frombuffer(b[o:o+nf*12],'<u4').reshape(-1,3)
s=o3d.t.geometry.RaycastingScene();s.add_triangles(o3d.core.Tensor(W.astype('f4')),o3d.core.Tensor(G))
D=lambda p:s.compute_distance(o3d.core.Tensor(np.atleast_2d(p).astype('f4'))).numpy()
def yol(ad,P):
    P=np.array(P,float);m=[]
    for a,b in zip(P[:-1],P[1:]):
        q=a+(b-a)*np.linspace(0,1,30)[:,None];m.append(round(float(D(q).min()),2))
    print(ad,'halka',D(P).round(1),'ara',m)
if __name__=='__main__':
    yol('yon',[(-56,6,-4),(-44,6,-4),(-44,6,6),(-56,6,6),(-56,6,-4)])
    yol('p1',[(-45,3,-3),(-30,7,-14),(-23,8,-19.2),(-21.2,7.9,-18),(-20.4,7.8,-16.6),(-19.5,7.8,-15.8),(-19.3,7.8,-14.8),(-16,7.6,-13),(-14,7.2,-10),(-17.8,7,-8),(-18.1,6.9,-10.6),(-18.6,7.5,-14),(-19.5,7.8,-15.8),(-20.4,7.8,-16.6),(-21.2,7.9,-18),(-26,8,-19)])
    yol('p2',[(46,15,-22),(39,16,-19),(37,15.9,-18.4),(35.5,15.9,-18),(33,15.7,-17.8),(30.8,15.3,-18),(24.3,15.3,-17.4),(17.5,15,-16.3),(13.8,14.9,-14),(13.4,14.9,-11.6),(18.3,14.5,-12.8),(24.5,14.4,-13),(30.3,14.4,-14.2),(32,15,-15.2),(33.2,15.6,-17.6),(35.5,15.9,-18),(39,16,-19)])
    for x in range(-36,24,4):
        z=np.linspace(-9,3,25);y=np.linspace(2,7,11);A=np.array([[x,b,a] for a in z for b in y]);d=D(A);i=d.argmax();print(x,A[i],d[i].round(1),end='; ')
    print();yol('tur',[(55*np.cos(a),30,45*np.sin(a)) for a in np.linspace(np.pi,-np.pi,9)])
