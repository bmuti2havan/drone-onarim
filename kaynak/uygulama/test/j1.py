# Kaldırılanlar: hiçbir ekranda fotoğraf ekleme / usta girişi kalmadı mı, ekranlar hatasız mı
import asyncio
from playwright.async_api import async_playwright
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
ARA="()=>[...document.querySelectorAll('input[type=file],[data-e^=usta],[data-foto],[data-uf]')].filter(e=>!e.accept?.includes('json')).map(e=>e.outerHTML.slice(0,120))"
KEL="()=>(document.body.innerText.match(/.{0,40}(yapay zek|Ustaya sor|Fotoğraf ekle|Fotoğraf çek|Fotoğrafla sor|Claude).{0,40}/gi)||[])"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':800},locale='tr-TR',has_touch=True,is_mobile=True);g=await c.new_page();H=[];g.on('pageerror',lambda e:H.append('HATA '+str(e)));g.on('console',lambda m:m.type=='error' and H.append(m.text))
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(500);await g.evaluate(AC%'modelSec|mini');n=0
        async def bak(ad):
            nonlocal n;n+=1;x=await g.evaluate(ARA);y=await g.evaluate(KEL)
            if x or y:H.append(f'{ad}: {x} {y}')
        for h in ('ariza','tamir','defter','parcalar','bilgi','ara','mesaj','nasil','ayar','aksi','dusme','plan-mini-gimbal','plan-mavic-kol','isik','aletler','guven','bakim','sozluk','kaynak'):
            await g.evaluate(f"location.hash='{h}'");await g.wait_for_timeout(120);await bak(h)
        await g.evaluate("location.hash='ara'");await g.wait_for_timeout(150);await g.fill('#aq','zzqqxx');await g.wait_for_timeout(200);await bak('arama boş')
        await g.evaluate("location.hash='mesaj'");await g.wait_for_timeout(150);await g.fill('#mq','zzqqxx');await g.wait_for_timeout(200);await bak('uyarı boş')
        for i in ('gimbal','bilmiyorum'):
            await g.evaluate(AC%f'bul|{i}');await g.wait_for_timeout(150);await bak('soru '+i)
        await g.evaluate(AC%'sonucAc|gimbal_kablo');await g.wait_for_timeout(150);await bak('sonuç');await g.evaluate(AC%'duzeldi|0');await g.wait_for_timeout(150);await bak('sürüyor');await g.evaluate("document.querySelector('dialog')?.close()")
        for i in ('bosta','farkli','acilmadi','hata','ters','karisti'):
            await g.evaluate(AC%f'aksilik|{i}');await g.wait_for_timeout(100);await bak(i);await g.evaluate("document.querySelector('dialog')?.close()")
        for m,j in (('mini','anakart'),('mavic','kol'),('neo','esc')):
            await g.evaluate(AC%f'modelSec|{m}');await g.wait_for_timeout(100);await g.evaluate(AC%f'basla|{m}|{j}');await g.wait_for_timeout(250);await bak('hazırlık');await g.evaluate("document.querySelector('dialog [data-git]')?.click()");await g.wait_for_timeout(300)
            for q in range(400):
                y=await g.evaluate("()=>{if(!document.querySelector('.is'))return location.hash;const d=document.querySelector('dialog');if(d){(d.querySelector('.dug.ana')||d.querySelector('[data-kapat]')).click();return 'd'}const b=document.querySelector('.is-alt .ana');b.click();return (document.querySelector('.is h1')||{}).textContent}")
                await g.wait_for_timeout(15)
                if q%6==0:await bak(f'{m} {j} {q}')
                if q==20:
                    await g.evaluate(AC%'tmTakil');await g.wait_for_timeout(150);await bak('takıldım');print(await g.evaluate("document.querySelector('dialog .pen-ic').innerText.slice(-230)"));await g.evaluate("document.querySelector('dialog')?.close()")
                    await g.evaluate(AC%'tmMenu');await g.wait_for_timeout(150);await bak('menü');await g.evaluate("document.querySelector('dialog')?.close()")
                if y and str(y).startswith('#'):break
            await g.wait_for_timeout(150);await bak('bitiş');print(m,j,y,q,await g.evaluate("document.querySelector('.rakam')?.innerText"));await g.evaluate("document.querySelector('[data-e^=\"git|kayit\"]').click()");await g.wait_for_timeout(200);await bak('kayıt')
        print(n,'ekran bakıldı',H or 'temiz');await b.close()
asyncio.run(main())
