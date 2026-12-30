import asyncio,sys
from playwright.async_api import async_playwright
# tam sayfa çekimleri: model, [ad:hash...]
async def main(m,L,en=390,tema='light',yazi=0):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':en,'height':820},device_scale_factor=1.6,has_touch=True,is_mobile=True,locale='tr-TR',color_scheme=tema)
        g=await c.new_page()
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(600);await g.click(f'[data-e="modelSec|{m}"]');await g.wait_for_timeout(500)
        for x in L:
            ad,h=x.split('=',1)
            await g.evaluate(f"location.hash='#{h}'");await g.wait_for_timeout(900)
            await g.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')");await g.wait_for_timeout(500)
            await g.screenshot(path=f'ek/{ad}.png',full_page=True)
        await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2:]))
