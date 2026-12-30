from e1 import *
s,R=ac()
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        g,f=sayfa(b,R,E)
        f.click('[data-e="modelSec|mini"]');g.wait_for_timeout(1500)
        f.evaluate("location.hash='#plan-mini-ustkapak'");g.wait_for_timeout(900)
        print(f.evaluate("""()=>{const b=document.querySelector('[data-e="basla|mini|ustkapak"]');const r=b.getBoundingClientRect();const e=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);window.__t=[];document.addEventListener('click',x=>__t.push([x.target.outerHTML.slice(0,120),x.defaultPrevented]),true);return [r.x,r.y,r.width,r.height,innerWidth,innerHeight,e.outerHTML.slice(0,150)]}"""))
        f.click('[data-e="basla|mini|ustkapak"]');g.wait_for_timeout(1200)
        print(f.evaluate("[__t,document.querySelectorAll('dialog').length,document.querySelector('dialog')?.open,location.hash,document.querySelector('dialog')?.innerText.slice(0,300)]"))
        g.screenshot(path='ek/e30.png')
        print('\n'.join(dict.fromkeys(E)) or 'hata yok')
finally:
    s.terminate();s.wait(10)
