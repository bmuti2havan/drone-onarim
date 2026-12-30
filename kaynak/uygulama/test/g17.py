# Haritanın bağlandığı yerler: parçalar, parça, arıza sonucu, tamir, bilgi, arama, adımdaki küçük resim ve sesli akış
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True,locale='tr-TR');g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        async def S(n,sec=None):
            if sec:await g.evaluate(f"document.querySelector('{sec}')?.scrollIntoView({{block:'center'}})");await g.wait_for_timeout(250)
            await g.screenshot(path=f'ek/g17_{n}.png')
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(600);await g.tap('[data-e="modelSec|mini"]')
        for h,n in(('#parcalar','parcalar'),('#parca-mini-imu','imu'),('#parca-mini-anakart','kart'),('#tamir','tamir'),('#bilgi','bilgi')):
            await g.evaluate(f"location.hash='{h}'");await g.wait_for_timeout(500);print(h,await g.evaluate("[...document.querySelectorAll('[data-e^=soketler]')].map(b=>b.dataset.e+': '+b.innerText.replace(/\\n+/g,' / ')).join(' | ')"));await S(n,'[data-e^=soketler]')
        await g.evaluate("location.hash='#ara'");await g.wait_for_timeout(300)
        for q in('soket','gps kablosu','hoparlör','kablo nereye'):
            await g.fill('#aq',q);await g.wait_for_timeout(250);print('ara',q,'→',await g.evaluate("[...document.querySelectorAll('#ason h2,#ason .sat b')].slice(0,9).map(x=>x.tagName==='H2'?'['+x.textContent+']':x.textContent).join(' ')"))
        # adımdaki küçük resim
        for m,j,ad in(('mini','gimbal','s04'),('mini','anakart','s08'),('neo','anakart','ys07'),('mavic','anakart','xs11')):
            await g.evaluate(f"(()=>{{const b=document.createElement('button');b.dataset.e='basla|{m}|{j}';document.body.append(b);b.click();b.remove()}})()");await g.wait_for_timeout(400)
            if await g.locator('dialog [data-git]').count():await g.evaluate("document.querySelector('dialog [data-git]').click()")
            await g.wait_for_timeout(700)
            for _ in range(160):
                if await g.locator('[data-e^=soketler]').count():break
                await g.evaluate("document.querySelector('[data-e=tmIleri]')?.click()");await g.wait_for_timeout(35)
            print(m,j,await g.evaluate("document.querySelector('#is-yer')?.textContent+' / '+document.querySelector('#is-ic h1')?.textContent+' / '+[...document.querySelectorAll('[data-e^=soketler]')].map(b=>b.innerText).join(' | ')"));await S('adim_'+ad,'.tanit-s')
            await g.evaluate("document.querySelector('[data-e^=soketler]').click()");await g.wait_for_timeout(900);await S('adim_'+ad+'_h');print('  ',await g.evaluate("document.querySelector('#sk-pan').innerText.replace(/\\n+/g,' | ')"));await g.evaluate("document.querySelector('dialog').close()");await g.wait_for_timeout(200)
            await g.evaluate("document.querySelector('[data-e=tmCik]').click()");await g.wait_for_timeout(300);await g.evaluate("[...document.querySelectorAll('dialog button')].find(b=>/çık|bırak|sakla/i.test(b.textContent))?.click()");await g.wait_for_timeout(300);await g.evaluate("location.hash='#tamir'");await g.wait_for_timeout(300)
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
