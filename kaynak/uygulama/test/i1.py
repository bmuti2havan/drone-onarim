# Uygulamayı baştan gez: ana ekranlar
import asyncio,io
from playwright.async_api import async_playwright
from PIL import Image
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':800},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='tr-TR');g=await c.new_page();G=[]
        async def S(ad):
            await g.wait_for_timeout(450);im=Image.open(io.BytesIO(await g.screenshot(full_page=True))).convert('RGB');G.append((ad,im))
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(700);await S('ilk');await g.tap('[data-e="modelSec|mini"]');await g.wait_for_timeout(500);await S('ana')
        for h in('ariza','tamir','plan-mini-gimbal','parcalar','parca-mini-gimbal','defter','bilgi','ayar'):
            await g.evaluate(f"location.hash='#{h}'");await S(h)
        for i in range(0,len(G),5):
            P=G[i:i+5];H=min(2400,max(x.height for _,x in P));W=Image.new('RGB',(sum(x.width+10 for _,x in P),H),'#888');x=0
            for ad,m in P:W.paste(m.crop((0,0,m.width,H)),(x,0));x+=m.width+10
            W.resize((W.width*2//3,H*2//3),Image.LANCZOS).save(f'ek/i1_{i//5}.jpg',quality=86);print([a for a,_ in P],W.size)
        await b.close()
asyncio.run(main())
