# Safari motorunda gerçek videolarla birkaç plan ve bütün pencereler
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch();c=await b.new_context(**p.devices['iPhone 13'],locale='tr-TR',color_scheme='dark');g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(900);await g.tap('[data-e="modelSec|neo"]');await g.wait_for_timeout(500)
        for j in('pervane','esc'):
            await g.evaluate(f"location.hash='#plan-neo-{j}'");await g.wait_for_timeout(400);await g.tap(f'[data-e="basla|neo|{j}"]');await g.wait_for_timeout(300)
            d=await g.query_selector('dialog [data-git]')
            if d:await d.tap()
            t='';n=0
            for _ in range(220):
                h=await g.evaluate("location.hash")
                if h.startswith('#bitis'):break
                q=await g.evaluate("(()=>{const v=document.querySelector('#is-sahne video');return [document.querySelector('.is-ic h1')?.textContent,!!document.querySelector('#is-sahne svg .cz')||!!document.querySelector('#is-sahne .cz svg'),v?v.readyState:-1,v?.error?.message]})()")
                if q[0]!=t:
                    t=q[0];n+=1;await g.wait_for_timeout(700);q=await g.evaluate("(()=>{const v=document.querySelector('#is-sahne video');return v?[v.readyState,v.currentTime.toFixed(1),v.paused]:'çizim'})()");print(j,n,t,q)
                await g.evaluate("(document.querySelector('[data-e=\"tmTest|g\"]')||document.querySelector('[data-e=tmIleri]')).click()");await g.wait_for_timeout(60)
        await g.wait_for_timeout(500);await g.screenshot(path='ek/x01.png')
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
