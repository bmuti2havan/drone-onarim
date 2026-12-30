import asyncio,sys
from playwright.async_api import async_playwright
U='http://localhost:8140/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True,locale='tr-TR')
        g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)))
        n=[0]
        async def S(a):n[0]+=1;await g.screenshot(path=f'/home/claude/app3/ek/i{n[0]:02}.png');print(n[0],a)
        await g.goto(U);await g.wait_for_timeout(900);await g.click('[data-e="modelSec|mini"]');await g.wait_for_timeout(500)
        await g.evaluate("location.hash='#plan-mini-gimbal'");await g.wait_for_timeout(600);await S('plan')
        await g.click('[data-e="basla|mini|gimbal"]');await g.wait_for_timeout(500);await S('kontrol')
        for x in await g.query_selector_all('dialog [data-ok]'):await x.click()
        await g.click('dialog [data-git]');await g.wait_for_timeout(2500);await S('adım 1 foto')
        await g.click('[data-e=tmIleri]');await g.wait_for_timeout(1500);await S('adım 1 har')
        for _ in range(4):await g.click('[data-e=tmIleri]');await g.wait_for_timeout(300)
        await g.wait_for_timeout(800);await S('adım 1 bak')
        await g.click('[data-e=tmIleri]');await g.wait_for_timeout(1500);await S('adım 2')
        for _ in range(4):await g.click('[data-e=tmIleri]');await g.wait_for_timeout(300)
        await g.wait_for_timeout(700);await S('koy')
        await g.click('[data-e=tmTakil]');await g.wait_for_timeout(700);await S('takıldım')
        print('\n'.join(E[:20]) or 'temiz');await b.close()
asyncio.run(main())
