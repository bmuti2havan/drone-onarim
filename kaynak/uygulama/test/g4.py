# çizimlerin levhası
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':1300,'height':1000},device_scale_factor=1,locale='tr-TR',reduced_motion='reduce');g=await c.new_page();E=[]
        g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(700)
        import json
        js=open('/tmp/app4.js',encoding='utf8').read().replace('acilis();\n','')
        await g.evaluate("""async(js)=>{const f=new Function(js+';return {CZ,cizimi,A,set:v=>V=v}');const o=f();o.set(await (await fetch('veri.json')).json());window.__o=o}""",js)
        L=sys.argv[2:]
        await g.evaluate("""(L)=>{const o=window.__o;document.body.style.background='#fff';document.body.style.padding=0;document.body.innerHTML='<div style="display:grid;grid-template-columns:repeat(5,250px);gap:6px 8px;padding:6px">'+L.map(x=>{const [k,i,m]=x.split(':');return `<div><div style="aspect-ratio:16/9;overflow:hidden">${o.cizimi(k,+i,m)}</div><small>${x}</small></div>`}).join('')+'</div>'}""",L)
        await g.wait_for_timeout(1200);await g.screenshot(path=sys.argv[1],full_page=True);print(E or 'temiz');await b.close()
asyncio.run(main())
