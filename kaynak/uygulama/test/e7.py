from e1 import *
s,R=ac()
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        g,f=sayfa(b,R,E,390,650)
        f.click('[data-e="modelSec|mini"]');g.wait_for_timeout(2000)
        print('limits',f.evaluate("(async()=>{const s=await claude.use('sample');return JSON.stringify(await s.limits())})()"))
        f.click('header [data-e="usta"],.ust [data-e="usta"],[data-e="usta"]');g.wait_for_timeout(1200)
        f.fill('#u-m','Motor ses yapıyor');f.click('#u-g');g.wait_for_timeout(1500)
        g.get_by_role('button',name='Decline').click();g.wait_for_timeout(1500);g.screenshot(path='ek/e70.png');print('ret:',f.evaluate("[...document.querySelectorAll('.bal')].map(x=>x.innerText)"))
        f.fill('#u-m','Motor ses yapıyor');f.click('#u-g');g.wait_for_timeout(1500);g.screenshot(path='ek/e71.png')
        a=g.get_by_role('button',name='Allow')
        print('tekrar soruyor mu',a.count())
        if a.count(): a.click()
        g.wait_for_timeout(4000);g.screenshot(path='ek/e72.png');print('izin:',f.evaluate("[...document.querySelectorAll('.bal')].map(x=>x.innerText)"))
        print(json.dumps(g.evaluate("()=>window.__frameEmulator.diag().calls.slice(0,8)")))
        print('\n'.join(dict.fromkeys(E)) or 'hata yok')
finally:
    s.terminate();s.wait(10)
