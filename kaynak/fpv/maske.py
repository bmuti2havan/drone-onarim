import cv2,numpy as np,os
from scipy import ndimage as nd
os.makedirs('r',exist_ok=True)
def yaz(a,bgr,m,ad=None,enb=900,yum=1.2):
    m=nd.binary_fill_holes(m>0);l,n=nd.label(m)
    s=nd.sum(m,l,range(1,n+1));m=l==(1+int(np.argmax(s)))
    m=cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8));A=cv2.GaussianBlur(m.astype(np.float32),(0,0),yum)
    ys,xs=np.where(A>.05);p=6;y0,y1,x0,x1=max(0,ys.min()-p),ys.max()+p,max(0,xs.min()-p),xs.max()+p
    o=np.dstack([bgr,(A*255).astype(np.uint8)])[y0:y1,x0:x1];h,w=o.shape[:2];k=min(1,enb/max(h,w))
    if k<1:o=cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'r/{ad or a}.png',o);return x0,y0,k
def isn(a,t=110,**k):
    b=cv2.imread(f'sr/{a}.png');m=cv2.imread(f'kes/{a}.png',-1)[...,3]>t;return yaz(a,b,m,**k)
def renk(a,t=26,kap=5,**k):
    b=cv2.imread(f'sr/{a}.png');L=cv2.cvtColor(b,cv2.COLOR_BGR2LAB).astype(np.float32);bg=np.median(np.r_[L[:8].reshape(-1,3),L[-8:].reshape(-1,3),L[:,:8].reshape(-1,3),L[:,-8:].reshape(-1,3)],0)
    m=(np.linalg.norm(L-bg,axis=2)>t).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((kap,kap),np.uint8));return yaz(a,b,m,**k)
def poly(a,P,**k):
    b=cv2.imread(f'sr/{a}.png');h,w=b.shape[:2];m=np.zeros((h,w),np.uint8)
    for q in P:cv2.fillPoly(m,[np.array(q,np.int32)],1)
    return yaz(a,b,m,**k)
