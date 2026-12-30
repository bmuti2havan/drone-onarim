import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=await b.new_page();await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(500)
        r=await g.evaluate("""async()=>{const v=await (await fetch('veri.json')).json(),N=v.NR,E=[];let n=0,top=0;const c=new OfflineAudioContext(1,24000,24000);const B=[];for(const f of N.p){const q=await fetch(f);if(!q.ok)E.push('yok '+f);B.push(await q.arrayBuffer())}
        for(const [k,a] of Object.entries(v.A)){const s=N.s[k];if(!s){E.push('ses yok '+k);continue}for(const t of ['t','ok','n',...(a.w?['w']:[]),...a.y.map((_,i)=>'y'+i)])if(!s[1][t])E.push(k+' '+t+' yok')}
        for(const q of Object.keys(v.Q))if(!N.s['q:'+q])E.push('q '+q);for(const q of Object.keys(v.R))if(!N.s['r:'+q])E.push('r '+q);
        for(const [i,h] of Object.entries(v.E)){const s=N.s['h:'+i];if(!s){E.push('h '+i);continue}for(const t of ['a','ok','h',...h.y.map((_,q)=>'y'+q)])if(!s[1][t])E.push('h:'+i+' '+t)}
        const g=Math.max(...Object.values(v.J).flatMap(J=>Object.values(J).map(o=>o.a.filter(k=>v.A[k].v).length)));for(let i=1;i<=g;i++)for(const x of ['al','koy'])if(!N.s._[1][x+i])E.push(x+i);
        let i=0;for(const [k,s] of Object.entries(N.s))for(const [t,o] of Object.entries(s[1])){n++;if(o[0]+o[1]>B[s[0]].byteLength)E.push('taşma '+k+t);if(i++%6===0){try{const d=await c.decodeAudioData(B[s[0]].slice(o[0],o[0]+o[1]));top++;if(d.duration<.4)E.push('kısa '+k+t+d.duration)}catch(e){E.push('çözülmedi '+k+t)}}}
        return {n,cozulen:top,g,E:E.slice(0,30)}}""");print(json.dumps(r,ensure_ascii=False));await b.close()
asyncio.run(main())
