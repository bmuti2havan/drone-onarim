// ================= ORTAM: anlatım sesi, video sahnesi, fotoğraf ve klip deposu =================
const DEPO=(()=>{let db=null,bek=null;const yedek={foto:new Map,klip:new Map};let kalici=true;
 const ac=()=>bek||(bek=new Promise(c=>{try{const q=indexedDB.open('drone-atolye',1);q.onupgradeneeded=()=>{q.result.createObjectStore('foto');q.result.createObjectStore('klip')};q.onsuccess=()=>{db=q.result;c(db)};q.onerror=q.onblocked=()=>{kalici=false;c(null)};setTimeout(()=>{if(!db){kalici=false;c(null)}},4000)}catch{kalici=false;c(null)}}));
 const is_=async(ad,mod,fn)=>{const d=await ac();if(!d)return fn(null);return new Promise((c,h)=>{try{const t=d.transaction(ad,mod),q=fn(t.objectStore(ad));t.oncomplete=()=>c(q?.result);t.onerror=t.onabort=()=>h(t.error)}catch(e){h(e)}})};
 return {kalici:()=>kalici,
 koy:async(ad,k,v)=>{try{await is_(ad,'readwrite',s=>{if(!s){yedek[ad].set(k,v);return}return s.put(v,k)});return true}catch{yedek[ad].set(k,v);kalici=false;return false}},
 al:async(ad,k)=>{if(yedek[ad].has(k))return yedek[ad].get(k);try{return await is_(ad,'readonly',s=>s?s.get(k):undefined)}catch{return undefined}},
 sil:async(ad,k)=>{yedek[ad].delete(k);try{await is_(ad,'readwrite',s=>s?.delete(k))}catch{}},
 anahtarlar:async ad=>{let L=[];try{L=await is_(ad,'readonly',s=>s?s.getAllKeys():undefined)||[]}catch{}return [...new Set([...L,...yedek[ad].keys()])]}}})();

// ---- adım fotoğrafları: anahtar kayıt|adım|zaman ----
const FOTO={urller:new Map,
 liste:async(r,k)=>(await DEPO.anahtarlar('foto')).filter(x=>x.startsWith(r+'|'+(k?k+'|':''))).sort((a,b)=>a.split('|')[2]-b.split('|')[2]),
 adres:async id=>{if(!FOTO.urller.has(id)){const b=await DEPO.al('foto',id);if(!b)return '';FOTO.urller.set(id,URL.createObjectURL(b))}return FOTO.urller.get(id)},
 sil:async id=>{const u=FOTO.urller.get(id);if(u){URL.revokeObjectURL(u);FOTO.urller.delete(id)}await DEPO.sil('foto',id)},
 kaydiSil:async r=>{for(const id of await FOTO.liste(r))await FOTO.sil(id)}};
const fotoBas=async(el,r,k)=>{if(!el)return 0;const L=await FOTO.liste(r,k),H=[];for(const id of L){const u=await FOTO.adres(id);if(u)H.push(`<button data-e="fotoAc|${encodeURIComponent(id)}" aria-label="Fotoğrafı büyüt"><img src="${u}" alt=""></button>`)}el.innerHTML=H.join('');return H.length};

// ---- klipler: istenirse işin bütün klipleri cihaza indirilir ----
const KLIP={url:new Map,adres:c=>KLIP.url.get(c)||`v-${c}.mp4`,
 hazirla:async L=>{for(const c of L){if(KLIP.url.has(c))continue;const b=await DEPO.al('klip',c);if(b)KLIP.url.set(c,URL.createObjectURL(b))}},
 indir:async(L,ilerle)=>{let n=0;for(const c of L){if(!KLIP.url.has(c)){let b=await DEPO.al('klip',c);if(!b){const y=await fetch(`v-${c}.mp4`);if(!y.ok)throw new Error('indir');b=await y.blob();await DEPO.koy('klip',c,b)}KLIP.url.set(c,URL.createObjectURL(b))}ilerle(++n,L.length)}},
 boy:L=>L.reduce((t,c)=>t+(V.VB[c]||0),0)};
const isKlipleri=(m,j)=>[...new Set(is(m,j).a.filter(k=>!CZ[k]).map(klip).filter(Boolean))];

// ---- anlatım ----
const SES=(()=>{const el=new Audio();el.preload='auto';const P=new Map;let jeton=0,acik=false,oynar=false;const din=new Set;
 const haber=()=>din.forEach(f=>f(oynar));
 const paket=i=>{if(!P.has(i))P.set(i,fetch(V.NR.p[i]).then(r=>{if(!r.ok)throw new Error('ses');return r.arrayBuffer()}).catch(e=>{P.delete(i);throw e}));return P.get(i)};
 const kilitAc=()=>{if(acik)return;acik=true;try{if(el.paused&&!oynar){el.src='data:audio/wav;base64,UklGRigAAABXQVZFZm10IBAAAAABAAEARKwAAIhYAQACABAAZGF0YQQAAAAAAA==';el.play().catch(()=>{acik=false})}}catch{acik=false}};
 addEventListener('pointerup',kilitAc,{capture:true,passive:true});
 const dur=()=>{jeton++;oynar=false;try{el.pause()}catch{}haber()};
 const oku=async(k,T,o={})=>{const s=V.NR?.s?.[k];jeton++;try{el.pause()}catch{}if(!s){oynar=false;haber();return false}const j=jeton;oynar=true;haber();
  let b;try{b=await paket(s[0])}catch{if(j===jeton){oynar=false;haber()}return false}
  for(const t of T){const q=s[1][t];if(!q)continue;if(j!==jeton)return false;o.basla?.(t);const u=URL.createObjectURL(new Blob([b.slice(q[0],q[0]+q[1])],{type:'audio/mpeg'}));let red=false;
   await new Promise(c=>{el.onended=el.onerror=()=>c();el.onpause=()=>{if(j!==jeton)c()};el.src=u;el.playbackRate=D.ayar.hiz;el.play().catch(()=>{red=true;c()})});URL.revokeObjectURL(u);if(red&&j===jeton){oynar=false;haber();o.red?.();return false}}
  if(j===jeton){oynar=false;haber();o.bitti?.()}return true};
 return {oku,dur,oynuyor:()=>oynar,var:(k,t)=>!!V.NR?.s?.[k]?.[1]?.[t],onYukle:k=>{const s=V.NR?.s?.[k];if(s)paket(s[0]).catch(()=>{})},dinle:f=>{din.add(f);return()=>din.delete(f)}}})();
document.addEventListener('visibilitychange',()=>{if(document.hidden)SES.dur()});

// ekran kendi kendine kapanmasın; bu görünüm izin vermiyorsa kişiye ayarı gösterilir
const UYK={ok:null,async dene(){if(UYK.ok!==null)return UYK.ok;try{if(!navigator.wakeLock||document.featurePolicy?.allowsFeature?.('screen-wake-lock')===false)throw 0;const s=await navigator.wakeLock.request('screen');await s.release();UYK.ok=true}catch{UYK.ok=false}return UYK.ok}};
// ---- video sahnesi ----
const onHazir=new Map;
const onYukle=c=>{if(!c||D.ayar.az||onHazir.has(c))return;const v=document.createElement('video');v.muted=true;v.playsInline=true;v.setAttribute('playsinline','');v.preload='auto';v.src=KLIP.adres(c);onHazir.set(c,v);if(onHazir.size>3){const e=onHazir.keys().next().value,x=onHazir.get(e);onHazir.delete(e);if(!x.isConnected){x.removeAttribute('src');x.load()}}};
// o.c=[klip,parça] verilirse adımın kendi klibi yerine o parça döner (sökmeden önceki hâli, başka açı)
const AZHAR=matchMedia('(prefers-reduced-motion:reduce)').matches,BUZLU=/^(GEct7l3StX8|aabp8euq3oE)$/;
function sahneKur(kutu,k,m,o={}){
 const a=A(k),c=o.c?o.c[0]:CZ[k]?'':klip(k);let kapandi=false,i=o.i||0;
 if(!c){const ciz=()=>{kutu.innerHTML=`<div class="tas cz">${cizimi(k,i,m)||(a.gr?`<div class="matf">${gor(a.gr==='KART'?{mini:'anakart2',mavic:'Manakart',neo:'Nanakart'}[m]:a.gr)}</div>`:'')}</div>`};ciz();return {git:n=>{if(n!==i){i=n;ciz()}},dur(){},oynat(){},kapat(){kapandi=true;kutu.innerHTML=''}}}
 const C=V.C[c],R=o.c?{bas:C[0][0],son:null}:ekrAralik(k),parca=()=>o.c?o.c[1]:a.y[i]?a.y[i][0]:-1;let bas=R.bas,son=R.son,mod='par',sonC=-1,bekT=0,raf=0,istek=true,yuklendi=!D.ayar.az||KLIP.url.has(c)||!!o.yukle;
 kutu.innerHTML=`<div class="tas"></div><p class="yaz" aria-hidden="true"></p><button class="dgm sol" data-v="oy" aria-label="Durdur">${si('durdur')}</button><button class="dgm ust1" data-v="ya" aria-pressed="false">Ağır çekim</button><button class="dgm sag" data-v="bu" aria-label="Videoyu büyüt">${si('buyut')}</button>`;
 const tas=$('.tas',kutu),yaz=$('.yaz',kutu);let v=onHazir.get(c);onHazir.delete(c);
 if(!v){v=document.createElement('video');v.muted=true;v.playsInline=true;v.setAttribute('playsinline','');v.preload='auto'}
 v.setAttribute('aria-label',duz(a.t)+', video');v.disablePictureInPicture=true;tas.innerHTML=`<img class="fg" src="p-${c}.webp" alt="">`;tas.append(v);
 // bakılacak yer: sahne oraya yaklaşır, kilit anda görüntü bir an durur ve halka çizilir. OD: parça -> [x,y,yarıçap,an]
 const OD=V.OD?.[c]||{},hlk=document.createElement('i');hlk.className='hlk';tas.after(hlk);let zm=[1,0,0],pq=-1,hOk=false,yOk=false,hT=0;
 const odk=()=>mod==='hepsi'?null:OD[pq]||null;
 const yaklas=ac=>{const d=odk(),z=ac&&d&&D.ayar.yakin!==0&&!AZHAR?Math.min(BUZLU.test(V.SV[c]?.[0])?1.75:2,Math.max(1,13/d[2])):1,s=(z-1)/(2*z)*100,kis=n=>Math.max(-s,Math.min(s,n));zm=d?[z,kis(50-d[0]),kis(50-d[1])]:[1,0,0];tas.style.setProperty('--z',zm[0].toFixed(3));tas.style.setProperty('--zx',zm[1].toFixed(2)+'%');tas.style.setProperty('--zy',zm[2].toFixed(2)+'%')};
 const halkaSil=()=>{clearTimeout(hT);hT=0;hlk.classList.remove('ac')};
 const halka=d=>{const by=kutu.classList.contains('buyuk'),[z,x,y]=by?[1,0,0]:zm;if(by)tas.append(hlk);else tas.after(hlk);hlk.style.left=50+z*(d[0]-50+x)+'%';hlk.style.top=50+z*(d[1]-50+y)+'%';hlk.style.width=d[2]*2*z+'%';void hlk.offsetWidth;hlk.classList.add('ac');try{v.playbackRate=.0625}catch{v.pause()}hT=setTimeout(()=>{halkaSil();if(!kapandi&&istek&&!bekT){v.playbackRate=yav?.5:1;if(v.paused)oyna()}},1000)};
 const bastan=()=>{halkaSil();hOk=yOk=false;yaklas(false)};
 let bzm=0;const bekle=x=>{clearTimeout(bzm);let b=$('.bek',kutu);if(x&&!b)bzm=setTimeout(()=>{if(kapandi||$('.bek',kutu))return;b=document.createElement('div');b.className='bek';kutu.append(b)},420);else if(!x&&b)b.remove()};
 const oyna=()=>{if(kapandi||!istek)return;v.playbackRate=yav?.5:1;v.play().catch(e=>{if(e?.name==='NotAllowedError'&&!kapandi){istek=false;simge()}})};let yav=false;
 const simge=()=>{const b=$('[data-v=oy]',kutu);if(b){b.innerHTML=si(istek?'durdur':'oynat');b.setAttribute('aria-label',istek?'Durdur':'Oynat')}};
 const araAl=()=>{let q=parca();if(q<0){for(let z=i-1;z>=0&&q<0;z--)q=a.y[z]?.[0]??-1}
  if(q!==pq){pq=q;bastan()}
  if(mod==='hepsi'||q<0||!C[q]){bas=R.bas;son=R.son}else{bas=C[q][0];son=C[q+1]?C[q+1][0]:null;if(son!==null&&son-bas<2.4)son=Math.min(C[q+2]?C[q+2][0]:1e9,bas+2.4)}};
 const yer=t=>{let q=-1;for(let z=0;z<C.length;z++)if(t>=C[z][0]-.05)q=z;if(q!==sonC){sonC=q;yaz.textContent=o.yazi||(C[q]?C[q][1]:'')}};
 const basaAl=()=>{clearTimeout(bekT);bekT=0;bastan();try{v.currentTime=bas+.02}catch{}oyna()};
 const dongu=()=>{if(kapandi)return;raf=requestAnimationFrame(dongu);if(v.readyState<2)return;const t=v.currentTime,e=son===null?(v.duration||1e9)-.17:son-.05;yer(Math.min(t,e-.02));const od=odk();if(od&&istek&&!bekT&&t>=bas-.05){if(!yOk&&t>=bas+Math.max(.03,Math.min(.3,od[3]-bas-.66))){yOk=true;yaklas(true)}if(!hOk&&t>=od[3]-.03){hOk=true;if(t<od[3]+.6)halka(od)}}if(!bekT&&istek&&(t>=e||v.ended)){try{if(v.ended)throw 0;v.playbackRate=.0625}catch{v.pause()}bekT=setTimeout(basaAl,650)}else if(!bekT&&t<bas-.25&&!v.seeking)v.currentTime=bas+.02};
 const yukle=()=>{yuklendi=true;$('.yukle',kutu)?.remove();if(!v.src)v.src=KLIP.adres(c);const h=()=>{araAl();if(v.currentTime<bas-.1||(son!==null&&v.currentTime>son))v.currentTime=bas+.02;oyna()};if(v.readyState>0)h();else{bekle(true);v.addEventListener('loadedmetadata',h,{once:true})}};
 v.addEventListener('waiting',()=>bekle(true));v.addEventListener('playing',()=>bekle(false));v.addEventListener('canplay',()=>bekle(false));v.addEventListener('seeked',()=>bekle(false));
 v.addEventListener('error',()=>{if(kapandi||!v.getAttribute('src'))return;bekle(false);if(!$('.yukle',kutu)){const b=document.createElement('button');b.className='yukle';b.innerHTML=`<span>${si('tekrar')}Video yüklenmedi, yeniden dene</span>`;b.onclick=e=>{e.stopPropagation();b.remove();const s=v.src;v.src='';v.src=s;v.load();yukle()};kutu.append(b)}});
 if(yuklendi)yukle();else{const b=document.createElement('button');b.className='yukle';b.innerHTML=`<span>${si('oynat')}Videoyu aç, ${((V.VB[c]||1500)/1000).toFixed(1).replace('.',',')} MB</span>`;b.onclick=e=>{e.stopPropagation();yukle()};kutu.append(b)}
 // büyütülmüş görünüm: iki parmakla yakınlaştırma, sürükleme
 let olc=1,dx=0,dy=0;const uyg=()=>{const w=tas.offsetWidth*(olc-1)/2/olc,h=tas.offsetHeight*(olc-1)/2/olc;dx=Math.max(-w,Math.min(w,dx));dy=Math.max(-h,Math.min(h,dy));tas.style.setProperty('--olc',olc);tas.style.setProperty('--dx',dx+'px');tas.style.setProperty('--dy',dy+'px')};
 const PT=new Map;let ilkU=0,ilkO=1,oynadi=false;
 kutu.onpointerdown=e=>{if(!kutu.classList.contains('buyuk')||e.target.closest('button'))return;PT.set(e.pointerId,[e.clientX,e.clientY]);oynadi=false;if(PT.size===2){const [p,q]=[...PT.values()];ilkU=Math.hypot(p[0]-q[0],p[1]-q[1]);ilkO=olc}};
 kutu.onpointermove=e=>{const p=PT.get(e.pointerId);if(!p)return;if(PT.size===2){PT.set(e.pointerId,[e.clientX,e.clientY]);const [x,y]=[...PT.values()];olc=Math.max(1,Math.min(5,ilkO*Math.hypot(x[0]-y[0],x[1]-y[1])/ilkU));oynadi=true;uyg()}else if(olc>1){const y=kutu.classList.contains('yan'),u=e.clientX-p[0],w=e.clientY-p[1];dx+=(y?w:u)/olc;dy+=(y?-u:w)/olc;if(Math.hypot(e.clientX-p[0],e.clientY-p[1])>2)oynadi=true;PT.set(e.pointerId,[e.clientX,e.clientY]);uyg()}};
 kutu.onpointerup=kutu.onpointercancel=e=>PT.delete(e.pointerId);
 const kucult=()=>{kutu.classList.remove('buyuk','yan');kutu.parentNode?.classList.remove('ustte');olc=1;dx=dy=0;uyg();$('.bcub',kutu)?.remove();document.body.style.overflow='';document.removeEventListener('keydown',esc)};
 const esc=e=>{if(e.key==='Escape'){e.preventDefault();kucult()}};
 const buyult=()=>{kutu.classList.add('buyuk');document.body.style.overflow='hidden';document.addEventListener('keydown',esc);const d=document.createElement('div');d.className='bcub';const q=Math.max(0,parca()),s=V.SV[c];kutu.parentNode?.classList.add('ustte');
  d.innerHTML=`<button data-v="kap" class="dgm kapa">${si('geri')}Küçült</button><div class="cubuk"><button data-v="ya" class="dgm" aria-pressed="${yav}">Ağır çekim</button><button data-v="ze" class="dgm">Yakınlaştır</button><button data-v="yn" class="dgm" aria-pressed="false">Yan çevir</button><button data-v="he" class="dgm" aria-pressed="${mod==='hepsi'}">Baştan sona</button>${s?`<a class="dgm" target="_blank" rel="noopener" href="https://www.youtube.com/watch?v=${s[0]}&t=${s[1][q]||s[1][0]}s">Kaynak video</a>`:''}</div>`;kutu.append(d)};
 kutu.onclick=e=>{const b=e.target.closest('[data-v]');if(!b){if(e.target.closest('a,button')||oynadi){oynadi=false;return}if(o.dokun){o.dokun();return}istek=!istek;if(istek){clearTimeout(bekT);bekT=0;if(!yuklendi)yukle();else oyna()}else{clearTimeout(bekT);bekT=0;v.pause()}simge();return}
  const q=b.dataset.v;if(q==='oy'){istek=!istek;if(istek){if(!yuklendi)yukle();else oyna()}else{clearTimeout(bekT);bekT=0;v.pause()}simge()}
  else if(q==='ya'){yav=!yav;$$('[data-v=ya]',kutu).forEach(x=>x.setAttribute('aria-pressed',yav));v.playbackRate=yav?.5:1}
  else if(q==='yn'){const y=kutu.classList.toggle('yan');b.setAttribute('aria-pressed',y);dx=dy=0;uyg()}
  else if(q==='bu')buyult();else if(q==='kap')kucult();
  else if(q==='ze'){olc=olc>1?1:2.4;dx=dy=0;uyg();b.textContent=olc>1?'Uzaklaştır':'Yakınlaştır';if(olc>1)bildir('Sürükleyerek gezdirin')}
  else if(q==='he'){mod=mod==='hepsi'?'par':'hepsi';bastan();b.setAttribute('aria-pressed',mod==='hepsi');araAl();basaAl()}};
 raf=requestAnimationFrame(dongu);
 return {git:n=>{if(n===i)return;i=n;const e=bas;araAl();if(mod!=='hepsi'&&yuklendi&&v.readyState>0&&(bas!==e||v.currentTime<bas-.1||(son!==null&&v.currentTime>son)))basaAl();else if(yuklendi)oyna()},
  dur:()=>{v.pause()},oynat:()=>oyna(),
  kapat:()=>{kapandi=true;cancelAnimationFrame(raf);clearTimeout(bekT);clearTimeout(hT);document.body.style.overflow='';document.removeEventListener('keydown',esc);v.pause();v.removeAttribute('src');v.load();kutu.innerHTML='';kutu.classList.remove('buyuk');kutu.parentNode?.classList.remove('ustte')}}}
