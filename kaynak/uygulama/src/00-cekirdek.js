'use strict';
// ================= ÇEKİRDEK: veri, kayıt, gezinme, pencere =================
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const kac=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
const duz=t=>String(t??'').replace(/\{\d+\|([^}]*)\}/g,'$1');
const oz=t=>kac(t).replace(/\{(\d+)\|([^}]*)\}/g,'<button type="button" class="soz" data-e="soz|$1">$2</button>');
const M={mini:'Mini 5 Pro',mavic:'Mavic 3T',neo:'Neo 2',...(FPV_VAR?{fpv:'FPV 4S analog',fpv6:'FPV 6S dijital'}:{})},UYG={mini:'DJI Fly',mavic:'DJI Pilot 2',neo:'DJI Fly',fpv:'Betaflight',fpv6:'Betaflight'},MR={mini:'drone',mavic:'Mkatli',neo:'Ndrone',fpv:'fdrone',fpv6:'gdrone'};
const FPM=m=>m==='fpv'||m==='fpv6',FPL=m=>m==='fpv-l'||m==='fpv6-l';
const MAD=m=>FPM(m)?M[m]:'DJI '+M[m];
let V=null;

// ---- kayıtlı durum ----
const AN='drone-atolye',ESKI='drone-rehber';
let D={v:1,m:'',el:0,ayar:{yazi:0,tema:'oto',hiz:.92,ses:1,az:0,hizli:0,masa:0,yakin:1,para:'TL'},ayarG:0,kay:{},tani:null,dus:{},hazir:{},har:{},mm:0};
const kimlik=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,5);
const oku=()=>{let x=null;try{x=JSON.parse(localStorage.getItem(AN)||'null')}catch{}
 if(x&&x.v){D={...D,...x,ayar:{...D.ayar,...x.ayar},kay:x.kay||{},dus:x.dus||{},hazir:x.hazir||{},har:x.har||{}};return}
 try{const o=JSON.parse(localStorage.getItem(ESKI)||'null');if(o&&M[o.m])eskiden(o)}catch{}};
// önceki sürümün notları ve ilerlemesi tamir kaydına çevrilir
const eskiden=o=>{D.m=o.m;const T={sokum:['tam','s'],montaj:['tam','m'],kol:['kol','k'],test:['test','t'],pervane:['pervane','p'],kurulum:['kurulum','u']},P={mini:'',mavic:'x',neo:'y'},K={};
 const kay=(m,b)=>{const t=T[b];if(!t||!V.J[m][t[0]])return null;const z=m+t[0];return K[z]=K[z]||yeniKayit(m,t[0],{eski:1})},ad=(m,b,i)=>P[m]+T[b][1]+String(+i+1).padStart(2,'0');
 for(const [k,L] of Object.entries(o.d||{})){const [m,b]=k.split('-');if(M[m]&&Array.isArray(L)&&L.length){const r=kay(m,b);if(r)L.forEach(i=>{const a=ad(m,b,i);if(V.A[a])r.tam[a]=Date.now()})}}
 for(const [k,t] of Object.entries(o.n||{})){const [m,b,i]=k.split('-');if(M[m]&&t){const r=kay(m,b);if(r){const a=ad(m,b,i);if(V.A[a])r.not[a]=String(t)}}}
 for(const r of Object.values(K)){const L=V.J[r.m][r.is].a,i=L.findIndex(k=>!r.tam[k]);r.i=Math.max(i,0);if(i<0)r.durum='bitti';D.kay[r.id]=r}
 kaydet()};
let zam=0;
const yazYerel=()=>{zam=0;try{localStorage.setItem(AN,JSON.stringify(D))}catch{}};
const kaydet=r=>{if(r){r.gun=Date.now();esleKirli(r.id)}if(!zam)zam=setTimeout(yazYerel,220)};
const ayarla=(k,v)=>{D.ayar[k]=v;D.ayarG=Date.now();esleKirli('ayar');kaydet();gorunum()};
addEventListener('pagehide',()=>{if(zam){clearTimeout(zam);yazYerel()}});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&zam){clearTimeout(zam);yazYerel()}});
const yeniKayit=(m,is,ek={})=>({id:kimlik(),m,is,bas:Date.now(),gun:Date.now(),durum:'suruyor',i:0,tam:{},tik:{},vid:{},kap:{},not:{},parca:{},test:{},boy:{},sure:0,...ek});
const kayitlar=()=>Object.values(D.kay).filter(r=>r.durum!=='sil'&&V.J[r.m]?.[r.is]).sort((a,b)=>b.gun-a.gun);
const suren=()=>kayitlar().find(r=>r.durum==='suruyor');
const gorunum=()=>{const h=document.documentElement;h.dataset.yazi=D.ayar.yazi;if(D.ayar.tema==='oto'){if(h.dataset.bizim){delete h.dataset.theme;delete h.dataset.bizim}}else{h.dataset.theme=D.ayar.tema;h.dataset.bizim='1'}};

// ---- adım yardımcıları ----
const A=k=>V.A[k],is=(m,j)=>V.J[m][j];
const klip=k=>{const a=A(k),c=a.kl||V.X[k]||k;return V.C[c]?c:''};
const ekrAralik=k=>{const a=A(k),c=klip(k);if(!c)return null;const C=V.C[c],n=C.length;let s=0,e=n-1;if(a.ar)[s,e]=a.ar;return {bas:C[s][0],son:e+1<n?C[e+1][0]:null}};
const evre=k=>{const r=k.replace(/^[wxyz]/,''),n=+r.slice(1,3);if(k[0]==='z'||k[0]==='w')return {g:'Gövde',k:'Yerleştirme',h:'Hazırlık',l:'Lehim',m:'Montaj',t:'Kontrol',b:'Betaflight',p:'Uçuş',s:'Söküm'}[r[0]];if(r[0]==='k')return n<=(k[0]==='x'?9:7)?'Söküm':'Toplama';return {u:'Kurulum',p:'Pervane',s:'Söküm',m:'Toplama',t:'Test',w:'Kurtarma',g:'Onarım',h:'Hazırlık',l:'Lehim',b:'Betaflight'}[r[0]]};
const testMi=k=>/^[wxyz]?t\d/.test(k);
const gozler=(m,j)=>is(m,j).a.filter(k=>A(k).v).map((k,i)=>({k,n:i+1,v:A(k).v}));
const toplamDk=L=>L.reduce((t,k)=>t+A(k).dk,0);
const saatYaz=dk=>{if(dk<55)return `${Math.max(5,Math.round(dk/5)*5)} dakika`;const h=Math.round(dk/30)/2;return `${String(h).replace('.',',')} saat`};
const aralik=dk=>{const a=dk,b=dk*1.7;if(b<=60)return `${Math.max(5,Math.round(a/5)*5)} ile ${Math.round(b/5)*5} dakika`;if(a<55)return `${Math.round(a/5)*5} dakika ile ${saatYaz(b)}`;const x=Math.round(a/30)/2,y=Math.max(x+.5,Math.round(b/30)/2);return `${String(x).replace('.',',')} ile ${String(y).replace('.',',')} saat`};
const sureYaz=ms=>{const d=Math.round(ms/6e4);return d<1?'1 dakikadan az':d<60?`${d} dakika`:`${Math.floor(d/60)} saat${d%60?` ${d%60} dakika`:''}`};
const ZOR=['',['Kolay','İlk kez yapan biri de yapar.'],['Orta','Küçük vida sökebilen biri yapar.'],['Zor','Telefon açmış, ince kablo takmış biri yapar.'],['Ustalık ister','Lehim yapabilen ya da çok sabırlı biri yapar.']];
const ELI=['','Hiç küçük cihaz açmadım','Telefon, oyuncak ya da bilgisayar açtım','İnce kablo ve soket de taktım','Lehim yapıyorum'];
const tarih=t=>new Date(t).toLocaleDateString('tr-TR',{day:'numeric',month:'long',year:new Date(t).getFullYear()===new Date().getFullYear()?undefined:'numeric'});
const gecen=t=>{const d=(Date.now()-t)/6e4;return d<2?'az önce':d<60?`${Math.round(d)} dakika önce`:d<1440?`${Math.round(d/60)} saat önce`:d<2880?'dün':`${Math.round(d/1440)} gün önce`};
const paraYaz=n=>`${Number(n).toLocaleString('tr-TR',{maximumFractionDigits:2})} ${D.ayar.para}`;
const sayiOku=s=>{let t=String(s||'').replace(/\s/g,'');if(/,\d{1,2}$/.test(t))t=t.replace(/\./g,'').replace(',','.');else if(/^\d{1,3}(\.\d{3})+$/.test(t))t=t.replace(/\./g,'');else t=t.replace(',','.');const n=parseFloat(t);return isFinite(n)&&n>=0?n:0};
const katla=s=>duz(s).toLocaleLowerCase('tr-TR').replace(/wi-fi/g,'wifi').replace(/[’'`]/g,'').replace(/ç/g,'c').replace(/ğ/g,'g').replace(/ı/g,'i').replace(/ö/g,'o').replace(/ş/g,'s').replace(/ü/g,'u').replace(/â/g,'a').replace(/î/g,'i').replace(/û/g,'u');

// ---- görseller ----
const gor=(n,c='',alt)=>{const g=V.I[n];return g?`<img class="${c}${g[4]?'':' foto'}" src="${g[0]}" width="${g[1]}" height="${g[2]}" alt="${kac(alt??g[3])}" loading="lazy" decoding="async">`:''};
const kutu=(n,c='')=>{const g=V.I[n];return `<span class="g kutu ${c}">${g?`<img class="${g[4]?'':'dolu'}" src="${g[0]}" alt="" loading="lazy" decoding="async">`:''}</span>`};

// ---- gezinme ----
const EKR={},iz=[],kay_y=new Map;let geriMi=false;
const yol=()=>(location.hash.slice(1)||'ariza').split('-');
const git=(...p)=>{const h='#'+p.join('-');if(location.hash===h)ciz(true);else location.hash=h};
const geriAd=(def,ad)=>iz.length<2||iz[iz.length-2]==='#'+def?ad:'Geri';
const geri=(...def)=>{if(def[0]?.[0]==='>'){git(def[0].slice(1),...def.slice(1));return}if(iz.length>1){iz.pop();geriMi=true;location.replace(iz.pop())}else{geriMi=true;location.replace('#'+(def.length?def.join('-'):'ariza'))}};
const kok=$('#kok');let cikis=null;
function ciz(ayni){
 if(!V)return;icerik();if(cikis){try{cikis()}catch{}cikis=null}
 $$('dialog[open]').forEach(d=>d.close());
 if(!D.m){document.body.className='tam';kok.innerHTML=ekrModel(true);karsSonra();$('#alt').innerHTML='';return}
 const [ad,...p]=yol(),E=EKR[ad]||EKR.ariza;let h;
 try{h=E.ciz(...p)}catch(e){console.error(e);h=`<div class="ekran"><div class="kap bos"><b>Bu sayfa açılamadı</b><p>Adres eski ya da eksik olabilir.</p><div class="dizi"><button class="dug ana" data-e="git|ariza">Başa dön</button></div></div></div>`}
 document.body.className=(E.tam?'tam ':'')+D.m;kok.innerHTML=h;altCiz(E.sekme||UST[ad]);
 const y=ayni?scrollY:geriMi?kay_y.get(location.hash)||0:0;if(!ayni){scrollTo(0,y);if(!ilkMi){const b=$('h1',kok);if(b){b.tabIndex=-1;b.focus({preventScroll:true})}}}
 geriMi=false;ilkMi=false;if(E.sonra)cikis=E.sonra(...p)||null}
let ilkMi=true;
addEventListener('scroll',()=>kay_y.set(location.hash,scrollY),{passive:true});
addEventListener('hashchange',()=>{iz.push(location.hash||'#ariza');if(iz.length>60)iz.shift();ciz()});
const UST={film:'tamir',bul:'ariza',dusme:'ariza',mesaj:'ariza',ara:'',plan:'tamir',bitis:'defter',kayit:'defter',parca:'parcalar',isik:'bilgi',aksi:'bilgi',aletler:'bilgi',guven:'bilgi',bakim:'bilgi',sozluk:'bilgi',kaynak:'bilgi',ayar:'bilgi',nasil:'bilgi',hareket:'bilgi'};
const SEKM=[['ariza','Arıza','ariza'],['tamir','Tamir','tamir'],['defter','Defter','defter'],['parcalar','Parçalar','parca'],['bilgi','Bilgi','kitap']];
function altCiz(s){const E=$('#alt');if(document.body.classList.contains('tam')){E.innerHTML='';document.documentElement.style.setProperty('--alt','1rem');return}
 const y=yol(),SEK=FPM(D.m)?FSEK:SEKM;let r=suren();if(r&&(y[0]==='plan'&&y[1]===r.m&&y[2]===r.is||y[0]==='kayit'&&y[1]===r.id))r=null;document.documentElement.style.setProperty('--alt',r?'3.9rem':'0px');
 E.innerHTML=`<div class="altc">${r?devamSerit(r):''}<nav aria-label="Bölümler">${SEK.map(([h,a,i])=>`<a href="#${h}"${s===h?` aria-current="${yol()[0]===h?'page':'true'}"`:''}><i>${si(i)}</i><span>${a}</span></a>`).join('')}</nav></div>`}
const devamSerit=r=>{const L=is(r.m,r.is).a,n=Object.keys(r.tam).filter(k=>L.includes(k)).length;return `<div class="devam"><span><b>${kac(is(r.m,r.is).ad)}</b><small>${r.m!==D.m?M[r.m]+', ':''}${n?`${n} / ${L.length} adım bitti`:'başladı'}</small></span><button class="dug ana kc" data-e="devam|${r.id}">Devam et</button></div>`};

// üst çubuk
const ustCubuk=(geriAd,...def)=>`<header class="ust">${geriAd?`<button class="geri" data-e="geri|${def.join('|')}">${si('geri')}<span>${kac(geriAd)}</span></button>`:`<button class="model" data-e="model" aria-label="${M[D.m]}, drone’u değiştir">${gor(MR[D.m],'','').replace('<img','<img style="width:2.9rem;height:2.4rem;object-fit:contain"')}<span>${M[D.m]}</span>${si('asagi')}</button>`}<span class="sag"><button class="simge" data-e="git|ara" aria-label="Ara">${si('ara')}</button></span></header>`;

// ---- pencere ve bildirim ----
function pencere(ad,ic,o={}){const d=document.createElement('dialog');d.className=o.sinif||'';d.setAttribute('aria-label',ad);
 d.innerHTML=o.ham?ic:`<div class="pen-ust"><h2 tabindex="-1" data-odak>${kac(ad)}</h2><button class="simge" data-kapat aria-label="Kapat">${si('kapat')}</button></div><div class="pen-ic">${ic}</div>`;
 document.body.append(d);d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-kapat]'))d.close()});
 d.addEventListener('close',()=>{d.remove();o.kapaninca?.()});try{d.showModal()}catch{d.setAttribute('open','')}
 $('[data-odak]',d)?.focus({preventScroll:true});$('.pen-ic',d)?.scrollTo(0,0);o.sonra?.(d);return d}
const pencereKapat=()=>{const L=$$('dialog');L[L.length-1]?.close()};
let bz=0;const bildir=t=>{const b=$('#bildir');b.textContent=t;b.classList.add('ac');clearTimeout(bz);bz=setTimeout(()=>b.classList.remove('ac'),3200)};
const sor=(ad,metin,evet,fn,tehlike)=>pencere(ad,`<p>${kac(metin)}</p><div class="dizi"><button class="dug ${tehlike?'kr':'ana'}" data-evet>${kac(evet)}</button><button class="dug" data-kapat>Vazgeç</button></div>`,{sonra:d=>{$('[data-evet]',d).onclick=()=>{d.close();fn()}}});
async function kopyala(t,m='Kopyalandı'){try{await navigator.clipboard.writeText(t);bildir(m);return true}catch{
 pencere('Metni kopyalayın',`<p class="kucuk">Metne uzun basıp “Tümünü seç”, sonra “Kopyala” deyin.</p><label class="alan"><span class="gizli">Metin</span><textarea readonly style="min-height:14rem">${kac(t)}</textarea></label>`,{sonra:d=>{const a=$('textarea',d);a.focus();a.select()}});return false}}

// ---- olaylar ----
const EY={git:(...p)=>git(...p.slice(0,-2)),geri:(...p)=>geri(...p.slice(0,-2).filter(Boolean)),soz:i=>{const [a,t]=V.S[i];pencere(a,`<p style="padding:.6rem 0 1rem;font-size:1.15rem">${kac(t)}</p>`)},kapat:pencereKapat,yukari:()=>scrollTo({top:0,behavior:'smooth'})};
document.addEventListener('click',e=>{const b=e.target.closest('[data-e]');if(!b||b.disabled)return;const [ad,...p]=b.dataset.e.split('|');if(EY[ad]){if(b.tagName==='A'&&!b.getAttribute('target'))e.preventDefault();EY[ad](...p,b,e)}});
// harita bölgeleri klavyeyle de açılır
document.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.matches('g[data-e]')){e.preventDefault();e.target.dispatchEvent(new MouseEvent('click',{bubbles:true}))}});
