# kam.py çıktı sorgu "x,y,z,yon,egim" ...
import sys,time,io
from playwright.sync_api import sync_playwright
from PIL import Image
I=[]
import hashlib,os,subprocess
os.makedirs('/tmp/hk',exist_ok=True)
def yol(r):
    if os.environ.get("KES"):return r.abort()
    u=r.request.url;f='/tmp/hk/'+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(f):(subprocess.run(['curl','-s','--retry','3','-o',f+str(os.getpid()),u]),os.replace(f+str(os.getpid()),f))
    r.fulfill(body=open(f,'rb').read(),headers={'access-control-allow-origin':'*','content-type':'application/json' if u.endswith('json') else 'application/octet-stream'})
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader']);g=b.new_context(viewport={'width':960,'height':440}).new_page();g.set_default_timeout(400000);g.route('**/kartta.hel.fi/**',yol);g.on('pageerror',lambda e:print('HATA',str(e)[:500]));g.on('console',lambda m:m.type=='error' and print('K',m.text[:500]))
    g.add_init_script("window.requestAnimationFrame=(f=>c=>window.DURDU&&window.__s&&c===__s.kare?0:f(c))(window.requestAnimationFrame.bind(window));localStorage.setItem('ucus',JSON.stringify({gor:'yuksek',v2:1,yar:'ANGLE',hiz:'N',ruz:0}))")
    g.goto('http://localhost:8140/ucus/'+sys.argv[2]);g.wait_for_function('window.__s');g.evaluate("window.DURDU=1;0");g.evaluate("__s.D.keskin()");'y=' in sys.argv[2] and print('zemin',g.evaluate("(()=>{const o=[];for(let z=-60;z<=60;z+=20){const r=[];for(let x=-60;x<=60;x+=20)r.push(+__s.yer(x,z,150).toFixed(1));o.push(r.join(' '))}return o.join(' / ')})()"));HZ='hel' if 'y=' in sys.argv[2] else ''
    for a in sys.argv[3:]:
        x,y,z,yon,eg=map(float,a.split(','));g.evaluate("""([x,y,z,yon,eg])=>{const s=__s,u=s.u();u.sifirla(u.p.clone().set(x,y,z),yon*Math.PI/180);if(u.c.tip==='dji'){u.durum='ucus';u.m=.6;u.arm=true}s.S.kamY=yon*Math.PI/180;s.S.gim=s.S.gimH=eg*Math.PI/180;const e=s.R.render;s.tik(1/60);s.tik(1/60)}""",[x,y,z,yon,eg]);HZ and (g.evaluate("async()=>{const s=__s,e=s.R.render;s.R.render=()=>{};for(let i=0;i<2500;i++){s.S.dur=1;s.tik(1/60);await new Promise(r=>setTimeout(r,50));const t=s.D.t.stats;if(i>25&&(window.TUM?s.D.durum()>=1:t.downloading+t.parsing+t.queued===0))break}s.S.dur=0;s.R.render=e;s.tik(1/60)}"),print(g.evaluate("[JSON.stringify(__s.D.t.stats),__s.u().p.toArray(),__s.D.t.lruCache.cachedBytes/1e6]")));I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    'y=' in sys.argv[2] and print('deniz',g.evaluate("[[0,520],[60,700],[-600,900],[300,600],[0,250],[600,100]].map(([x,z])=>[x,z,+__s.yer(x,z,150).toFixed(2)])"),'tur',g.evaluate("(()=>{const L=__s.YR.tur.h,V=__s.kam.position.constructor;return L.map((a,i)=>{const b=L[(i+1)%8],p=new V(...a),q=new V(...b).sub(p),m=q.length();return [a[1]-+__s.yer(a[0],a[2],150).toFixed(0),__s.isin(p,q.multiplyScalar(1/m),m).toFixed(0)]})})()"));print(g.evaluate("[__s.R.info.render.calls,__s.R.info.render.triangles]"));b.close()
n=len(I);W=Image.new('RGB',(960*2,440*((n+1)//2)))
for i,m in enumerate(I):W.paste(m,(i%2*960,i//2*440))
W.save(sys.argv[1],quality=88)
