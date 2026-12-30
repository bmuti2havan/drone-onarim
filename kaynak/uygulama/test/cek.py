# Kullanım: cek.py çıktı.jpg en boy ölçek  eylem;eylem;...   eylem: e:data-e | h:hash | j:js | b:ms | s (kare al)
import asyncio,sys,io
from playwright.async_api import async_playwright
from PIL import Image
AC="(()=>{const b=document.createElement('button');b.dataset.e='%s';document.body.append(b);b.click();b.remove()})()"
async def main(cik,en,boy,olc,isl):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':en,'height':boy},device_scale_factor=olc,locale='tr-TR',has_touch=True,is_mobile=True,color_scheme='light');g=await c.new_page();g.on('pageerror',lambda e:print('HATA',e));g.on('console',lambda m:m.type=='error' and print('KONSOL',m.text));G=[]
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(500)
        for x in isl:
            t,_,v=x.partition(':')
            if t=='e':await g.evaluate(AC%v);await g.wait_for_timeout(250)
            elif t=='h':await g.evaluate(f"location.hash='{v}'");await g.wait_for_timeout(300)
            elif t=='j':
                r=await g.evaluate(v);await g.wait_for_timeout(150)
                if r is not None:print(r)
            elif t=='b':await g.wait_for_timeout(int(v))
            elif t=='s':G.append(Image.open(io.BytesIO(await g.screenshot(full_page=(v=='tam')))).convert('RGB'))
        H=max(i.height for i in G);W=Image.new('RGB',(sum(i.width+12 for i in G)-12,H),'#777');x=0
        for i in G:W.paste(i,(x,0));x+=i.width+12
        W.save(cik,quality=87);print(W.size);await b.close()
a=sys.argv;asyncio.run(main(a[1],int(a[2]),int(a[3]),float(a[4]),[z for z in a[5].split(';;') if z]))
