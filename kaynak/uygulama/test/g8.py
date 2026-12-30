import asyncio,json
from playwright.async_api import async_playwright
MOCK="""(()=>{const depo=JSON.parse(sessionStorage.getItem('__db')||'{}');const din=[];const kay=()=>sessionStorage.setItem('__db',JSON.stringify(depo));window.__cagri=[];
const snap=c=>({metadata:{fromCache:false,hasPendingWrites:false},docs:Object.entries(depo).filter(([k])=>k.startsWith(c+'/')).map(([k,v])=>({id:k.split('/').pop(),exists:true,data:()=>Object.freeze(JSON.parse(JSON.stringify(v))),metadata:{fromCache:false}})),docChanges:()=>[]});
const db={collection:c=>({doc:id=>({set:async v=>{if(window.__yazma)throw{code:'invalid_argument'};__cagri.push(['set',c,id]);depo[c+'/'+id]=v;kay();din.forEach(f=>f())}}),onSnapshot:(n,e)=>{const f=()=>setTimeout(()=>n(snap(c)),20);din.push(f);setTimeout(()=>n({...snap(c),metadata:{fromCache:true,hasPendingWrites:false}}),5);setTimeout(f,300);return()=>{}}})};
const sample=async(m,o)=>{__cagri.push(['sample',m,Object.keys(o),o.webSearch,o.images?.length]);await new Promise(r=>setTimeout(r,500));const t='Önce bataryayı çıkarın.\\n1. Ucu değiştirin.\\n2. Dik tutup bastırın. <b>kalın</b>';for(let i=10;i<t.length;i+=18){if(o.signal.aborted)throw{code:'cancelled',text:t.slice(0,i)};o.onText({text:t.slice(0,i),delta:''});await new Promise(r=>setTimeout(r,60))}return {text:t,truncated:false,sources:o.webSearch?[{url:'https://example.com/a',title:'Örnek <i>'},{url:'javascript:alert(1)',title:'kötü'}]:undefined}};
sample.limits=async()=>({maxPromptBytes:262144,images:{maxCount:4,maxInputBytes:2e7,mediaTypes:['image/jpeg']},webSearch:true});
window.claude={use:async n=>({db,user:{id:async()=>'u_1'},sample,downloads:{save:async x=>{__cagri.push(['save',x.filename,x.data.length]);window.__dosya=x.data;return{status:'saved'}}}})[n]??null}})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='tr-TR')
        g=await c.new_page();E=[]
        g.on('console',lambda m:E.append(m.type+': '+m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append('HATA '+str(e)))
        await g.add_init_script(MOCK)
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(700);await g.click('[data-e="modelSec|mini"]');await g.wait_for_timeout(900)
        await g.evaluate("location.hash='#plan-mini-ustkapak'");await g.wait_for_timeout(400);await g.click('[data-e="basla|mini|ustkapak"]');await g.wait_for_timeout(300);await g.click('dialog [data-git]');await g.wait_for_timeout(500)
        for _ in range(3):await g.click('[data-e=tmIleri]');await g.wait_for_timeout(200)
        await g.click('[data-e=tmTakil]');await g.wait_for_timeout(400);await g.click('dialog [data-e="usta|adim"]');await g.wait_for_timeout(600);await g.screenshot(path='ek/u00.png')
        await g.fill('#u-m','Vida dönmüyor, ne yapayım?');await g.click('#u-ag');await g.set_input_files('dialog [data-uf]','/home/claude/app2/r-batarya.jpg');await g.wait_for_timeout(400);await g.click('#u-g');await g.wait_for_timeout(300);await g.screenshot(path='ek/u01.png');await g.wait_for_timeout(1600);await g.screenshot(path='ek/u02.png')
        q=await g.evaluate("__cagri.filter(x=>x[0]=='sample')");print(q[0][1][0]['content'][:1500]);print(q[0][1][1:],q[0][2:])
        for d in await g.query_selector_all('dialog [data-kapat]'):
            try:await d.click(timeout=800)
            except Exception:pass
        await g.wait_for_timeout(1800);print(await g.evaluate("__cagri.filter(x=>x[0]=='set').map(x=>x[1]+'/'+x[2])"))
        # başka cihaz: yerel depo silinir, hesaptan geri gelir
        await g.evaluate("localStorage.clear()");await g.evaluate("onpagehide=null");await g.goto('about:blank')
        await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(300);await g.evaluate("localStorage.clear()")
        g2=g;await g2.reload();await g2.wait_for_timeout(1500);print('yerel',await g2.evaluate("localStorage.getItem('drone-atolye')?.slice(0,300)"));await g2.screenshot(path='ek/u03.png')
        print(await g2.evaluate("document.querySelector('h1')?.textContent"))
        await g2.evaluate("location.hash='#defter'");await g2.wait_for_timeout(500);await g2.screenshot(path='ek/u04.png')
        x=await g2.query_selector('[data-e^="git|kayit"]')
        if x:
            await x.click();await g2.wait_for_timeout(600);y=await g2.query_selector('#k-indir');print('indir görünür',await y.is_visible());await y.click();await g2.wait_for_timeout(700);print(await g2.evaluate("__cagri.filter(x=>x[0]=='save')"));open('ek/rapor.html','w').write(await g2.evaluate("window.__dosya||''"))
        await g2.evaluate("location.hash='#ayar'");await g2.wait_for_timeout(400);await g2.click('[data-e=yedekAl]');await g2.wait_for_timeout(400);print(await g2.evaluate("__cagri.filter(x=>x[0]=='save')"));await g2.evaluate("document.querySelector('[data-e=yedekAl]').scrollIntoView({block:'center'})");await g2.wait_for_timeout(200);await g2.screenshot(path='ek/u05.png')
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
