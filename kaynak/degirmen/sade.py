import numpy as np,fast_simplification as fs,sys,time
t=time.time()
for i in range(4):
    d=np.load(f'ic{i}.npz');V,F=d['V'],d['F']
    v,f=fs.simplify(V,F,target_reduction=.78,agg=4);np.savez(f's{i}.npz',V=v.astype('f4'),F=f.astype('i4'));print(i,len(F),len(f),time.time()-t,flush=True)
