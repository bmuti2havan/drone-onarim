# taşma ve küçük dokunma alanı denetimi: 360 px, en büyük yazı
import asyncio,json,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();E=[]
        for W,Y,m in((360,2,'mini'),(320,0,'mavic'),(390,1,'neo')):
            c=await b.new_context(viewport={'width':W,'height':740},device_scale_factor=1,has_touch=True,is_mobile=True,locale='tr-TR');g=await c.new_page()
            g.on('pageerror',lambda e:E.append('HATA '+str(e)));g.on('response',lambda r:E.append(f'{r.status} {r.url}') if r.status>=400 else None)
            await g.add_init_script("if(!localStorage.getItem('drone-atolye'))localStorage.setItem('drone-atolye',JSON.stringify({v:1,m:'%s',el:2,ayar:{az:1,ses:0,yazi:%d}}))"%(m,Y))
            await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(700)
            v=await g.evaluate("fetch('veri.json').then(r=>r.json()).then(v=>({J:Object.keys(v.J['%s']),P:v.P['%s'].map(p=>p.i),B:v.B.map(b=>b.i),Q:Object.keys(v.Q),R:Object.keys(v.R)}))"%(m,m))
            U=['ariza','tamir','defter','parcalar','bilgi','isik','mesaj','aksi','aletler','guven','bakim','sozluk','kaynak','ayar','nasil','hareket','dusme','ara','model']+[f'plan-{m}-{j}' for j in v['J']]+[f'parca-{m}-{i}' for i in v['P']]
            T="""()=>{const w=document.documentElement.scrollWidth,o=[];if(w>innerWidth)for(const e of document.querySelectorAll('#kok *')){const r=e.getBoundingClientRect();if(r.right>innerWidth+1&&!e.closest('.pgal,.tanit-s,.film')&&r.width<innerWidth*1.5){o.push(e.className+':'+(e.textContent||'').slice(0,30));if(o.length>2)break}}
            const k=[...document.querySelectorAll('#kok button,#kok a')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height<36&&!e.classList.contains('soz')&&!e.closest('p')}).map(e=>e.className+':'+e.textContent.slice(0,20)).slice(0,2);
            const y=[...document.querySelectorAll('#kok *')].filter(e=>e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<13&&!e.closest('svg')).map(e=>e.className+getComputedStyle(e).fontSize).slice(0,2);return [w,o,k,y,document.querySelector('h1')?.textContent]}"""
            for u in U:
                await g.evaluate(f"location.hash='#{u}'");await g.wait_for_timeout(70);r=await g.evaluate(T)
                if r[0]>W or r[2] or r[3] or not r[4]:print(W,u,r)
            for e in ['har|'+i for i in ('vida','tirnak','isi','soket','serit','anten','ped','silikon','lehim','tel')]+['olcer','aksilik|karisti','aksilik|bosta','aksilik|ekran','alet|uc','alet|olcu','usta']:
                r=await g.evaluate("async e=>{location.hash='#bilgi';await new Promise(r=>setTimeout(r,60));const b=document.createElement('button');b.dataset.e=e;b.textContent='x';document.querySelector('#kok').append(b);b.click();await new Promise(r=>setTimeout(r,e==='usta'?500:220));const d=document.querySelector('dialog'),i=d?.querySelector('.pen-ic');const o=[];if(i)for(const x of i.querySelectorAll('*')){const q=x.getBoundingClientRect();if(q.right>innerWidth+1&&!x.closest('svg,.sahne,.tanit-s')){o.push(x.className+':'+(x.textContent||'').slice(0,25));if(o.length>2)break}}const k=i?[...i.querySelectorAll('button')].filter(x=>{const q=x.getBoundingClientRect();return q.width&&q.height<36&&!x.classList.contains('soz')}).map(x=>x.textContent.slice(0,20)):[];const w=i?i.scrollWidth>i.clientWidth+1:0;d?.close();return [!!d,w,o,k]}",e)
                if not r[0] or r[1] or r[2] or r[3]:print(W,e,r)
            for q in v['Q']+[]:
                await g.evaluate("""q=>{dispatchEvent(new Event('pagehide'));const k='drone-atolye',d=JSON.parse(localStorage.getItem(k));d.tani={m:d.m,b:'gimbal',yol:[],s:'q:'+q,t:1};localStorage.setItem(k,JSON.stringify(d))}""",q)
                break
            await c.close()
        print('\n'.join(dict.fromkeys(E)) or 'temiz');await b.close()
asyncio.run(main())
