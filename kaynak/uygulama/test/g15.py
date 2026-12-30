# Soket haritası: tam görünüm, sırayla bakma, numaraya dokunma, listeden seçme, adımdan tek soket; iki motor, üç genişlik
import asyncio,sys
from playwright.async_api import async_playwright
AC="(()=>{const b=document.createElement('button');b.dataset.e='soketler%s';document.body.append(b);b.click();b.remove()})()"
async def tur(p,motor,koyu,w,h,m,cek):
    b=await getattr(p,motor).launch();c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True,locale='tr-TR',color_scheme='dark' if koyu else 'light')
    g=await c.new_page();E=[]
    g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
    ek=f'{motor[0]}{w}{"k" if koyu else ""}_{m}'
    async def S(n):
        if cek:await g.screenshot(path=f'ek/g15_{ek}_{n}.png')
    await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(700)
    await g.tap(f'[data-e="modelSec|{m}"]');await g.wait_for_timeout(300)
    await g.evaluate(AC%'');await g.wait_for_timeout(900);await S('0')
    J="""(()=>{const d=document.querySelector('dialog .pen-ic'),p=document.querySelector('#sk-pan').getBoundingClientRect(),v=document.querySelector('#skh svg');return {tasma:d.scrollWidth-d.clientWidth,n:document.querySelectorAll('dialog .skl').length,iz:document.querySelectorAll('#skh .sk').length,hal:document.querySelectorAll('#skh .hal').length,vb:v.getAttribute('viewBox'),h:Math.round(v.getBoundingClientRect().height),panAlt:Math.round(innerHeight-p.bottom),yazi:document.querySelector('#sk-pan').innerText.replace(/\\n+/g,' | ')}})()"""
    print(ek,await g.evaluate(J))
    # numaralara gerçekten dokun: her biri kendi satırını seçmeli
    N=await g.evaluate("document.querySelectorAll('#skh .sk').length");ok=0
    for i in range(N):
        q=await g.evaluate(f"(()=>{{const r=document.querySelectorAll('#skh .sk .bl2')[{i}].getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,r.x,innerWidth-r.right]}})()")
        if min(q[2],q[3])<1:print('  kenara taşan numara',i+1,q)
        await g.touchscreen.tap(q[0],q[1]);await g.wait_for_timeout(420)
        s=await g.evaluate("[...document.querySelectorAll('dialog .skl')].find(b=>b.getAttribute('aria-current')==='true')?.dataset.n");ok+=(s==str(i));
        if s!=str(i):print('  numara',i+1,'seçilen',s)
        await g.tap('[data-tum]');await g.wait_for_timeout(420)
    print('  dokunulan numara doğru:',ok,'/',N)
    # sırayla
    await g.tap('[data-sira]');await g.wait_for_timeout(500);n=0
    while await g.locator('[data-tamam]').count() and n<12:
        await S(f'{n+1}');r=await g.evaluate(J)
        if r['tasma']>0 or r['panAlt']<0 or not r['hal']:print('  dikkat',n+1,r)
        await g.tap('[data-tamam]');await g.wait_for_timeout(480);n+=1
    print('  sırayla',n,'soket, son:',(await g.evaluate(J))['yazi']);await S('son')
    await g.tap('[data-sira]');await g.wait_for_timeout(400);print('  baştan:',(await g.evaluate(J))['yazi'][:60])
    await g.evaluate("document.querySelector('dialog .pen-ic').scrollTop=9999");await g.wait_for_timeout(200);await S('liste')
    await g.locator('dialog .skl').last.tap();await g.wait_for_timeout(700);print('  listeden:',(await g.evaluate(J))['yazi'][:70],await g.evaluate("document.querySelector('dialog .pen-ic').scrollTop"))
    await g.evaluate("document.querySelector('dialog').close()")
    await g.evaluate(AC%'|0');await g.wait_for_timeout(700);print('  tek:',(await g.evaluate(J))['yazi'][:200]);await S('tek');await g.tap('dialog #sk-pan [data-kapat]');await g.wait_for_timeout(200);print('  kapandı',await g.evaluate("!document.querySelector('dialog')"))
    print('  '+('\n  '.join(dict.fromkeys(E)) or 'temiz'));await b.close()
async def main():
    async with async_playwright() as p:
        for a in((('chromium',False,390,760),('webkit',True,390,664),('chromium',False,320,568),('chromium',False,820,1100)) if len(sys.argv)<2 else (('chromium',False,390,760),)):
            for m in('mini','mavic','neo'):await tur(p,*a,m,a[2]==390)
asyncio.run(main())
