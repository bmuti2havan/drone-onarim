# bütün FPV ekranlarını ve adımlarını gezer, hata ve kırık dosya arar
import sys,re
sys.path.insert(0,'/home/claude/app3/data');import fpv,fpv6
MD=sys.argv[2] if len(sys.argv)>2 else 'fpv'
if MD=='fpv6':
    class X:pass
    o=fpv;X.J=fpv6.J;X.P=fpv6.P;X.B=fpv6.B;X.SH=fpv6.SH;X.KT=fpv6.KT;fpv=X
from playwright.sync_api import sync_playwright
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8140/'
ac=lambda g,e:g.evaluate("(e)=>{const b=document.createElement('button');b.dataset.e=e;document.body.append(b);b.click();b.remove()}",e)
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},locale='tr-TR',has_touch=True,is_mobile=True);g=c.new_page();E=[];K=set();T={'n':0}
    g.on('pageerror',lambda e:E.append('JS '+str(e)));g.on('console',lambda m:m.type=='error' and E.append('KON '+m.text[:200]));g.on('response',lambda r:r.status>=400 and E.append(f'{r.status} {r.url}'))
    g.goto(U+'?'+MD);g.wait_for_timeout(900);print(g.inner_text('h1'))
    Y=['ariza','liste','sorun','defter','parcalar','bilgi','isik','aksi','aletler','guven','bakim','sozluk','kaynak','ayar','mesaj','ara','hareket','nasil','tamir','kalibrasyon']+[f'plan-{MD}-{j}' for j in fpv.J]+[f'parca-{MD}-{x["i"]}' for x in fpv.P]+[f'kat-{MD}-{i}' for i in range(4)]
    for h in Y:
        g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(180);t=g.inner_text('body');w=g.evaluate('document.documentElement.scrollWidth')
        if 'Bu sayfa açılamadı' in t or 'undefined' in t or 'NaN' in t or w>390:E.append(f'EKRAN {h} {w} '+str(re.findall('.{30}(?:undefined|NaN).{20}',t)[:2]))
        if h not in('kalibrasyon','hareket','aksi','aletler','ayar','nasil','sozluk'):K|={(h,x) for x in re.findall(r'.{0,40}(?:DJI|Gimbal|gimbal|tamir\b).{0,30}',t)}
    for x in fpv.B:
        ac(g,'bul|'+x['i']);g.wait_for_timeout(150)
        for q in range(4):
            o=g.locator('.cevap')
            if not o.count():break
            o.last.click();g.wait_for_timeout(120)
        if not g.locator('.adimc').count():E.append('ARIZA '+x['i'])
    for i,h in fpv.SH.items():
        for n in range(len(h['n'])):
            ac(g,'soketler|'+('L' if i==MD+'-l' else '')+str(n));g.wait_for_timeout(60);g.evaluate("document.querySelectorAll('dialog').forEach(d=>d.close())")
    for j,o in fpv.J.items():
        ac(g,f'basla|{MD}|{j}');g.wait_for_timeout(250)
        d=g.locator('dialog [data-git]')
        if d.count():d.click();g.wait_for_timeout(250)
        for n in range(200):
            if 'bitis' in g.evaluate('location.hash'):break
            a=g.locator('.is-alt .ana')
            if not a.count():E.append('TAKILDI '+j);break
            if n%6==0:
                g.wait_for_timeout(250)
                if g.locator('.sahne video').count() and g.evaluate("document.querySelector('.sahne video').error!==null"):E.append('VIDEO '+j)
            a.click();g.wait_for_timeout(45);T['n']+=1
        t=g.inner_text('body');'undefined' in t and E.append('BITIS '+j)
    g.evaluate("location.hash='ariza'");g.wait_for_timeout(400);print(g.inner_text('.fy-y'),T,'hata',len(E),sorted(set(E))[:12]);print(K);g.screenshot(path='/tmp/son.png');b.close()
