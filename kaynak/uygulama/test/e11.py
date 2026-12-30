# Gerçek görünümde soket ve lehim haritası
import sys;sys.path.insert(0,'/home/claude/app3/test')
from e1 import *
s,R=ac()
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        g,f=sayfa(b,R,E,390,650);S=lambda n:g.screenshot(path=f'ek/e11_{n}.png')
        f.click('[data-e="modelSec|mini"]');g.wait_for_timeout(1200)
        for h in('soketler','soketler|L'):
            f.evaluate(AC%h);g.wait_for_timeout(1200);S(h.replace('|','')+'0');print(h,f.evaluate("[document.querySelectorAll('#skh .sk').length,document.querySelector('#skh image').getBoundingClientRect().width>50,document.querySelector('#sk-pan').innerText.replace(/\\n+/g,' | ')]"))
            f.click('[data-sira]');n=0
            while f.evaluate("!!document.querySelector('[data-tamam]')") and n<12:
                g.wait_for_timeout(600)
                if n==1:S(h.replace('|','')+'1')
                if n==0:f.click('[data-ses]');g.wait_for_timeout(1500);print('  ses',f.evaluate("document.querySelector('[data-ses]')?.getAttribute('aria-pressed')"))
                f.click('[data-tamam]');n+=1
            g.wait_for_timeout(400);print('  ',n,f.evaluate("document.querySelector('#sk-pan').innerText.replace(/\\n+/g,' | ')"));f.evaluate("document.querySelector('dialog').close()");g.wait_for_timeout(300)
        f.evaluate("location.hash='#parca-mini-imu'");g.wait_for_timeout(900);f.evaluate("document.querySelector('[data-e^=soketler]').scrollIntoView({block:'center'})");g.wait_for_timeout(400);S('parca')
        print('\n'.join(dict.fromkeys(E)) or 'temiz')
finally:kapat(s) if 'kapat' in globals() else s.terminate()
