import json,subprocess,math,sys
B='https://kartta.hel.fi/3d/mesh/Helsinki_2024/'
def al(u):return json.loads(subprocess.run(['curl','-s','--retry','3',B+u],capture_output=True).stdout)
def reg(b):
    if 'region' in b:
        w,s,e,n,a,c=b['region'];return [round(math.degrees(x),4) for x in(w,s,e,n)]+[round(a),round(c)]
    return b
n=0
def gez(t,b,d,mx):
    global n
    for c in t.get('children',[]):
        k=c.get('content',{});u=k.get('uri') or k.get('url')
        if d<=mx:print(' '*d,u,round(c.get('geometricError',-1),2),c.get('refine'),str(reg(c['boundingVolume']))[:170],'çocuk',len(c.get('children',[])))
        gez(c,b,d+1,mx)
T=al('tileset.json');gez(T['root'],'',1,3)
