import numpy as np
def kameralar():
    C={}
    for l in open('cameras.txt'):
        if l[0]!='#' and l.strip():
            a=l.split();C[int(a[0])]=np.array(a[4:],float)
    K=[]
    for l in open('images.txt'):
        if l[0]=='#' or not l.strip():continue
        a=l.split();w,x,y,z=map(float,a[1:5]);t=np.array(a[5:8],float)
        R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
        K.append((a[9],R,t,C[int(a[8])],-R.T@t))
    return K
