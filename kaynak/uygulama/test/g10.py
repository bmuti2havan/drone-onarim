# Bütün ekran üreticilerini her model için çağırır; undefined, NaN, boş hedef arar
import asyncio,json
from playwright.async_api import async_playwright
async def main():
    js=open('/tmp/app4.js',encoding='utf8').read().replace('acilis();\n','')
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':390,'height':800});await g.goto('http://localhost:8140/index.html');await g.wait_for_timeout(500)
        r=await g.evaluate("""async js=>{const f=new Function(js+';return {EKR,D,EY,set:v=>V=v,sonucCiz,takilHtml,akis,gozler,A,yeniKayit,ara,mesajAra,isBul,setD:x=>{D={...D,...x}},getD:()=>D,cizimi,kucuk,mesajSat,oturumlar,aksIcin,mesajHedef,satirIs,temizle,raporMetni}');const o=f();const v=await (await fetch('veri.json')).json();o.set(v);const E=[],bak=(ad,h)=>{const t=String(h);for(const z of ['undefined','NaN','[object','null ','>null','Infinity'])if(t.includes(z))E.push(ad+' içinde '+z+': '+t.slice(Math.max(0,t.indexOf(z)-60),t.indexOf(z)+40));for(const m of t.matchAll(/data-e="([^"|]+)/g))if(!o.EY[m[1]])E.push(ad+' eylem yok: '+m[1]);for(const m of t.matchAll(/src="([^"]+\\.webp|[^"]+\\.jpg)"/g))R.add(m[1]);for(const m of t.matchAll(/href="([^"#][^"]*\\.(?:webp|jpg))"/g))R.add(m[1]);for(const m of t.matchAll(/href="#([^"]+)"/g))if(!o.EKR[m[1].split('-')[0]])E.push(ad+' bağ yok: '+m[1])},R=new Set;let n=0;
        for(const m of ['mini','mavic','neo'])for(const el of [0,1,4]){o.setD({m,el,kay:{},hazir:{},dus:{},tani:null});
         const S={hareket:[[]],ariza:[[]],tamir:[[]],defter:[[]],parcalar:[[]],bilgi:[[]],isik:[[]],mesaj:[[]],aksi:[[]],aletler:[[]],guven:[[]],bakim:[[]],sozluk:[[]],kaynak:[[]],ayar:[[]],nasil:[[]],dusme:[[]],ara:[[]],model:[[]],plan:Object.keys(v.J[m]).map(j=>[m,j]),parca:v.P[m].map(q=>[m,q.i])};
         for(const [k,L] of Object.entries(S))for(const a of L){try{bak(m+' '+k+' '+a,o.EKR[k].ciz(...a));n++}catch(e){E.push(m+' '+k+' '+a+' HATA '+e.message)}}
         for(const q of Object.keys(v.Q)){o.getD().tani={m,b:'gimbal',yol:[],s:'q:'+q,t:1};try{bak(m+' soru '+q,o.EKR.bul.ciz());n++}catch(e){E.push(m+' soru '+q+' HATA '+e.message)}}
         for(const q of Object.keys(v.R)){const T={m,b:'gimbal',yol:[['gi1',1]],yap:[0],s:'r:'+q,t:1};o.getD().tani=T;try{bak(m+' sonuç '+q,o.sonucCiz(T));n++}catch(e){E.push(m+' sonuç '+q+' HATA '+e.message)}}
         o.getD().dus={[m]:Object.fromEntries(v.D.map(d=>[d[0],0]))};bak(m+' düşme',o.EKR.dusme.ciz());
         for(const h of v.H)bak(m+' uyarı '+h.en,o.mesajSat(h,-1));
         for(const [j,J] of Object.entries(v.J[m])){const r=o.yeniKayit(m,j);o.getD().kay={[r.id]:r};bak(m+' is '+j,o.EKR.is.ciz(r.id));for(const k of J.a){r.tam[k]=1;o.akis(k,r);bak(m+' küçük '+k,o.kucuk(k,m));o.aksIcin(k)}bak(m+' bitis '+j,o.EKR.bitis.ciz(r.id));bak(m+' kayit '+j,o.EKR.kayit.ciz(r.id));bak('rapor',o.raporMetni(r));bak('temizle',JSON.stringify(o.temizle(JSON.parse(JSON.stringify(r)))));n++}}
        const X=[];for(const u of R){const q=await fetch(u,{method:'HEAD'});if(!q.ok)X.push(u)}
        o.setD({m:'mini'});const Y={};for(const q of ['kamera titriyor','pil bitti','kanat kırıldı','suya düştü','40002','gimbal stuck','anten ucu','kapak açılmıyor','lehim','güncelleme takıldı','vida bozuldu','fan','wifi'])Y[q]=o.ara(q).slice(0,3).map(z=>z.tur+': '+z.ad);
        return {n,gorsel:R.size,E:[...new Set(E)].slice(0,40),X,Y}}""",js)
        print(json.dumps(r,ensure_ascii=False,indent=1));await b.close()
asyncio.run(main())
