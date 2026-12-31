// ================= KARŞILAMA: her açılışta drone seçimi =================
const KRS={mini:['Küçük, dört kolu katlanır','Tamire gir'],mavic:['Büyük, termal kameralı','Tamire gir'],neo:['Kanatlarının çevresi kapalı','Tamire gir'],fpv:['Analog görüntü, uygun bütçe','Kuruluma gir'],fpv6:['DJI O3 görüntü, güçlü','Kuruluma gir']};
const KGR=[['Tamir',['mini','mavic','neo']],['Sıfırdan kurulum',['fpv','fpv6']]];
let kAcilis=false,kSec='',kBek=0;
const kLis=()=>KGR.flatMap(g=>g[1]).filter(m=>M[m]);
// yalnız uygulama açılırken; yarım kalan adım sayfasına dönülüyorsa araya girmez
const karsIlk=kis=>{const h=location.hash;let yeni=true;try{yeni=!sessionStorage.getItem('kars');sessionStorage.setItem('kars','1')}catch{}if(M[kis]||(h&&h!=='#ariza'&&h!=='#model')||!(yeni||!h))return;kAcilis=true;if(D.m)try{history.replaceState(null,'',location.pathname+'#model')}catch{}};
const ucPil=m=>FPV_VAR?`<li class="kr-u"><a href="ucus/?d=${m}">${si('cubuk')}Uçur</a></li>`:'';
const ucSat=()=>FPV_VAR?`<a class="sat" href="ucus/?d=${D.m}"><span class="g alet-c">${si('cubuk')}</span><b>Uçuş simülasyonu</b><small>Önce burada çarpın, gerçeği kırılmasın</small>${si('ileri')}</a>`:'';
// uygulamada indirilenler, sitede Android uygulaması
const APKB='https://github.com/bmuti2havan/drone-onarim/releases/latest/download/Drone-Rehberi.apk';
const uygBag=()=>!FPV_VAR?'':window.Cihaz?`<a class="kr-uyg" href="indir.html">${si('indir')}İndirilenler</a>`:/iPhone|iPad/.test(navigator.userAgent)?'':`<a class="kr-uyg" href="${APKB}">${si('indir')}Uygulamayı indir</a>`;
const kGor=m=>gor(m==='fpv6'?'ghero':MR[m],'','');
const kBilgi=m=>{const J=Object.values(V.J[m]),A=new Set(J.flatMap(o=>o.a)),r=kayitlar().find(x=>x.m===m&&(x.durum==='suruyor'||x.durum==='bekliyor')),o=r&&V.J[m][r.is],n=r?o.a.filter(k=>r.tam[k]).length:0;
 return `<h2>${M[m]}</h2><p>${KRS[m][0]}</p><ul class="kr-s"><li><b>${FPM(m)?V.FP[m].s.length:J.length}</b>${FPM(m)?'aşama':'plan'}</li><li><b>${A.size}</b>adım</li><li><b>${V.P[m].length}</b>parça</li>${ucPil(m)}</ul><div class="kr-d">${o?`<button class="dug ana" data-e="krsDevam|${m}|${r.id}"><span>Devam et<small>${kac(o.ad)}, ${n} / ${o.a.length}</small></span></button><button class="dug" data-e="modelSec|${m}">${KRS[m][1]}</button>`:`<button class="dug ana" data-e="modelSec|${m}">${KRS[m][1]}</button>`}</div>`};
const ekrModel=ilk=>{const s=new Date().getHours(),L=kLis();kSec=M[D.m]?D.m:L[0];
 return `<div class="mat kars${kAcilis||ilk?' ac':''}"><div class="cetvel-ust"></div><header class="kr-b">${kAcilis||ilk?'':`<button class="geri" data-e="geri|ariza">${si('geri')}<span>Geri</span></button>`}<p>${s<5?'İyi geceler':s<12?'Günaydın':s<18?'İyi günler':'İyi akşamlar'}</p><h1>Bugün hangi drone?</h1>${uygBag()}</header>
 <div class="kr-o"><div class="kr-v" id="krv" tabindex="0" role="group" aria-roledescription="kaydırmalı liste" aria-label="Drone’lar">${L.map(m=>`<div class="kr-k" data-m="${m}"><button data-e="modelSec|${m}" tabindex="-1" aria-label="${M[m]}">${kGor(m)}</button></div>`).join('')}</div></div>
 <div class="kr-i" id="kri" aria-live="polite">${kBilgi(kSec)}</div>
 <nav class="kr-n" aria-label="Drone seçin">${KGR.map(([a,G])=>[a,G.filter(m=>M[m])]).filter(g=>g[1].length).map(([a,G])=>`<div style="flex:${G.length}"><span>${a}</span><div>${G.map(m=>`<button data-e="krs|${m}" data-m="${m}" aria-label="${M[m]}" aria-pressed="${m===kSec}">${gor(MR[m],'','')}</button>`).join('')}</div></div>`).join('')}</nav></div>`};
const krsYaz=m=>{if(m===kSec)return;kSec=m;const i=$('#kri');if(!i)return;i.innerHTML=kBilgi(m);i.classList.remove('gec');void i.offsetWidth;i.classList.add('gec');$$('.kr-n button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===m))};
const krsGit=(m,yum)=>{const v=$('#krv'),k=v&&$(`[data-m="${m}"]`,v);if(k)v.scrollTo({left:k.offsetLeft-(v.clientWidth-k.clientWidth)/2,behavior:yum&&!matchMedia('(prefers-reduced-motion:reduce)').matches?'smooth':'instant'})};
const karsSonra=()=>{const v=$('#krv');if(!v)return;krsGit(kSec);
 const olc=()=>{kBek=0;const o=v.scrollLeft+v.clientWidth/2;let en=null,u=1e9;$$('.kr-k',v).forEach(k=>{const f=Math.abs(k.offsetLeft+k.clientWidth/2-o);k.style.setProperty('--u',Math.min(1,f/k.clientWidth).toFixed(3));if(f<u){u=f;en=k}});if(en)krsYaz(en.dataset.m)};
 v.onscroll=()=>{if(!kBek)kBek=requestAnimationFrame(olc)};olc();
 v.onkeydown=e=>{const L=kLis(),i=L.indexOf(kSec),d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d&&L[i+d]){e.preventDefault();krsGit(L[i+d],1)}else if(e.key==='Enter'&&e.target===v)EY.modelSec(kSec)}};
EKR.model={tam:1,ciz:()=>ekrModel(false),sonra:karsSonra};
EY.model=()=>{kAcilis=false;git('model')};
EY.krs=m=>krsGit(m,1);
EY.krsDevam=(m,id)=>{if(D.m!==m){D.m=m;D.tani=null;D.ayarG=Date.now();esleKirli('ayar');kaydet();icerik()}EY.devam(id)};
