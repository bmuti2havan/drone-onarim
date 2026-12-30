import asyncio,sys
from playwright.async_api import async_playwright
U='http://localhost:8140/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True,locale='tr-TR')
        g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)))
        g.on('requestfailed',lambda r:E.append('istek '+r.url+' '+str(r.failure)))
        S=lambda n:g.screenshot(path=f'/home/claude/app3/ek/{n}.png')
        await g.goto(U);await g.wait_for_timeout(1200);await S('01-model')
        await g.click('[data-e="modelSec|mini"]');await g.wait_for_timeout(900);await S('02-ariza')
        await g.evaluate("scrollTo(0,700)");await g.wait_for_timeout(300);await S('03-ariza2')
        await g.evaluate("scrollTo(0,0)")
        await g.click('[data-e="bul|gimbal"]');await g.wait_for_timeout(600);await S('04-soru')
        await g.click('[data-e="cevap|1"]');await g.wait_for_timeout(500);await S('05-soru2')
        await g.click('[data-e="cevap|1"]');await g.wait_for_timeout(500);await g.click('[data-e="cevap|0"]');await g.wait_for_timeout(500);await S('06-sonuc')
        await g.evaluate("location.hash='#tamir'");await g.wait_for_timeout(600);await S('07-tamir')
        await g.evaluate("location.hash='#plan-mini-gimbal'");await g.wait_for_timeout(700);await S('08-plan')
        await g.screenshot(path='/home/claude/app3/ek/08b-plan.png',full_page=True)
        await g.evaluate("location.hash='#parcalar'");await g.wait_for_timeout(700);await S('09-parca')
        await g.evaluate("location.hash='#parca-mini-gimbal'");await g.wait_for_timeout(700);await S('10-parca2')
        await g.evaluate("location.hash='#bilgi'");await g.wait_for_timeout(500);await S('11-bilgi')
        await g.evaluate("location.hash='#defter'");await g.wait_for_timeout(500);await S('12-defter')
        print('\n'.join(E[:20]) or 'temiz');await b.close()
asyncio.run(main())
