# Bütün planları baştan sona gezer: hata, eksik dosya, boş sahne arar
import asyncio,sys,json
from playwright.async_api import async_playwright
U='http://localhost:8140/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,has_touch=True,is_mobile=True,locale='tr-TR')
        g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)))
        g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        await g.add_init_script("if(!localStorage.getItem('drone-atolye'))localStorage.setItem('drone-atolye',JSON.stringify({v:1,ayar:{az:1,ses:0}}))");await g.goto(U);await g.wait_for_timeout(900);await g.click('[data-e="modelSec|mini"]');await g.wait_for_timeout(400)
        J=await g.evaluate("fetch('veri.json').then(r=>r.json()).then(v=>Object.fromEntries(Object.entries(v.J).map(([m,J])=>[m,Object.fromEntries(Object.entries(J).map(([j,o])=>[j,o.a.length]))])))")
        sec=sys.argv[1:] ;top=0
        for m,L in J.items():
            for j,n in L.items():
                if sec and f'{m}/{j}' not in sec:continue
                await g.evaluate(f"location.hash='#plan-{m}-{j}'");await g.wait_for_timeout(250)
                await g.click(f'[data-e="basla|{m}|{j}"]');await g.wait_for_timeout(150)
                d=await g.query_selector('dialog [data-git]')
                if d:await d.click();await g.wait_for_timeout(150)
                adim=0;son=''
                for _ in range(n*14):
                    h=await g.evaluate("location.hash")
                    if h.startswith('#bitis'):break
                    q=await g.evaluate("""()=>{const s=document.querySelector('#is-sahne'),h=document.querySelector('.is-ic h1')?.textContent,v=s?.querySelector('video,svg,img');const x=document.documentElement.scrollWidth;return [h,!!v,x,document.querySelector('.oge.sim')?.textContent.slice(0,40)]}""")
                    if q[0]!=son:
                        son=q[0];adim+=1
                        if not q[1]:E.append(f'sahne boş {m}/{j} {q[0]}')
                    if q[2]>390:E.append(f'taşma {m}/{j} {q[0]} {q[2]}')
                    x=await g.query_selector('[data-e="tmTest|g"]') or await g.query_selector('[data-e=tmIleri]')
                    if not x:E.append(f'düğme yok {m}/{j} {q}');break
                    await x.evaluate('e=>e.click()');await g.wait_for_timeout(25)
                h=await g.evaluate("location.hash");t=await g.evaluate("document.querySelector('h1')?.textContent")
                nt=await g.evaluate("[...document.querySelectorAll('.not b')].map(x=>x.textContent)")
                print(m,j,n,'adım, görülen',adim,h.split('-')[0],t,nt);top+=1
        print(top,'plan;','\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
