import io
from playwright.sync_api import sync_playwright
from PIL import Image
I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader']);c=b.new_context(viewport={'width':412,'height':880},has_touch=True,is_mobile=True,device_scale_factor=1);g=c.new_page();g.set_default_timeout(400000);g.on('pageerror',lambda e:print('HATA',str(e)[:500]))
    g.add_init_script("window.requestAnimationFrame=(f=>c=>window.DURDU&&window.__s&&c===__s.kare?0:f(c))(window.requestAnimationFrame.bind(window));localStorage.setItem('ucus',JSON.stringify({gor:'oto',v2:1,yar:'ANGLE',hiz:'N',ruz:1}));Element.prototype.requestFullscreen=()=>Promise.reject()")
    g.goto('http://localhost:8140/ucus/?d=mini');g.wait_for_function('window.__s');g.evaluate("window.DURDU=1;0");S=lambda:I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'));S()
    g.evaluate("__s.sec('pencere');__s.EY.basla()");g.wait_for_timeout(400);g.evaluate("__s.tik(1/60)");print(g.evaluate("[document.documentElement.className,document.body.getBoundingClientRect().toJSON()]"))
    # döndürülmüş ekranda sağ çubuğu ileri it: yatay düzende yukarı = ekranda sağa
    r=g.evaluate("(()=>{const r=document.querySelector('#csag').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,r.width]})()");g.mouse.move(r[0],r[1]);g.mouse.down();g.mouse.move(r[0]+40,r[1]);print('ileri',g.evaluate("[__s.kum.sag.x,__s.kum.sag.y]"));g.evaluate("const e=__s.R.render;__s.R.render=()=>{};for(let i=0;i<40;i++)__s.tik(1/30);__s.R.render=e;__s.tik(1/60)");S();g.mouse.up();g.wait_for_timeout(300)
    r=g.evaluate("(()=>{const r=document.querySelector('.dek').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()");g.mouse.click(*r);g.evaluate("__s.tik(1/60)");g.wait_for_timeout(600);g.evaluate("__s.tik(1/60)");S();print('foto',g.evaluate("!document.querySelector('.kr').hidden"))
    c2=b.new_context(viewport={'width':900,'height':412},has_touch=True,is_mobile=True);g=c2.new_page();g.set_default_timeout(400000);g.on('pageerror',lambda e:print('HATA',str(e)[:500]));g.add_init_script("window.requestAnimationFrame=(f=>c=>window.DURDU&&window.__s&&c===__s.kare?0:f(c))(window.requestAnimationFrame.bind(window));localStorage.setItem('ucus',JSON.stringify({gor:'oto',v2:1,yar:'ANGLE',hiz:'N',ruz:1}))")
    for d in('fpv','fpv6'):
        g.goto('http://localhost:8140/ucus/?d='+d);g.wait_for_function('window.__s');g.evaluate("window.DURDU=1;0");
        if d=='fpv':S()
        g.evaluate("""__s.sec('kiris');__s.EY.basla();const u=__s.u(),k=__s.kum;k.g.gazH=-1;__s.EY.arm();u.p.set(-30,4.6,3);u.v.set(9,0,0);k.sol.y=-.2;k.sag.y=.35;k.sag.x=.2;k.sol.id=k.sag.id=9;const e=__s.R.render;__s.R.render=()=>{};for(let i=0;i<14;i++)__s.tik(1/30);__s.R.render=e;__s.tik(1/60);k.sol.ciz();k.sag.ciz()""");S()
    b.close()
W=Image.new('RGB',(412*3+20,880+10+3*422),'#777');x=0
for i in I[:3]:W.paste(i,(x,0));x+=422
for n,i in enumerate(I[3:]):W.paste(i,(0,890+n*422))
W.save('/tmp/o1.jpg',quality=90)
