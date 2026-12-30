import asyncio,re
from playwright.async_api import async_playwright
MOCK=re.search(r'MOCK="""(.*?)"""',open('test/g8.py').read(),re.S)[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='tr-TR')
        g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)))
        await g.add_init_script(MOCK)
        S=lambda n:g.screenshot(path=f'ek/h2_{n}.png')
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(700);await g.click('[data-e="modelSec|mini"]');await g.wait_for_timeout(700)
        await g.evaluate("document.querySelector('[data-e=\"bul|bilmiyorum\"]').scrollIntoView({block:'center'})");await g.wait_for_timeout(300);await S('00')
        await g.click('[data-e="bul|bilmiyorum"]');await g.wait_for_timeout(400);await S('01')
        for i in (1,1,1,2):await g.click(f'[data-e="cevap|{i}"]');await g.wait_for_timeout(250)
        await S('02');await g.click('[data-e="cevap|0"]');await g.wait_for_timeout(300);await S('03')
        await g.evaluate("location.hash='#plan-mini-kol'");await g.wait_for_timeout(500);await g.evaluate("document.querySelector('.harz').scrollIntoView({block:'center'})");await g.wait_for_timeout(300);await S('04')
        await g.click('.harz [data-e^="har|soket"]');await g.wait_for_timeout(1500);await S('05');await g.evaluate("document.querySelector('dialog .pen-ic').scrollTo(0,620)");await g.wait_for_timeout(900);await S('06');await g.click('dialog [data-kapat]');await g.wait_for_timeout(200)
        await g.evaluate("location.hash='#plan-mini-ustkapak'");await g.wait_for_timeout(400);await g.click('[data-e="basla|mini|ustkapak"]');await g.wait_for_timeout(400);await S('07');await g.click('dialog [data-git]');await g.wait_for_timeout(500)
        await g.evaluate("(async()=>{for(let i=0;i<6;i++){document.querySelector('[data-e=tmIleri]').click();await new Promise(r=>setTimeout(r,150))}})()");await g.wait_for_timeout(1500)
        for i in range(3):
            t=await g.evaluate("document.querySelector('.oge.sim .buy').textContent");print(t)
            if 'vidayı sökün' in t:break
            await g.click('[data-e=tmIleri]');await g.wait_for_timeout(300)
        await g.wait_for_timeout(700);await S('08')
        for i in range(8):
            if await g.query_selector('.oge.sim [data-e^="olcer|"]'):break
            await g.click('[data-e=tmIleri]');await g.wait_for_timeout(300)
        await g.wait_for_timeout(700);await S('09');await g.click('.oge.sim [data-e^="olcer|"]');await g.wait_for_timeout(500);await S('10');await g.click('[data-tamam]');await g.wait_for_timeout(300)
        bx=await (await g.query_selector('.olc-alan')).bounding_box();await g.mouse.move(bx['x']+100,bx['y']+40);await g.mouse.down();await g.mouse.move(bx['x']+80,bx['y']+40);await g.mouse.up();await g.wait_for_timeout(200);await S('11');await g.click('[data-yaz]');await g.wait_for_timeout(300);await S('12');await g.click('dialog [data-kapat]');await g.wait_for_timeout(300);await S('13')
        await g.click('[data-e=tmIleri]');await g.wait_for_timeout(700);await S('14');await g.click('[data-e="usta|kontrol"]');await g.wait_for_timeout(700);await S('15')
        await g.set_input_files('dialog [data-uf]','/home/claude/app2/r-batarya.jpg');await g.wait_for_timeout(500);await S('16');await g.click('#u-g');await g.wait_for_timeout(2500);await S('17')
        q=await g.evaluate("__cagri.filter(x=>x[0]=='sample')");print(q[0][1][0]['content'][-900:]);print(q[0][2:])
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
