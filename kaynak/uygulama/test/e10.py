import sys;sys.path.insert(0,'/home/claude/app3/test')
from e1 import *
s,R=ac()
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        g,f=sayfa(b,R,E,390,650)
        S=lambda n:g.screenshot(path=f'ek/e10_{n}.png')
        f.click('[data-e="modelSec|mini"]');g.wait_for_timeout(1500)
        f.evaluate("location.hash='#hareket'");g.wait_for_timeout(700);S('00')
        f.click('[data-e="har|anten"]');g.wait_for_timeout(700);S('01')
        f.click('dialog [data-hs]');g.wait_for_timeout(2600);S('02');print('ses',f.evaluate("[document.querySelector('.sesli')?.dataset.t,document.querySelector('[data-hs] span').textContent]"))
        f.evaluate("document.querySelector('[data-e=\"harBil|anten\"]').click()");g.wait_for_timeout(500);print('biliyor',f.evaluate("document.querySelector('[data-e=\"harBil|anten\"]').textContent"))
        f.evaluate("document.querySelector('dialog').close()");g.wait_for_timeout(300)
        f.evaluate("location.hash='#plan-mini-gimbal'");g.wait_for_timeout(900)
        f.click('[data-e="basla|mini|gimbal"]');g.wait_for_timeout(700);S('03');f.click('dialog [data-git]');g.wait_for_timeout(1500)
        # ikinci adıma kadar ilerle
        for _ in range(12):
            if 'adım 2 ' in f.evaluate("document.querySelector('#is-yer').textContent"):break
            f.click('[data-e=tmIleri]');g.wait_for_timeout(250)
        for _ in range(3):f.click('[data-e=tmIleri]');g.wait_for_timeout(300)
        # döngü: üç kare al, altyazı değişmemeli
        g.wait_for_timeout(1500);Y=set()
        for _ in range(60):Y.add(f.evaluate("(()=>{const v=document.querySelector('#is-sahne video');return document.querySelector('.yaz').textContent+' | '+(v.paused?'durdu':'oynuyor')})()"));g.wait_for_timeout(130)
        print('döngü',Y);S('04')
        while f.evaluate("!document.querySelector('.oge.sim [data-e=\"usta|kontrol\"]')"):f.click('[data-e=tmIleri]');g.wait_for_timeout(300)
        f.click('[data-e="usta|kontrol"]');g.wait_for_timeout(900)
        f.set_input_files('dialog [data-uf]','/home/claude/app2/r-batarya.jpg');g.wait_for_timeout(700)
        f.click('#u-g');g.wait_for_timeout(1500);g.get_by_role('button',name='Decline').click();g.wait_for_timeout(1500);S('05')
        print('ret',f.evaluate("[document.querySelector('.u-hata')?.innerText,document.querySelector('#u-m').value,document.querySelector('#u-g').textContent,document.querySelectorAll('#u-f img').length]"))
        f.evaluate("document.querySelector('dialog').close()");g.wait_for_timeout(1500)
        # hesap: yerel kayıt silinir, sayfa yeniden açılır
        f.evaluate("addEventListener('pagehide',()=>localStorage.clear())");g.wait_for_timeout(1500);g.goto('about:blank');g.wait_for_timeout(300)
        g,f=sayfa(b,R,E,390,650);g.wait_for_timeout(2500);S('06')
        print('geri geldi',f.evaluate("[document.querySelector('h1')?.textContent,document.querySelector('.devam b')?.textContent,JSON.parse(localStorage.getItem('drone-atolye')||'{}').har]"))
        # izin ver
        f.click('header [data-e="usta"]');g.wait_for_timeout(1000);f.fill('#u-m','Bu ses normal mi?');f.click('#u-g');g.wait_for_timeout(1500);a=g.get_by_role('button',name='Allow');print('izin soruldu',a.count())
        if a.count():a.click()
        g.wait_for_timeout(4500);S('07');print('yanıt',f.evaluate("[...document.querySelectorAll('.bal')].map(x=>x.innerText)"),f.evaluate("document.querySelector('.u-hata')?.innerText"))
        print(json.dumps(g.evaluate("()=>window.__frameEmulator.diag().calls.map(c=>[c.cap,c.method,c.code])")))
        print('\n'.join(x for x in dict.fromkeys(E) if 'Permissions-Policy' not in x and 'allowfullscreen' not in x and 'web-share' not in x) or 'hata yok')
finally:
    s.terminate();s.wait(10)
