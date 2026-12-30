import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for tema in ('light','dark'):
            c=await b.new_context(viewport={'width':1300,'height':900},device_scale_factor=1,locale='tr-TR',color_scheme=tema)
            g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
            await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(500);await g.click('[data-e="modelSec|mini"]');await g.wait_for_timeout(400)
            await g.evaluate("location.hash='#hareket'");await g.wait_for_timeout(500)
            H=await g.evaluate("""async()=>{const o=[];for(const b of document.querySelectorAll('[data-e^="har|"]')){b.click();await new Promise(r=>setTimeout(r,120));o.push(document.querySelector('.hcz').innerHTML);document.querySelector('dialog').close();await new Promise(r=>setTimeout(r,60))}return o}""")
            await g.evaluate("""H=>{document.body.innerHTML='<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px;color:var(--maty);background:var(--zemin)">'+H.map(h=>'<div>'+h+'</div>').join('')+'</div>';const s=document.createElement('style');s.textContent='*{animation:none!important}';document.head.append(s)}""",H)
            await g.wait_for_timeout(300);await g.screenshot(path=f'ek/har_{tema}.png',full_page=True);print(tema,len(H),E)
        await b.close()
asyncio.run(main())
