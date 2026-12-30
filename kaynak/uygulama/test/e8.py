from e1 import *
s,R=ac()
try:
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(R['cdp']);E=[]
        g,f=sayfa(b,R,E,390,650)
        print('events',json.dumps(g.evaluate("()=>window.__frameEmulator.diag().events")))
        print('iframe',g.evaluate("()=>[...document.querySelectorAll('iframe')].map(i=>[i.getAttribute('allow'),i.getAttribute('sandbox'),i.allowFullscreen])"))
        f.click('[data-e="modelSec|mini"]');g.wait_for_timeout(1500)
        print('pp',f.evaluate("""()=>{const o={};for(const n of ['clipboard-write','clipboard-read','screen-wake-lock','autoplay','camera','microphone','fullscreen','web-share','picture-in-picture','geolocation'])try{o[n]=document.featurePolicy?.allowsFeature(n)}catch(e){o[n]=String(e)};return o}"""))
        print('origin',f.evaluate("[self.origin,isSecureContext,crossOriginIsolated,typeof indexedDB,navigator.storage?1:0,typeof navigator.share,typeof navigator.vibrate]"))
        f.evaluate("window.__k=null;document.addEventListener('click',()=>{},true)")
        f.evaluate("location.hash='#ariza'")
        # kopyala
        f.evaluate("""()=>{const b=document.createElement('button');b.id='tst';b.textContent='x';b.style.cssText='position:fixed;left:10px;top:200px;z-index:99;width:60px;height:60px';b.onclick=async()=>{try{await navigator.clipboard.writeText('dene');__k='tamam'}catch(e){__k=e.name+': '+e.message}
          const w=navigator.wakeLock?await navigator.wakeLock.request('screen').then(()=> 'wl ok',e=>e.name+': '+e.message):'yok';__k+=' | '+w;
          const a=new Audio('ses-01.mp3');a.muted=false;try{await a.play();await new Promise(r=>setTimeout(r,900));__k+=' | ses '+a.currentTime.toFixed(2);a.pause()}catch(e){__k+=' | ses '+e.name+e.message}
          try{const y=await fetch('ses-02.mp3');const bl=await y.arrayBuffer();const u=URL.createObjectURL(new Blob([bl.slice(0,60000)],{type:'audio/mpeg'}));const c=new Audio(u);await c.play();await new Promise(r=>setTimeout(r,700));__k+=' | blob '+c.currentTime.toFixed(2);c.pause()}catch(e){__k+=' | blob '+e.name+e.message}
          try{const q=indexedDB.open('zz',1);await new Promise((o,x)=>{q.onsuccess=o;q.onerror=()=>x(q.error)});__k+=' | idb ok'}catch(e){__k+=' | idb '+e}};document.body.append(b)}""")
        f.click('#tst');g.wait_for_timeout(5000);print(f.evaluate("__k"))
        print('\n'.join(dict.fromkeys(E)) or 'hata yok')
finally:
    s.terminate();s.wait(10)
