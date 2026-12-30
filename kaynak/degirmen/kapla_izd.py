import numpy as np
def izd(k,X):
    R,t,p=k[1],k[2],k[3];q=X@R.T+t;z=q[:,2];x=q[:,0]/z;y=q[:,1]/z;r=x*x+y*y;d=1+r*(p[4]+r*(p[5]+r*p[8]));return (x*d+2*p[6]*x*y+p[7]*(r+2*x*x))*p[0]+p[2],(y*d+p[6]*(r+2*y*y)+2*p[7]*x*y)*p[1]+p[3],z
