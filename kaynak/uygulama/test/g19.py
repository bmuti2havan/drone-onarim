# Tamir içinde sesli harita: her sokette ses sırayla değişiyor mu, kapanınca susuyor mu; 320 px ve koyu görünüm
import asyncio
from playwright.async_api import async_playwright
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
async def tur(p,motor,w,h,koyu):
    b=await getattr(p,motor).launch(**({'args':['--autoplay-policy=no-user-gesture-required']} if motor=='chromium' else {}));c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True,locale='tr-TR',color_scheme='dark' if koyu else 'light');g=await c.new_page();E=[]
    g.on('console',lambda x:E.append(x.type+': '+x.text) if x.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)))
    await g.add_init_script("(()=>{const o=HTMLMediaElement.prototype.play;window.__s=[];HTMLMediaElement.prototype.play=function(){if(this instanceof HTMLAudioElement||this.tagName==='AUDIO')__s.push(Math.round(performance.now()));return o.call(this)}})()")
    await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(600);await g.tap('[data-e="modelSec|mini"]');await g.evaluate(AC%'basla|mini|anakart');await g.wait_for_timeout(400)
    if await g.locator('dialog [data-git]').count():await g.locator('dialog [data-git]').first.tap()
    await g.wait_for_timeout(500)
    for _ in range(300):
        q=await g.evaluate("[document.querySelector('#is-ic h1')?.textContent,!!document.querySelector('.oge.sim [data-e=soketler]')]")
        if q[1] and 'takın' in q[0]:break
        if await g.locator('dialog').count():await g.evaluate("document.querySelector('dialog .dug.ana,dialog [data-kapat]')?.click()")
        else:await g.evaluate("document.querySelector('[data-e=tmIleri]')?.click()")
        await g.wait_for_timeout(150 if motor=='webkit' else 25)
    print(motor,w,q,await g.evaluate("[...document.querySelectorAll('.oge.sim button')].map(b=>b.innerText).join(' | ')"));await g.screenshot(path=f'ek/g19_{motor[0]}{w}_0.png')
    await g.tap('.oge.sim [data-e=soketler]');await g.wait_for_timeout(700);await g.tap('[data-sira]');n0=len(await g.evaluate('__s'))
    for i in range(3):
        await g.wait_for_timeout(1500);r=await g.evaluate("[document.querySelector('.sk-ad')?.innerText.replace(/\\n+/g,' '),document.querySelector('[data-tamam]').innerText,document.querySelector('[data-ses]')?.getAttribute('aria-pressed'),Math.round(innerHeight-document.querySelector('#sk-pan').getBoundingClientRect().bottom),__s.length]");print('  ',r)
        if i==1:await g.screenshot(path=f'ek/g19_{motor[0]}{w}_1.png')
        await g.tap('[data-tamam]')
    await g.tap('[data-ses]');await g.wait_for_timeout(200);print('   ses kapalı',await g.evaluate("document.querySelector('[data-ses]').getAttribute('aria-pressed')"))
    await g.evaluate("document.querySelector('dialog').close()");await g.wait_for_timeout(300);print('   kapanınca video',await g.evaluate("(()=>{const v=document.querySelector('#is-sahne video');return v?(v.paused?'durdu':'oynuyor'):'-'})()"))
    print('  ','\n   '.join(dict.fromkeys(E)) or 'temiz');await b.close()
async def main():
    async with async_playwright() as p:
        await tur(p,'webkit',390,664,True);await tur(p,'chromium',320,568,False)
asyncio.run(main())
