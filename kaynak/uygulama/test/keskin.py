# yakınlaşmış sahneyi telefon çözünürlüğünde (3x) kaydeder
import asyncio,sys,io
from playwright.async_api import async_playwright
from PIL import Image
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
async def main(L):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=3,locale='tr-TR',has_touch=True,is_mobile=True);g=await c.new_page();G=[]
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(400)
        for m,j,i,q,t in L:
            await g.evaluate(AC%f'modelSec|{m}');await g.wait_for_timeout(200);await g.evaluate(AC%f'basla|{m}|{j}');await g.wait_for_timeout(300);await g.evaluate("document.querySelector('dialog [data-git]')?.click()");await g.wait_for_timeout(300);await g.evaluate(AC%f'adimaGit|{i}');await g.wait_for_timeout(500);await g.evaluate(AC%f'tmOge|{q}');await g.wait_for_timeout(t)
            e=await g.query_selector('#is-sahne');G.append(Image.open(io.BytesIO(await e.screenshot())).convert('RGB'))
        W=Image.new('RGB',(1170,sum(x.height+8 for x in G)),'#fff');y=0
        for x in G:W.paste(x,(0,y));y+=x.height+8
        W.save('ek/keskin.jpg',quality=90);print(W.size);await b.close()
asyncio.run(main([('mavic','fan',6,0,1500),('mini','anakart',4,4,1500),('neo','anakart',5,2,1500)]))
