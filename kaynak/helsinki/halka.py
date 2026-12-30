import json,os,math,sys
sys.setrecursionlimit(9999);K=json.load(open('secili.json'));KX=111320*math.cos(math.radians(60.166));KY=111400;Y=dict(katedral=(60.16955,24.95225),santral=(60.18640,24.97080),kale=(60.14330,24.98420))
def ic(o,la,lo,R):
    w,s,e,n=[math.degrees(x) for x in o['r'][:4]];return max((w-lo)*KX,(lo-e)*KX,(s-la)*KY,(la-n)*KY)<R
def say(la,lo,H):
    A=set();T=[0]
    def g(o):
        q=any(ic(o,la,lo,R) and o['g']>gg for R,gg in H);c=[k for k in o['c'] if 'i' in k or k['u'] is None or 1]
        c=[k for k in o['c'] if 'i' in k or k['u'] is None];ok=len(c)==len(o['c']) and c
        if q and ok:
            for k in c:g(k)
        elif 'i' in o:A.add(o['i'])
    g(K);return A
for ad,(la,lo) in Y.items():
    on=set()
    for H in ([(4000,45)],[(4000,45),(160,1.3)],[(4000,45),(160,1.3),(90,.5)],[(4000,45),(160,1.3),(90,.5),(350,3)],[(4000,45),(160,1.3),(90,.5),(350,3),(800,8)],[(4000,45),(160,1.3),(90,.5),(350,1.5),(800,5),(1600,14)],[(4000,30),(160,1.3),(90,.5),(600,1.5),(1200,6),(2500,14)]):
        a=say(la,lo,H);print(ad,H[-1],'görünen',len(a),'yeni MB',round(sum(os.path.getsize(f'cik/{i}.b3dm') for i in a-on)/1e6,1),'toplam',round(sum(os.path.getsize(f'cik/{i}.b3dm') for i in a)/1e6,1));on|=a
