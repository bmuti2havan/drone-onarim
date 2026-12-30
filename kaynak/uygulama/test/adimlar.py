# verilen planların bütün adımlarını küçük karelerle dizer
import sys,io
from playwright.sync_api import sync_playwright
from PIL import Image
m,js,cik=sys.argv[1],sys.argv[2].split(','),sys.argv[3]
ac=lambda g,e:g.evaluate("(e)=>{const b=document.createElement('button');b.dataset.e=e;document.body.append(b);b.click();b.remove()}",e)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_context(viewport={'width':390,'height':844},locale='tr-TR',is_mobile=True,has_touch=True).new_page();g.goto('http://localhost:8140/?'+m);g.wait_for_timeout(800);G=[]
    for j in js:
        ac(g,f'basla|{m}|{j}');g.wait_for_timeout(300);d=g.locator('dialog [data-git]')
        if d.count():d.click();g.wait_for_timeout(250)
        son=''
        for n in range(200):
            if 'bitis' in g.evaluate('location.hash'):break
            h=g.locator('h1').first.inner_text() if g.locator('h1').count() else ''
            if h!=son:g.wait_for_timeout(900);G.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((312,675)));son=h
            g.locator('.is-alt .ana').click();g.wait_for_timeout(60)
    k=8
    for z in range(0,len(G),k*2):
        P=G[z:z+k*2];W=Image.new('RGB',(k*316,-(-len(P)//k)*680),'#777')
        for i,a in enumerate(P):W.paste(a,(i%k*316,i//k*680))
        W.save(f'{cik}{z//(k*2)}.jpg',quality=85);print(cik,z)
    b.close()
