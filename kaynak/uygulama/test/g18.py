# Lehim haritası: tam görünüm, dört grup, adımdaki düğme, aksilik ve parça girişi
import asyncio,io
from playwright.async_api import async_playwright
from PIL import Image
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();E=[]
        for m in('mini','neo'):
            c=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True,locale='tr-TR',reduced_motion='reduce');g=await c.new_page()
            g.on('console',lambda x:E.append(x.type+': '+x.text) if x.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
            await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(600);await g.tap(f'[data-e="modelSec|{m}"]');I=[]
            await g.evaluate(AC%'soketler|L');await g.wait_for_timeout(500)
            I.append(Image.open(io.BytesIO(await g.screenshot())).convert('RGB'));n=await g.locator('#skh .sk').count();print(m,n,await g.evaluate("document.querySelector('#sk-pan').innerText.replace(/\\n+/g,' | ')"))
            await g.tap('[data-sira]')
            for i in range(n):
                await g.wait_for_timeout(350);I.append(Image.open(io.BytesIO(await g.screenshot())).convert('RGB'));print('  ',await g.evaluate("document.querySelector('#sk-pan').innerText.replace(/\\n+/g,' | ')"));await g.tap('[data-tamam]')
            await g.wait_for_timeout(350);print('  son',await g.evaluate("document.querySelector('#sk-pan').innerText.replace(/\\n+/g,' | ')"));await g.evaluate("document.querySelector('dialog').close()")
            h=I[0].height;W=Image.new('RGB',(sum(x.width+8 for x in I),h),'#888');x=0
            for q in I:W.paste(q,(x,0));x+=q.width+8
            W.resize((W.width//2,h//2),Image.LANCZOS).save(f'ek/g18_{m}.jpg',quality=88)
            j={'mini':'kol','neo':'esc'}[m];ad={'mini':('k05','k09'),'neo':('ys08','ym05')}[m]
            await g.evaluate(AC%f'basla|{m}|{j}');await g.wait_for_timeout(400)
            if await g.locator('dialog [data-git]').count():await g.evaluate("document.querySelector('dialog [data-git]').click()")
            await g.wait_for_timeout(500);gor=0;gec=''
            for _ in range(330):
                q=await g.evaluate("[document.querySelector('#is-ic h1')?.textContent,!!document.querySelector('.oge.sim [data-e=\"soketler|L\"]'),document.querySelector('.oge.sim .buy')?.innerText]")
                if q[1] and q[0]!=gec:gec=q[0];gor+=1;print('  adım',q);await g.wait_for_timeout(300);await g.screenshot(path=f'ek/g18_{m}_a{gor}.png')
                if gor==2:break
                if await g.locator('dialog').count():await g.evaluate("document.querySelector('dialog .dug.ana,dialog [data-kapat]')?.click()")
                else:await g.evaluate("document.querySelector('[data-e=tmIleri]')?.click()")
                await g.wait_for_timeout(30)
            await g.evaluate(AC%'aksilik|ters');await g.wait_for_timeout(400);await g.screenshot(path=f'ek/g18_{m}_ters.png');print('  aksilik düğmeleri',await g.evaluate("[...document.querySelectorAll('dialog .dizi button')].map(b=>b.innerText).join(' | ')"));await c.close()
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
