import re
from playwright.sync_api import sync_playwright
ac=lambda g,e:g.evaluate("(e)=>{const b=document.createElement('button');b.dataset.e=e;document.body.append(b);b.click();b.remove()}",e)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_context(viewport={'width':390,'height':844},locale='tr-TR',is_mobile=True,has_touch=True).new_page();E=[];n=0
    g.on('pageerror',lambda e:E.append(str(e)));g.on('response',lambda r:r.status>=400 and E.append(f'{r.status} {r.url}'))
    V=g.request.get('http://localhost:8140/veri.json');V=V.json() if V.ok else None
    for m in('mini','mavic','neo'):
        g.goto('http://localhost:8140/?'+m);g.wait_for_timeout(700)
        for h in['ariza','tamir','defter','parcalar','bilgi','isik','aksi','aletler','guven','bakim','sozluk','kaynak','ayar','mesaj','hareket','kalibrasyon','kat-'+m+'-0']+([f'plan-{m}-{j}' for j in V['J'][m]] if V else []):
            g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(150);t=g.inner_text('body')
            if 'açılamadı' in t or 'undefined' in t or g.evaluate('document.documentElement.scrollWidth')>390:E.append(m+h+str((re.findall('.{30}(?:açılamadı|undefined).{20}',t),g.evaluate('document.documentElement.scrollWidth'))))
            if re.search('fpv|Betaflight',t,re.I):E.append('FPV sızdı '+m+' '+h+' '+re.search('.{20}(fpv|Betaflight).{10}',t+' '*20,re.I|re.S)[0])
        for j in(list(V['J'][m])[:4] if V else []):
            ac(g,f'basla|{m}|{j}');g.wait_for_timeout(300);d=g.locator('dialog [data-git]');d.count() and d.click();g.wait_for_timeout(200)
            for q in range(300):
                if 'bitis' in g.evaluate('location.hash') or not g.locator('.is-alt .ana').count():break
                g.locator('.is-alt .ana').click();n+=1;g.wait_for_timeout(35)
            if 'bitis' not in g.evaluate('location.hash'):E.append('takıldı '+m+j)
    print(n,'hata',len(E),E[:8]);b.close()
