from e1 import *
s,R=ac()
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        g,f=sayfa(b,R,E)
        f.click('[data-e="modelSec|mini"]');g.wait_for_timeout(1500)
        f.evaluate("location.hash='#plan-mini-ustkapak'");g.wait_for_timeout(1500)
        f.evaluate("window.__t=[];for(const n of ['pointerdown','mousedown','click'])document.addEventListener(n,x=>__t.push([n,x.clientX,x.clientY,x.target.outerHTML.slice(0,80)]),true)")
        for y in (300,560,700,735,760,775,790):
            print(y,g.evaluate("([x,y])=>{const e=document.elementFromPoint(x,y);return e?e.tagName+'.'+String(e.className).slice(0,80):null}",[200,y]))
        g.mouse.click(200,760);g.wait_for_timeout(900);print('fare',f.evaluate("[__t,!!document.querySelector('dialog')]"))
        g.screenshot(path='ek/e40.png')
        f.evaluate("document.querySelector('[data-e=\"basla|mini|ustkapak\"]').click()");g.wait_for_timeout(900);print('kod',f.evaluate("[__t.length,!!document.querySelector('dialog'),location.hash]"))
        g.screenshot(path='ek/e41.png')
finally:
    s.terminate();s.wait(10)
