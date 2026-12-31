// Android uygulamasında (window.Cihaz varken) tarayıcıda olmayan özellikleri telefona bağlar. Sitede bir şey yapmaz.
(()=>{const C=window.Cihaz;if(!C)return;document.documentElement.classList.add('uygulama');
 Element.prototype.requestFullscreen=function(){C.tam(true);return Promise.resolve()};
 try{const o=screen.orientation;Object.defineProperty(o,'lock',{configurable:true,value:v=>{C.yan(String(v).startsWith('landscape'));return Promise.resolve()}});Object.defineProperty(o,'unlock',{configurable:true,value:()=>{C.yan(false);C.tam(false)}})}catch{}
 let n=0;const kilit={request:async()=>{n++;C.uyanik(true);const s=new EventTarget;s.released=false;s.type='screen';s.release=async()=>{if(s.released)return;s.released=true;if(--n<=0)C.uyanik(false);s.dispatchEvent(new Event('release'))};return s}};
 try{Object.defineProperty(navigator,'wakeLock',{configurable:true,value:kilit})}catch{}
 const kaydet=async a=>{const b=await(await fetch(a.href)).blob(),r=new FileReader;r.onload=()=>C.kaydet(a.download||'dosya',b.type||'application/octet-stream',String(r.result).split(',')[1]||'');r.readAsDataURL(b)},uy=a=>a.hasAttribute('download')&&/^(blob|data):/.test(a.href),es=HTMLAnchorElement.prototype.click;
 HTMLAnchorElement.prototype.click=function(){uy(this)?kaydet(this):es.call(this)};
 addEventListener('click',e=>{const a=e.target.closest?.('a[download]');if(a&&uy(a)){e.preventDefault();kaydet(a)}},true)})();
