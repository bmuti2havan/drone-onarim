# Yeni bölümler: film (38 plan), görüntü sekmeleri (her adım, her hareket), emin değilim (45 soru)
import asyncio,sys
from playwright.async_api import async_playwright
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
kisa='kisa' in sys.argv
async def main(mot):
    async with async_playwright() as p:
        b=await getattr(p,mot).launch(**({'args':['--autoplay-policy=no-user-gesture-required']} if mot=='chromium' else {}));c=await b.new_context(viewport={'width':390,'height':800},locale='tr-TR',has_touch=True,**({'is_mobile':True} if mot!='firefox' else {}));g=await c.new_page();H=[];g.on('pageerror',lambda e:H.append('HATA '+str(e)[:300]));g.on('console',lambda m:m.type=='error' and H.append(m.text[:300]))
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(500);await g.evaluate(AC%'modelSec|mini')
        V=await g.evaluate("fetch('veri.json').then(r=>r.json()).then(V=>({J:Object.fromEntries(Object.entries(V.J).map(([m,L])=>[m,Object.fromEntries(Object.entries(L).map(([j,o])=>[j,[o.a,o.g]]))])),AC:V.AC,Q:Object.keys(V.Q),Y:Object.fromEntries(Object.entries(V.A).map(([k,a])=>[k,a.y.length]))}))")
        bek=350 if mot=='webkit' else 60;n=0;kart=0
        for m,L in V['J'].items():
            await g.evaluate(AC%f'modelSec|{m}')
            for j,(a,gr) in L.items():
                await g.evaluate(f"location.hash='plan-{m}-{j}'");await g.wait_for_timeout(bek+40)
                k=await g.evaluate("document.querySelector('.fkart small')?.textContent");kart+=bool(k)
                if j in('anakart','pervane','kurulum'):print(m,j,k)
                if gr=='acil' or(kisa and j not in('anakart','pervane')):continue
                await g.evaluate(f"location.hash='film-{m}-{j}'");await g.wait_for_timeout(bek)
                for i in range(len(a)):
                    await g.evaluate(AC%f'fmGit|{i}');await g.wait_for_timeout(bek);n+=1
                    x=await g.evaluate("[document.querySelector('#fm-yer').textContent,document.querySelectorAll('.flis li').length,document.querySelectorAll('.flis li[aria-current]').length,!!document.querySelector('#fm-sahne .tas')]")
                    if x[1]!=V['Y'][a[i]] or x[2]!=1 or not x[3]:H.append(f'film {m} {j} {a[i]} {x}')
        print('film adımı',n,'kartlı plan',kart)
        # sekmeler: tam söküm ve kol planlarında her hareket
        s=0
        for m,j in(('mini','tam'),('mini','kol'),('mini','anakart'),('mavic','tam'),('mavic','kol'),('neo','tam'),('neo','pervane'))[:2 if kisa else 9]:
            await g.evaluate(AC%f'modelSec|{m}');await g.evaluate(AC%f'basla|{m}|{j}');await g.wait_for_timeout(200);await g.evaluate("document.querySelector('dialog [data-git]')?.click()");await g.wait_for_timeout(200)
            for i,k in enumerate(V['J'][m][j][0]):
                if k not in V['AC']:
                    if i%6==0:
                        await g.evaluate(AC%f'adimaGit|{i}');await g.wait_for_timeout(bek);h=await g.evaluate("document.querySelector('#is-aci').hidden")
                        if not h:H.append(f'sekme olmamalı {k}')
                    continue
                await g.evaluate(AC%f'adimaGit|{i}');await g.wait_for_timeout(bek)
                T=await g.evaluate("[...document.querySelectorAll('#is-lis .oge')].map((e,q)=>[q,e.querySelector('.no')?.textContent])")
                for q,_ in T:
                    await g.evaluate(AC%f'tmOge|{q}');await g.wait_for_timeout(20)
                    for t in('o','b'):
                        x=await g.evaluate("t=>{const b=document.querySelector(`[data-e=\"tmAci|${t}\"]`);if(!b||b.disabled)return null;b.click();return [document.querySelector('.aci [aria-pressed=true]').dataset.e,!!document.querySelector('#is-sahne video')]}",t)
                        if x:
                            s+=1;await g.wait_for_timeout(bek)
                            if x[0]!=f'tmAci|{t}' or not x[1]:H.append(f'sekme {k} {q} {t} {x}')
                    r=await g.evaluate("(()=>{const e=document.querySelector('#is-sahne .yukle');return e?.textContent||''})()")
                    if r:H.append(f'video {k} {q}: {r}')
        print('sekme',s)
        for i in V['Q']:
            await g.evaluate(f"(()=>{{const k='drone-atolye',D=JSON.parse(localStorage.getItem(k));D.tani={{m:D.m,b:'bilmiyorum',yol:[],s:'q:{i}',t:Date.now()}};localStorage.setItem(k,JSON.stringify(D))}})()")
        e=0
        for bel in('bilmiyorum','acilmiyor','kalkmiyor','motor','gimbal','goruntu','kumanda','kol','kayiyor','dustu'):
            await g.evaluate(AC%f'bul|{bel}');await g.wait_for_timeout(120)
            for d in range(7):
                if not await g.evaluate("!!document.querySelector('[data-e=emin]')"):break
                await g.evaluate(AC%'emin');await g.wait_for_timeout(120);e+=1
                x=await g.evaluate("[document.querySelectorAll('.emn .cevap').length,document.querySelectorAll('.emn small').length,!!document.querySelector('dialog [data-din]')]")
                if x[0]!=x[1] or not x[2]:H.append(f'emin {bel} {x}')
                await g.evaluate("document.querySelector('dialog .dug.ana').click()");await g.wait_for_timeout(120)
        print('emin sayfası',e);print(mot,H[:12] or 'temiz');await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else 'chromium'))
