# Gerçek görünümde: film, görüntü sekmeleri, halka, emin değilim
import sys;sys.path.insert(0,'/home/claude/app3/test')
from e1 import *
s,R=ac()
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        g,f=sayfa(b,R,E,390,650);S=lambda n:g.screenshot(path=f'ek/e12_{n}.png')
        f.click('[data-e="modelSec|mini"]');g.wait_for_timeout(900);f.evaluate("location.hash='#plan-mini-gimbal'");g.wait_for_timeout(700)
        f.evaluate("document.querySelector('.fkart').scrollIntoView({block:'center'})");g.wait_for_timeout(300);S('kart');f.click('.fkart');g.wait_for_timeout(2500);S('film1')
        D=lambda:f.evaluate("[document.querySelector('#fm-yer')?.textContent,[...document.querySelectorAll('.flis li')].findIndex(l=>l.hasAttribute('aria-current')),+(document.querySelector('#fm-sahne video')?.currentTime||0).toFixed(2),document.querySelector('.hlk')?.classList.contains('ac'),document.querySelector('#fm-oy')?.innerText.trim()]")
        for q in range(10):print(D(),end=' ');g.wait_for_timeout(1500)
        print();f.click('#fm-sahne .tas');g.wait_for_timeout(400);print('dokununca',D());f.click('[data-e=fmOy]');g.wait_for_timeout(900);print('sürdür',D());f.click('[data-e="fmAdim|1"]');g.wait_for_timeout(1300);print('sonraki',D());f.click('[data-e=fmSes]');g.wait_for_timeout(500);print('ses',f.evaluate("document.querySelector('#fm-ses').getAttribute('aria-label')"));f.click('[data-e=fmSes]')
        f.evaluate(AC%'basla|mini|gimbal');g.wait_for_timeout(700);f.evaluate("document.querySelector('dialog [data-git]').click()");g.wait_for_timeout(900);f.evaluate(AC%'adimaGit|7');g.wait_for_timeout(900);f.evaluate(AC%'tmOge|3');g.wait_for_timeout(500)
        for t in('o','bu'):
            f.click(f'[data-e="tmAci|{t}"]');g.wait_for_timeout(2300);S('aci_'+t);print(t,f.evaluate("[document.querySelector('.aci [aria-pressed=true]')?.innerText,document.querySelector('#is-sahne .yaz').innerText,+document.querySelector('#is-sahne video').currentTime.toFixed(2),document.querySelector('#is-sahne .tas').style.getPropertyValue('--z')]"))
        f.click('[data-e=tmTakil]');g.wait_for_timeout(600);S('takil');f.evaluate("document.querySelector('dialog').close()");g.wait_for_timeout(200)
        f.evaluate(AC%'bul|gimbal');g.wait_for_timeout(500);f.click('[data-e=emin]');g.wait_for_timeout(1800);S('emin');print('emin okunan',f.evaluate("[document.querySelector('.okunan')?.innerText.slice(0,60),document.querySelector('[data-din]')?.innerText]"))
        print('\n'.join(dict.fromkeys(E)) or 'temiz')
finally:s.terminate()
