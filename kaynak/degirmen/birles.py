import numpy as np,fast_simplification as fs,time
from scipy.spatial import cKDTree
from scipy import ndimage as nd
t=time.time();Vs=[];Fs=[];n=0
for i in range(4):
    d=np.load(f's{i}.npz');Vs.append(d['V']);Fs.append(d['F']+n);n+=len(d['V'])
V=np.concatenate(Vs);F=np.concatenate(Fs);P0=np.load('nok.npz')['P'];P=P0;P=P[(abs(P[:,0])<112)&(abs(P[:,1])<107)&(P[:,2]>-7)&(P[:,2]<45)]
def grid(h,yuz,sm):
    nx,ny=int(210/h)+1,int(200/h)+1;ix=np.round((P[:,0]+105)/h).astype(int);iy=np.round((P[:,1]+100)/h).astype(int);k=(ix>=0)&(iy>=0)&(ix<nx)&(iy<ny);c=ix[k]*ny+iy[k];z=P[k,2];o=np.lexsort((z,c));c=c[o];z=z[o];u,s,ct=np.unique(c,return_index=True,return_counts=True);H=np.full(nx*ny,np.nan,'f4');H[u]=z[s+np.minimum((ct*yuz).astype(int),ct-1)];H=H.reshape(nx,ny)
    m=np.isnan(H);far=nd.distance_transform_edt(m,return_distances=True,return_indices=True);H=H[tuple(far[1])];q=nd.median_filter(H,5);H=np.where(abs(H-q)>1.2,q,H);H=nd.median_filter(H,3)
    for _ in range(sm):H=nd.uniform_filter(H,3)
    X,Y=np.meshgrid(np.arange(nx)*h-105,np.arange(ny)*h-100,indexing='ij');a=np.arange(nx*ny).reshape(nx,ny);A,B,C,D=[q.ravel() for q in(a[:-1,:-1],a[1:,:-1],a[1:,1:],a[:-1,1:])];return np.stack([X,Y,H],-1).reshape(-1,3).astype('f4'),np.concatenate([np.stack([A,B,C],1),np.stack([A,C,D],1)]),far[0]*h
W,G,U=grid(.4,.8,1);c=W[G].mean(1);ic=(c[:,0]>-38.9)&(c[:,0]<44.9)&(c[:,1]>-36.9)&(c[:,1]<27.9);A1=(W,G[~ic])
W2,G2,_=grid(.35,.08,3);c=W2[G2].mean(1);e=W2[G2][:,:,2];ic=(c[:,0]>-39.3)&(c[:,0]<45.3)&(c[:,1]>-37.3)&(c[:,1]<28.3)&(np.ptp(e,axis=1)<.7)&(c[:,2]<4.5)
dv=np.full(len(c),0.);dv[ic]=cKDTree(V[::2]).query(c[ic],workers=2)[0];A2=(W2,G2[ic&(dv>.22)])
print(len(F),len(A1[1]),len(A2[1]),time.time()-t)

# uzak halka: 105-190 m
h=1.25;r_=np.maximum(abs(P0[:,0]),abs(P0[:,1]*1.05));Q=P0[(r_>92)&(r_<215)&(P0[:,2]>-12)&(P0[:,2]<34)];nx=int(400/h)+1;ix=np.round((Q[:,0]+200)/h).astype(int);iy=np.round((Q[:,1]+200)/h).astype(int);k=(ix>=0)&(iy>=0)&(ix<nx)&(iy<nx);cc_=ix[k]*nx+iy[k];z=Q[k,2];s_=np.bincount(cc_,z,nx*nx);n_=np.bincount(cc_,minlength=nx*nx);H=np.where(n_>0,s_/np.maximum(n_,1),0).reshape(nx,nx);w=(n_>0).reshape(nx,nx).astype(float)
gx,gy=np.meshgrid(np.arange(nx)*h-200,np.arange(nx)*h-200,indexing='ij');icg=(abs(gx)<104)&(abs(gy)<99);W1=W[:,2].reshape(int(210/.4)+1,-1);ii=np.clip(((gx+105)/.4).round().astype(int),0,W1.shape[0]-1);jj=np.clip(((gy+100)/.4).round().astype(int),0,W1.shape[1]-1);kn=(abs(gx)<104.5)&(abs(gy)<99.5)&~((abs(gx)<100)&(abs(gy)<95));H=np.where(kn,W1[ii,jj],np.where(icg,0,H));w=np.where(kn,3.,np.where(icg,0,w))
a=nd.gaussian_filter(H*w,1.2);b=nd.gaussian_filter(w,1.2);a2=nd.gaussian_filter(H*w,14);b2=nd.gaussian_filter(w,14);uz=a2/np.maximum(b2,1e-6);yk_=np.clip(b*2,0,1);Hf=np.where(b>1e-3,a/np.maximum(b,1e-6),0)*yk_+uz*(1-yk_);Hf[kn]=W1[ii,jj][kn];Hf[icg&~kn]-=3
G3=np.arange(nx*nx).reshape(nx,nx);a_,b_,c_,d_=[q.ravel() for q in(G3[:-1,:-1],G3[1:,:-1],G3[1:,1:],G3[:-1,1:])];F3=np.concatenate([np.stack([a_,b_,c_],1),np.stack([a_,c_,d_],1)]);V3=np.stack([gx,gy,Hf],-1).reshape(-1,3).astype('f4');cg=V3[F3].mean(1);F3=F3[~((abs(cg[:,0])<103.6)&(abs(cg[:,1])<98.6))&(np.hypot(cg[:,0],cg[:,1])<196)]
out=[(V,F),A1,A2,(V3,F3)];VV=[];FF=[];gr=[];n=0
for j,(v,f) in enumerate(out):
    u,q=np.unique(f,return_inverse=True);v=v[u];f=q.reshape(-1,3).astype('i4')
    if j==1:v,f=fs.simplify(v,f,target_reduction=1-190000/len(f),agg=2)
    VV.append(v);FF.append(f+n);n+=len(v);gr+=[len(f)]
np.savez('hep.npz',V=np.concatenate(VV).astype('f4'),F=np.concatenate(FF).astype('i4'),nic=gr[0],gr=gr,n3=gr[3]);print(gr)
