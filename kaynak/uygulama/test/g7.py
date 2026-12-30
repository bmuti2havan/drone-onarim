import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='tr-TR');await c.grant_permissions(['clipboard-read','clipboard-write'])
        g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(700);await g.click('[data-e="modelSec|mini"]');await g.wait_for_timeout(400)
        await g.evaluate("location.hash='#plan-mini-ustkapak'");await g.wait_for_timeout(500);await g.click('[data-e="basla|mini|ustkapak"]');await g.wait_for_timeout(300);await g.click('dialog [data-git]');await g.wait_for_timeout(500)
        # fotoğraf ekle
        await g.set_input_files('.is-alt input[type=file]','/home/claude/app2/r-batarya.jpg');await g.wait_for_timeout(700);await g.screenshot(path='ek/s00.png')
        t=0
        for _ in range(90):
            h=await g.evaluate("location.hash")
            if h.startswith('#bitis'):break
            x=await g.query_selector('[data-e="tmTest|k"]')
            if x and not t:
                await g.wait_for_timeout(300);await g.screenshot(path='ek/s01.png');await x.click();await g.wait_for_timeout(500);await g.screenshot(path='ek/s02.png');await g.click('[data-e=testYine]');t=1;await g.wait_for_timeout(300);continue
            x=await g.query_selector('[data-e="tmTest|g"]') or await g.query_selector('[data-e=tmIleri]');await x.evaluate('e=>e.click()');await g.wait_for_timeout(60)
        await g.wait_for_timeout(700);await g.screenshot(path='ek/s03.png',full_page=True)
        await g.click('[data-e^="git|kayit"]');await g.wait_for_timeout(600)
        await g.fill('[data-k=sahip]','Ahmet Usta <b>');await g.fill('[data-k=arz]','Kapak kırık');await g.fill('[data-p=ustkapak]','1.850');await g.fill('[data-k=iscilik]','500,50');await g.wait_for_timeout(300)
        await g.screenshot(path='ek/s04.png',full_page=True)
        print(await g.evaluate("document.querySelector('#k-top').textContent"))
        await g.click('[data-e^=raporKopya]');await g.wait_for_timeout(400);print(await g.evaluate("navigator.clipboard.readText()"))
        await g.evaluate("location.hash='#defter'");await g.wait_for_timeout(500);await g.screenshot(path='ek/s05.png')
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
