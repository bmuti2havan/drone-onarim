# tek hareketin zaman içindeki görünüşü: odakfilm.py <m> <j> <adım sırası> <öge sırası> <çıktı>
import asyncio,sys,io
from playwright.async_api import async_playwright
from PIL import Image
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
async def main(m,j,i,q,cik):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='tr-TR',has_touch=True,is_mobile=True);g=await c.new_page();g.on('pageerror',lambda e:print('HATA',e));G=[]
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(400);await g.evaluate(AC%f'modelSec|{m}');await g.evaluate(AC%f'basla|{m}|{j}');await g.wait_for_timeout(200);await g.evaluate("document.querySelector('dialog [data-git]')?.click()");await g.wait_for_timeout(300);await g.evaluate(AC%f'adimaGit|{i}');await g.wait_for_timeout(500);await g.evaluate(AC%f'tmOge|{q}')
        for t in range(12):
            await g.wait_for_timeout(330);x=await g.evaluate("(()=>{const v=document.querySelector('#is-sahne video'),h=document.querySelector('.hlk');return [+(v?.currentTime||0).toFixed(2),v?.playbackRate,h?.classList.contains('ac'),document.querySelector('#is-sahne .tas').style.getPropertyValue('--z')]})()")
            e=await g.query_selector('#is-sahne');im=Image.open(io.BytesIO(await e.screenshot())).convert('RGB').resize((390,219),Image.LANCZOS);G.append(im);print(x,end=' ')
        W=Image.new('RGB',(4*394,3*223),'#fff')
        for n,im in enumerate(G):W.paste(im,((n%4)*394,(n//4)*223))
        W.save(cik,quality=86);await b.close()
a=sys.argv;asyncio.run(main(a[1],a[2],a[3],a[4],a[5]))
