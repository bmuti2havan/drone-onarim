# kam.py çıktı sorgu "x,y,z,yon,egim" ...
import sys,time,io
from playwright.sync_api import sync_playwright
from PIL import Image
I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader']);g=b.new_context(viewport={'width':960,'height':440}).new_page();g.set_default_timeout(400000);g.on('pageerror',lambda e:print('HATA',str(e)[:500]));g.on('console',lambda m:m.type=='error' and print('K',m.text[:500]))
    g.add_init_script("window.requestAnimationFrame=(f=>c=>window.DURDU?0:f(c))(window.requestAnimationFrame.bind(window));localStorage.setItem('ucus',JSON.stringify({gor:'yuksek',v2:1,yar:'ANGLE',hiz:'N',ruz:0}))")
    g.goto('http://localhost:8140/ucus/'+sys.argv[2]);g.wait_for_function('window.__s');g.evaluate("window.DURDU=1;0");g.evaluate("__s.D.keskin()")
    for a in sys.argv[3:]:
        x,y,z,yon,eg=map(float,a.split(','));g.evaluate("""([x,y,z,yon,eg])=>{const s=__s,u=s.u();u.sifirla(u.p.clone().set(x,y,z),yon*Math.PI/180);if(u.c.tip==='dji'){u.durum='ucus';u.m=.6;u.arm=true}s.S.kamY=yon*Math.PI/180;s.S.gim=s.S.gimH=eg*Math.PI/180;const e=s.R.render;s.tik(1/60);s.tik(1/60)}""",[x,y,z,yon,eg]);I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    print(g.evaluate("[__s.R.info.render.calls,__s.R.info.render.triangles]"));b.close()
n=len(I);W=Image.new('RGB',(960*2,440*((n+1)//2)))
for i,m in enumerate(I):W.paste(m,(i%2*960,i//2*440))
W.save(sys.argv[1],quality=88)
