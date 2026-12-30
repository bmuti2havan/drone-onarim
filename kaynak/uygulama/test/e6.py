from e1 import *
s,R=ac()
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        g,f=sayfa(b,R,E,390,650)
        f.click('[data-e="modelSec|mini"]');g.wait_for_timeout(2500)
        f.evaluate("location.hash='#plan-mini-ustkapak'");g.wait_for_timeout(1200)
        f.click('[data-e="basla|mini|ustkapak"]');g.wait_for_timeout(700);g.screenshot(path='ek/e60.png')
        f.click('dialog [data-git]');g.wait_for_timeout(1800);g.screenshot(path='ek/e61.png')
        for _ in range(3):f.click('[data-e=tmIleri]');g.wait_for_timeout(400)
        g.wait_for_timeout(1500);g.screenshot(path='ek/e62.png')
        f.click('[data-e=tmTakil]');g.wait_for_timeout(600);g.screenshot(path='ek/e63.png')
        f.click('dialog [data-e="usta|adim"]');g.wait_for_timeout(1500);g.screenshot(path='ek/e64.png')
        f.fill('#u-m','Vida dönmüyor, ne yapayım?')
        try:f.click('#u-ag',timeout=3000)
        except Exception as e:print('ağ kutusu',str(e)[:200])
        f.set_input_files('#u-d','/home/claude/app2/r-batarya.jpg');g.wait_for_timeout(700)
        f.click('#u-g');g.wait_for_timeout(1500);g.screenshot(path='ek/e65.png');g.wait_for_timeout(6000);g.screenshot(path='ek/e66.png')
        print(f.evaluate("document.querySelector('dialog')?.innerText"))
        print('yerel',f.evaluate("Object.keys(localStorage)"),f.evaluate("(localStorage.getItem('drone-atolye')||'').length"))
        print(json.dumps(g.evaluate("()=>{const d=window.__frameEmulator;return d?Object.keys(d):null}")))
        print(json.dumps(g.evaluate("()=>{const d=window.__frameEmulator?.diag?.();return d?JSON.parse(JSON.stringify(d)):null}"),ensure_ascii=False)[:3000])
        print('\n'.join(dict.fromkeys(E)) or 'hata yok')
finally:
    s.terminate();s.wait(10)
