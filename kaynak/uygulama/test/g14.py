# Safari motorunda yeni özellikler: dersler, vida ölçer, döngü, koyu görünüm
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch();c=await b.new_context(**p.devices['iPhone 13'],locale='tr-TR',color_scheme='dark');g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        S=lambda n:g.screenshot(path=f'ek/g14_{n}.png')
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(900);await g.tap('[data-e="modelSec|mavic"]');await g.wait_for_timeout(500)
        await g.evaluate("location.hash='#hareket'");await g.wait_for_timeout(500);await S('00')
        for i in ('vida','tirnak','isi','soket','serit','anten','ped','silikon','lehim','tel'):
            await g.evaluate(f"document.querySelector('[data-e=\"har|{i}\"]').click()");await g.wait_for_timeout(1500)
            r=await g.evaluate("(()=>{const v=document.querySelector('dialog video'),d=document.querySelector('dialog .pen-ic');return [v?.readyState,v?.currentTime.toFixed(1),v?.paused,document.querySelector('dialog .yaz')?.textContent,d.scrollWidth>d.clientWidth]})()");print(i,r)
            if i=='vida':
                await S('01');await g.tap('dialog [data-hs]');T=[]
                for _ in range(40):
                    await g.wait_for_timeout(500);t=await g.evaluate("document.querySelector('.sesli')?.dataset.t||''")
                    if not T or T[-1]!=t:T.append(t)
                print('sesli',T)
            await g.evaluate("document.querySelector('dialog').close()");await g.wait_for_timeout(200)
        await g.evaluate("location.hash='#aletler'");await g.wait_for_timeout(400);await g.evaluate("document.querySelector('[data-e=olcer]').click()");await g.wait_for_timeout(500);await S('02')
        await g.tap('[data-ne=para]');await g.wait_for_timeout(200);await S('03');await g.tap('[data-tamam]');await g.wait_for_timeout(300);await g.tap('#olc-al',position={'x':90,'y':60});await g.wait_for_timeout(200);await S('04');print('ölçü',await g.evaluate("document.querySelector('#olc output').textContent"))
        await g.evaluate("document.querySelector('dialog').close()")
        await g.evaluate("location.hash='#plan-mavic-fan'");await g.wait_for_timeout(500);await g.evaluate("document.querySelector('.harz').scrollIntoView({block:'center'})");await g.wait_for_timeout(300);await S('05')
        await g.tap('[data-e="basla|mavic|fan"]');await g.wait_for_timeout(300);await g.tap('dialog [data-git]');await g.wait_for_timeout(900)
        for _ in range(14):
            if 'adım 2 ' in await g.evaluate("document.querySelector('#is-yer').textContent"):break
            await g.evaluate("document.querySelector('[data-e=tmIleri]').click()");await g.wait_for_timeout(120)
        await g.evaluate("document.querySelector('[data-e=tmIleri]').click()");await g.wait_for_timeout(1500);Y={}
        for _ in range(80):
            k=await g.evaluate("(()=>{const v=document.querySelector('#is-sahne video');return document.querySelector('#is-sahne .yaz').textContent+' | '+(v.paused?'durdu':'oynuyor '+v.playbackRate)})()");Y[k]=Y.get(k,0)+1;await g.wait_for_timeout(110)
        print('döngü',Y);await S('06')
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
