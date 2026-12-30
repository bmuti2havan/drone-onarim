from e1 import *
s,R=ac()
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        for en,boy in ((400,860),(400,700),(1200,800)):
            g,f=sayfa(b,R,E,en,boy)
            x=f.query_selector('[data-e="modelSec|mini"]')
            if x: x.click()
            g.wait_for_timeout(1500)
            f.evaluate("location.hash='#plan-mini-ustkapak'");g.wait_for_timeout(1500)
            f.evaluate("window.__t=[];for(const n of ['pointerdown'])addEventListener(n,x=>{__t.push([x.clientX,x.clientY]);x.stopPropagation()},true);addEventListener('click',x=>{x.stopPropagation();x.preventDefault()},true)")
            for y in range(80,boy,60): g.mouse.click(200,y);g.wait_for_timeout(60)
            g.wait_for_timeout(300);print(en,boy,f.evaluate("__t"))
            g.close()
finally:
    s.terminate();s.wait(10)
