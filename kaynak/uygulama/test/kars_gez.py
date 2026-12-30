import io
from playwright.sync_api import sync_playwright
from PIL import Image
U='http://localhost:8140/'
ac=lambda g,e:g.evaluate("(e)=>{const b=document.createElement('button');b.dataset.e=e;document.body.append(b);b.click();b.remove()}",e)
with sync_playwright() as p:
    b=p.chromium.launch();S=[]
    def yeni(w=390,h=844,**k):
        c=b.new_context(viewport={'width':w,'height':h},locale='tr-TR',**k);g=c.new_page();g.on('pageerror',lambda e:print('HATA',e));return c,g
    kar=lambda g:g.locator('.kars').count()
    c,g=yeni(is_mobile=True,has_touch=True);g.goto(U);g.wait_for_timeout(900);print('ilk giriş',kar(g)==1)
    g.locator('.kr-n button').nth(1).tap();g.wait_for_timeout(1000);print('dokun',g.inner_text('.kr-i h2'))
    g.locator('.kr-d .ana').tap();g.wait_for_timeout(500);print('girdi',g.evaluate('D?.m') if False else g.inner_text('h1'),g.url)
    ac(g,'modelSec|fpv6');g.wait_for_timeout(500);ac(g,'basla|fpv6|govde');g.wait_for_timeout(500);d=g.locator('dialog [data-git]');d.count() and d.click();g.wait_for_timeout(300);g.locator('.is-alt .ana').click();g.wait_for_timeout(300);u=g.url
    g.reload();g.wait_for_timeout(800);print('adımda yenile, araya girmez',kar(g)==0,g.url==u)
    g2=c.new_page();g2.goto(U);g2.wait_for_timeout(1000);print('yeniden açınca',kar(g2)==1,g2.inner_text('.kr-i').replace('\n',' '));S.append(g2.screenshot())
    g2.locator('.kr-d .ana').tap();g2.wait_for_timeout(500);print('devam',g2.url)
    g3=c.new_page();g3.goto(U+'?fpv');g3.wait_for_timeout(700);print('?fpv doğrudan',kar(g3)==0);
    ac(g3,'model');g3.wait_for_timeout(600);print('değiştir',kar(g3)==1,g3.locator('.kr-b .geri').count());S.append(g3.screenshot())
    g4=c.new_page();g4.goto(U+'#ariza');g4.wait_for_timeout(700);print('#ariza',kar(g4)==1);c.close()
    for w,h,k in[(390,844,{'color_scheme':'dark'}),(360,640,{}),(320,568,{}),(844,390,{}),(768,1024,{})]:
        c,g=yeni(w,h,**k);g.goto(U);g.wait_for_timeout(1000);print(w,h,g.evaluate('[document.documentElement.scrollHeight,document.documentElement.scrollWidth,getComputedStyle(document.querySelector(".kr-o")).height]'));S.append(g.screenshot());c.close()
    I=[Image.open(io.BytesIO(x)).convert('RGB') for x in S];W=Image.new('RGB',(sum(i.width+10 for i in I),1024),'#777');x=0
    for i in I:W.paste(i,(x,0));x+=i.width+10
    W.save('/tmp/k.png');b.close()
