import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch();d=p.devices['iPhone 13'];c=await b.new_context(**d,locale='tr-TR');g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        n=[0]
        async def S():n[0]+=1;await g.screenshot(path=f'ek/w{n[0]:02}.png')
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(1200);await S();await g.tap('[data-e="modelSec|mini"]');await g.wait_for_timeout(900);await S()
        await g.evaluate("location.hash='#plan-mini-gimbal'");await g.wait_for_timeout(700);await S()
        await g.tap('[data-e="basla|mini|gimbal"]');await g.wait_for_timeout(500);await g.tap('dialog [data-git]');await g.wait_for_timeout(1500);await S()
        for _ in range(4):await g.tap('[data-e=tmIleri]');await g.wait_for_timeout(300)
        await g.wait_for_timeout(900);await S()
        print(await g.evaluate("(()=>{const v=document.querySelector('#is-sahne video');return v?[v.readyState,v.videoWidth,v.paused,v.currentTime,v.error&&v.error.message,v.canPlayType('video/mp4; codecs=\"avc1.640028\"')]:null})()"))
        await g.tap('[data-e=tmTakil]');await g.wait_for_timeout(500);await S();await g.evaluate("document.querySelector('dialog [data-kapat]').click()");await g.wait_for_timeout(300)
        await g.evaluate("document.querySelector('.tanit')?.click()");await g.wait_for_timeout(500);await S()
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
