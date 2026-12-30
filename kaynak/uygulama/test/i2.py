# Tamir ekranı, takıldım, soru ve sonuç
import asyncio,io
from playwright.async_api import async_playwright
from PIL import Image
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':1500},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='tr-TR');g=await c.new_page();G=[]
        async def S(ad,w=500):
            await g.wait_for_timeout(w);im=Image.open(io.BytesIO(await g.screenshot())).convert('RGB');G.append((ad,im))
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(700);await g.tap('[data-e="modelSec|mini"]');await g.wait_for_timeout(300)
        await g.evaluate(AC%'basla|mini|gimbal');await S('hazir');await g.evaluate("document.querySelector('dialog [data-git]')?.click()");await S('adim1',1200)
        for _ in range(4):await g.evaluate("(document.querySelector('dialog .dug.ana,dialog [data-kapat]')||document.querySelector('[data-e=tmIleri]'))?.click()");await g.wait_for_timeout(200)
        await S('adim2',1500);await g.evaluate(AC%'tmTak');await S('takildim');await g.evaluate("document.querySelector('dialog')?.close()")
        print(await g.evaluate("[...document.querySelectorAll('[data-e]')].map(b=>b.dataset.e+': '+(b.innerText||b.getAttribute('aria-label')||'').replace(/\\n+/g,' / ').slice(0,60))"))
        for i in range(0,len(G),4):
            P=G[i:i+4];H=max(x.height for _,x in P);W=Image.new('RGB',(sum(x.width+10 for _,x in P),H),'#888');x=0
            for ad,m in P:W.paste(m,(x,0));x+=m.width+10
            W.resize((W.width*3//4,H*3//4),Image.LANCZOS).save(f'ek/i2_{i//4}.jpg',quality=86);print([a for a,_ in P],W.size)
        await b.close()
asyncio.run(main())
