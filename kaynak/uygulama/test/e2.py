from e1 import *
s,R=ac()
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        g,f=sayfa(b,R,E)
        g.screenshot(path='ek/e20.png')
        f.click('[data-e="modelSec|mini"]');g.wait_for_timeout(1500);g.screenshot(path='ek/e21.png')
        print('claude' , f.evaluate("typeof window.claude"), f.evaluate("window.claude?Object.keys(window.claude):null"))
        f.evaluate("location.hash='#plan-mini-ustkapak'");g.wait_for_timeout(900);g.screenshot(path='ek/e22.png')
        f.click('[data-e="basla|mini|ustkapak"]');g.wait_for_timeout(500);g.screenshot(path='ek/e23.png')
        f.click('dialog [data-git]');g.wait_for_timeout(1500);g.screenshot(path='ek/e24.png')
        print('\n'.join(dict.fromkeys(E)) or 'hata yok')
finally:
    s.terminate();s.wait(10)
