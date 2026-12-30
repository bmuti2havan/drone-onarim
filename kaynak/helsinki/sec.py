import json,sys,subprocess,os
from concurrent.futures import ThreadPoolExecutor
sys.setrecursionlimit(10000);K=json.load(open('agac.json'));f=lambda d:.45 if d<75 else max(1.2,.02*max(0,d-250));n=0;L=[]
def g(o):
    global n
    if o['u']:o['i']=n;n+=1;L.append((o['i'],o['u']))
    if o['g']>f(o['d']):
        for c in o['c']:g(c)
g(K);json.dump(K,open('secili.json','w'));json.dump(L,open('liste.json','w'))
ES=json.load(open('eski/es.json'))
def al(x):
    p=f'ham/{x[0]}.b3dm'
    if x[1] in ES and not os.path.exists(p):os.link(f'eski/ham/{ES[x[1]]}.b3dm',p)
    for k in range(6):
        if os.path.exists(p) and open(p,'rb').read(4)==b'b3dm':return 1
        subprocess.run(['curl','-s','-f','--max-time','90','-o',p,x[1]])
    print('YOK',x);return 0
with ThreadPoolExecutor(14) as e:print(len(L),sum(e.map(al,L)))
