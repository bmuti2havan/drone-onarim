import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,has_touch=True,is_mobile=True,locale='tr-TR')
        g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        await g.add_init_script("""window.__L=[];const P=HTMLAudioElement.prototype,o=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){const t=performance.now();if(this instanceof HTMLAudioElement){this.addEventListener('ended',()=>__L.push(['bitti',Math.round(performance.now()-t),this.duration]),{once:true});__L.push(['çal',Math.round(t)])}return o.call(this)}""")
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(700);await g.click('[data-e="modelSec|mini"]');await g.wait_for_timeout(400)
        await g.evaluate("location.hash='#plan-mini-ustkapak'");await g.wait_for_timeout(500)
        await g.click('[data-e="basla|mini|ustkapak"]');await g.wait_for_timeout(300);await g.click('dialog [data-git]');await g.wait_for_timeout(9000)
        print(await g.evaluate("__L.splice(0)"))
        await g.click('[data-e=tmIleri]');await g.wait_for_timeout(3500);print(await g.evaluate("__L.splice(0)"))
        await g.click('[data-e=tmIleri]');await g.wait_for_timeout(600);await g.click('[data-e=tmIleri]');await g.wait_for_timeout(3500);print(await g.evaluate("__L.splice(0)"))
        # iki saat sonra geri dönüş
        await g.evaluate("""()=>{for(let i=0;i<9;i++)document.querySelector('[data-e=tmIleri]')?.click()}""");await g.wait_for_timeout(500)
        h=await g.evaluate("location.hash");print(h)
        await g.click('[data-e=tmCik]');await g.wait_for_timeout(400);await g.screenshot(path='ek/r00.png');await g.click('[data-e="tmDurum|suruyor"]');await g.wait_for_timeout(500);await g.screenshot(path='ek/r01.png')
        await g.evaluate("()=>{const k='drone-atolye';dispatchEvent(new Event('pagehide'));const d=JSON.parse(localStorage.getItem(k));for(const r of Object.values(d.kay)){r.sc-=3*36e5;r.gun-=3*36e5}localStorage.setItem(k,JSON.stringify(d))}")
        await g.reload();await g.wait_for_timeout(900);await g.evaluate("location.hash='#ariza'");await g.wait_for_timeout(400);await g.screenshot(path='ek/r02.png')
        await g.click('[data-e^="devam|"]');await g.wait_for_timeout(900);await g.screenshot(path='ek/r03.png')
        await g.click('[data-e=tmVida]');await g.wait_for_timeout(400);await g.screenshot(path='ek/r04.png');await g.click('dialog [data-kapat]')
        await g.wait_for_timeout(300);await g.click('[data-e=tmMenu]');await g.wait_for_timeout(400);await g.screenshot(path='ek/r05.png');await g.click('[data-e=tmMasa]');await g.click('dialog [data-kapat]');await g.wait_for_timeout(300);await g.click('[data-e=tmIleri]');await g.wait_for_timeout(600);await g.screenshot(path='ek/r06.png')
        await g.click('[data-e=tmCik]');await g.wait_for_timeout(300);await g.click('[data-e="tmDurum|bekliyor"]');await g.wait_for_timeout(600);await g.screenshot(path='ek/r07.png')
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
