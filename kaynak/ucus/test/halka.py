import sys,io,json,time
from playwright.sync_api import sync_playwright
from PIL import Image
I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
    for y in sys.argv[2:]:
        c=b.new_context(viewport={'width':880,'height':400},has_touch=True,is_mobile=True);g=c.new_page();g.set_default_timeout(500000);g.on('pageerror',lambda e:print('HATA',str(e)[:400]));DIS=[];g.on('request',lambda r:DIS.append(r.url) if 'b3dm' in r.url else 0)
        g.add_init_script("window.requestAnimationFrame=(f=>c=>window.DURDU&&window.__s&&c===__s.kare?0:f(c))(window.requestAnimationFrame.bind(window))")
        t=time.time();g.goto('http://localhost:8140/ucus/?d=mini&u=serbest&y='+y);g.wait_for_function('window.__s');g.evaluate("window.DURDU=1;0");print(y,'acilis',round(time.time()-t,1),g.evaluate("[__s.D.t.stats.loaded,__s.D.t.stats.visible,__s.D.durum()]"),'istek',len(DIS))
        I.append(Image.open(io.BytesIO(g.screenshot())))
        print(g.evaluate("""async()=>{const o=[],s=__s;let a=0;for(let i=0;i<9000&&s.D.durum()<1;i++){s.D.guncel();await new Promise(r=>setTimeout(r,20));const d=s.D.durum();if(d>a+.19){a=d;o.push([+d.toFixed(2),s.D.t.stats.loaded,s.D.t.stats.visible])}}return JSON.stringify([o,s.D.durum(),s.D.t.stats])}"""))
        n0=len(DIS);print('gorunen degisimi',g.evaluate("""()=>{const s=__s,e=s.R.render;let k=0;s.D.t.addEventListener('tile-visibility-change',()=>k++);s.R.render=()=>{};for(let i=0;i<300;i++){s.S.kamY+=.2;s.tik(1/30)}s.R.render=e;return k}"""),'yeni istek',len(DIS)-n0,'tekrar inen',len(DIS)-len(set(DIS)),'dis adres',sum('kartta' in u for u in DIS))
        g.evaluate("__s.u().durum='ucus';__s.u().arm=true;__s.u().v.set(0,0,0);__s.u().p.set(0,45,30);__s.S.kamY=0;__s.tik(1/60);__s.tik(1/60)");I.append(Image.open(io.BytesIO(g.screenshot())))
        c.close()
    b.close()
W=Image.new('RGB',(1770,400*((len(I)+1)//2)))
for i,a in enumerate(I):W.paste(a,(i%2*885,i//2*400))
W.save(sys.argv[1])
