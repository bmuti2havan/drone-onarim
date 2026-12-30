# Soket haritası: her yakın planın görüntüsü tek sayfada
import asyncio
from playwright.async_api import async_playwright
from PIL import Image
import io
AC="(()=>{const b=document.createElement('button');b.dataset.e='soketler%s';document.body.append(b);b.click();b.remove()})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for m,n in(('mini',8),('mavic',6),('neo',9)):
            c=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True,locale='tr-TR',reduced_motion='reduce');g=await c.new_page();await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(600)
            await g.tap(f'[data-e="modelSec|{m}"]');I=[]
            for i in range(n):
                await g.evaluate(AC%f'|{i}');await g.wait_for_timeout(350);I.append(Image.open(io.BytesIO(await g.locator('#skh').screenshot())).convert('RGB'));await g.evaluate("document.querySelector('dialog').close()")
            w,h=I[0].size;k=3;W=Image.new('RGB',((w+8)*k,(h+8)*-(-n//k)),'#fff')
            for i,x in enumerate(I):W.paste(x,((i%k)*(w+8),(i//k)*(h+8)))
            W.resize((W.width*3//4,W.height*3//4),Image.LANCZOS).save(f'ek/g16_{m}.jpg',quality=88)
        await b.close()
asyncio.run(main())
