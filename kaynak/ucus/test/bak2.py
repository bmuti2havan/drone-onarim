# bak2.py çıktı.jpg  "enxboy|sorgu|js;;js..." ...   js içinde 'T sn' -> simülasyonu ilerlet
import sys,time,io
from playwright.sync_api import sync_playwright
from PIL import Image
I=[]
import hashlib,os,subprocess
os.makedirs('/tmp/hk',exist_ok=True)
def hel(r):
    if os.environ.get("KES"):return r.abort()
    u=r.request.url;f='/tmp/hk/'+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(f):(subprocess.run(['curl','-s','--retry','3','-o',f+str(os.getpid()),u]),os.replace(f+str(os.getpid()),f))
    r.fulfill(body=open(f,'rb').read(),headers={'access-control-allow-origin':'*','content-type':'application/json' if u.endswith('json') else 'application/octet-stream'})
import glob,re,math,numpy as np
D='/tmp/claude-tool-results/b0cd78bb-f84e-5d40-9f42-2f27117f6189/'
def yon(route):
    u=route.request.url
    try:
        if 'titiler' in u:
            m=re.search(r'bbox/([-\d.]+),([-\d.]+),([-\d.]+),([-\d.]+)/(\d+)x',u);a,b,c,d,n=[float(v) for v in m.groups()];im=yon.B;W=im.width;f=lambda lo,la:((lo-30.5312)/.0156*W,(36.5137-la)/.0134*W)
            x0,y0=f(a,d);x1,y1=f(c,b);o=im.crop((int(x0),int(y0),max(int(x0)+1,int(x1)),max(int(y0)+1,int(y1)))).resize((int(n),int(n)),Image.BICUBIC)
            A=np.array(o.convert('RGBA'));A[...,3]=np.where(A[...,:3].sum(-1)<14,0,255)
            q=io.BytesIO();web='.webp' in u;(Image.fromarray(A) if web else o.convert('RGB')).save(q,'WEBP' if web else 'JPEG');return route.fulfill(body=q.getvalue(),headers={'access-control-allow-origin':'*','content-type':'image/webp' if web else 'image/jpeg'})
        if 'terrarium' in u:
            z,x,y=map(int,re.search(r'(\d+)/(\d+)/(\d+)\.png',u).groups());n=2**z;xs=(x+np.arange(256)/256)/n*360-180;ys=np.degrees(np.arctan(np.sinh(np.pi*(1-2*(y+np.arange(256)/256)/n))));X=(xs-30.53795)*111320*.8038;Y=-(ys-36.50655)*111132;X,Z=np.meshgrid(X,Y);d=-(X+.75*Z-60)/1.25
            e=(X*0+115+3*np.sin(X/300)) if abs(xs[0]-30.05)<.5 and ys[0]>50 else np.where(d<0,0,2+d*.02+np.clip(d-500,0,None)*.28*(1+.6*np.sin(X/700)*np.cos(Z/900)));v=e+32768;A=np.stack([v//256,v%256,(v*256)%256],-1).astype('u1');q=io.BytesIO();Image.fromarray(A).save(q,'PNG');return route.fulfill(body=q.getvalue(),headers={'access-control-allow-origin':'*','content-type':'image/png'})
        if u.endswith('/planet'):return route.fulfill(json={'tiles':['https://tiles.openfreemap.org/planet/x/{z}/{x}/{y}.pbf']},headers={'access-control-allow-origin':'*'})
        if u.endswith('.pbf'):
            a=u.split('/');return route.fulfill(body=open(f"/tmp/vt/{a[-2]}_{a[-1]}",'rb').read(),headers={'access-control-allow-origin':'*'})
    except Exception as e:print('YOL',u[:90],e)
    route.abort()
from PIL import ImageDraw
yon.B=Image.new('RGB',(2400,2400),(150,140,110));_d=ImageDraw.Draw(yon.B);_K=(math.cos(math.radians(36.50655))*111320);_x=lambda x:((30.53795+x/_K)-30.5312)/.0156*2400
_z=lambda z:(36.5137-(36.50655-z/111132))/.0134*2400
for i in range(-700,700,50):
    _d.line([_x(i),0,_x(i),2400],fill=(90,90,90),width=2);_d.line([0,_z(i),2400,_z(i)],fill=(90,90,90),width=2)
_d.rectangle([_x(-20),_z(-120),_x(20),_z(-100)],fill=(230,30,30));_d.rectangle([_x(100),_z(-10),_x(120),_z(10)],fill=(30,60,230))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
    for a in sys.argv[2:]:
        d,q,j=a.split('|',2);w,h=map(int,d.split('x'));g=b.new_page(viewport={'width':w,'height':h},is_mobile=w<h or h<450,has_touch=w<h or h<450) if False else b.new_context(viewport={'width':w,'height':h},has_touch=w<h or h<450,is_mobile=w<h or h<450).new_page();g.set_default_timeout(300000)
        g.route('**/kartta.hel.fi/**',hel);g.route(re.compile('titiler|terrarium|openfreemap|openaerial'),yon)
        g.on('pageerror',lambda e:print('HATA',str(e)[:700]));g.on('console',lambda m:(m.type=='error' or 'shader' in m.text.lower()) and print('K',m.text[:900]))
        g.add_init_script("window.requestAnimationFrame=(f=>c=>window.DURDU&&window.__s&&c===__s.kare?0:f(c))(window.requestAnimationFrame.bind(window));localStorage.setItem('ucus',JSON.stringify({gor:window.name||(location.search.includes('q=1')?'yuksek':'dusuk')}))")
        t=time.time();g.goto('http://localhost:8140/ucus/'+q);g.wait_for_function('window.__s',timeout=300000);g.evaluate("window.DURDU=1;0")
        g.evaluate("window.ILER=(s,f)=>{const e=__s.R.render;const G=__s;const gz=G.ciz;for(let i=0;i<s*30;i++){f&&f(G.u(),i/30);__s.R.render=()=>{};G.tik(1/30)}__s.R.render=e;G.tik(1/60)}")
        for k in j.split(';;'):
            if k=='S':I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
            elif k:
                r=g.evaluate(k);r is not None and print(r)
        print(d,q,round(time.time()-t,1));g.context.close()
    b.close()
W=Image.new('RGB',(sum(i.width+10 for i in I),max(i.height for i in I)),'#777');x=0
for i in I:W.paste(i,(x,0));x+=i.width+10
W.save(sys.argv[1],quality=90);print(W.size)
