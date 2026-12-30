# verilen adres/eylem listesinden ekran görüntüsü
import asyncio,sys,json
from playwright.async_api import async_playwright
async def main():
    o=json.loads(sys.argv[1]);W,H=o.get('w',390),o.get('h',844);mob=W<700
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=o.get('d',2 if mob else 1),has_touch=mob,is_mobile=mob,locale='tr-TR',color_scheme=o.get('renk','light'))
        g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(800);await g.click(f'[data-e="modelSec|{o.get("m","mini")}"]');await g.wait_for_timeout(500)
        for i,x in enumerate(o['L']):
            for a in x:
                if a.startswith('#'):await g.evaluate(f"location.hash='{a}'");await g.wait_for_timeout(550)
                elif a.startswith('!'):await g.evaluate(a[1:]);await g.wait_for_timeout(450)
                elif a.startswith('~'):await g.wait_for_timeout(int(a[1:]))
                elif a.startswith('='):s,v=a[1:].split('=>');await g.fill(s,v);await g.wait_for_timeout(300)
                else:await g.click(a);await g.wait_for_timeout(500)
            await g.screenshot(path=f"/home/claude/app3/ek/{o.get('ad','x')}{i:02}.png",full_page=o.get('tam',False))
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
