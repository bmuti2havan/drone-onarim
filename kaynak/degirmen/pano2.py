import numpy as np,cv2
d=np.load('pano.npz');P=d['P'].astype('f4');ok=cv2.erode(d['ok'].astype('u1'),np.ones((7,7)))>0;H,W=ok.shape;hz=H//2
P=np.where(ok[...,None],P,0)
up=slice(0,hz-4);lum=P[up].sum(-1)
# ince direkler: gökyüzünde yatay kapama
def kapa(x,w):
    p=np.concatenate([x[:,-64:],x,x[:,:64]],1);return cv2.morphologyEx(p,cv2.MORPH_CLOSE,np.ones((1,w),'u1'))[:,64:-64]
C=np.stack([kapa(P[up][...,i],33) for i in range(3)],-1);yk=(np.arange(hz-4)[:,None]);ust=hz-4-yk
dr=(C.sum(-1)-lum)>.05*C.sum(-1);sut=(dr[hz-110:hz-50].mean(0)>.35);sut=cv2.dilate(sut.astype('u1')[None],np.ones((1,9)))[0]>0
P[up]=np.where(((ust>46)|sut[None,:])[...,None],C,P[up]);
S=P[up].copy();gk=np.stack([cv2.GaussianBlur(np.concatenate([S[:,-256:,i]*1,S[...,i],S[:,:256,i]],1),(0,0),9)[:,256:-256] for i in range(3)],-1);wk=cv2.GaussianBlur(np.concatenate([ok[up][:,-256:],ok[up],ok[up][:,:256]],1).astype('f4'),(0,0),9)[:,256:-256];g=gk/np.maximum(wk,1e-3)[...,None];P[up]=np.where(((ust>60)&(wk>.6))[...,None],g,P[up])
# dikey tamamlama
def doldur(P,ok):
    q=P*ok[...,None];w=ok.astype('f4');L=[(q,w)]
    while min(q.shape[:2])>2:q=cv2.resize(q,(q.shape[1]//2,q.shape[0]//2),interpolation=cv2.INTER_AREA);w=cv2.resize(w,(q.shape[1],q.shape[0]),interpolation=cv2.INTER_AREA);L.append((q,w))
    r=L[-1][0]/np.maximum(L[-1][1],1e-4)[...,None]
    for q,w in L[::-1][1:]:
        r=cv2.resize(r,(q.shape[1],q.shape[0]),interpolation=cv2.INTER_CUBIC);a=np.clip(w*1.5,0,1)[...,None];r=q/np.maximum(w,1e-4)[...,None]*a+r*(1-a)
    return r
zen=np.array([.62,.36,.17],'f4') # BGR doğrusal koyu mavi
ok2=ok.copy();P2=P.copy();P2[:40]=zen;ok2[:40]=1;R=doldur(np.maximum(P2,0),ok2);R[up]=np.where(ok[up][...,None],R[up],cv2.GaussianBlur(R[up],(0,0),14))
o=np.where(R<.0031308,R*12.92,1.055*np.maximum(R,1e-5)**(1/2.4)-.055)*255;o+=np.random.default_rng(0).normal(0,.6,o.shape[:2])[...,None];o=o.clip(0,255).astype('u1');cv2.imwrite('gok.png',o);cv2.imwrite('pano1.jpg',cv2.resize(o,(2048,1024))[:800])
B=np.concatenate([R[:,-512:],R,R[:,:512]],1);b=np.stack([cv2.GaussianBlur(B[...,i],(0,0),60) for i in range(3)],-1)[:,512:-512];e=(ust[:,0]/H*180)[:,None,None];ss=lambda a,b_,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b_-a),0,1))
k=ss(4,11,e);R[up]=R[up]*(1-k)+b[up]*k;z=ss(8,88,e)*.8;R[up]=R[up]*(1-z)+zen*z
o=np.where(R<.0031308,R*12.92,1.055*np.maximum(R,1e-5)**(1/2.4)-.055)*255;o+=np.random.default_rng(0).normal(0,.7,o.shape[:2])[...,None];o=o.clip(0,255).astype('u1');cv2.imwrite('gok.webp',o,[cv2.IMWRITE_WEBP_QUALITY,84]);cv2.imwrite('pano1.jpg',cv2.resize(o,(1024,512))[:330])
