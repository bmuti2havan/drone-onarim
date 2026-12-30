// ================= FİLM: işe başlamadan bütün işi sesli, baştan sona izleme =================
let FM=null;
const filmAdim=(m,j)=>is(m,j).a;
const sesSn=(k,t)=>{const q=V.NR?.s?.[k]?.[1]?.[t];return q?q[1]/5054/(D.ayar.hiz||1):0};
const okuSn=t=>Math.max(2.6,1.1+duz(t).length*.055);
// halka görünmeden sonraki harekete geçilmez
const halkaSn=(k,i)=>{const c=klip(k),q=c?A(k).y[i][0]:-1,d=q>=0&&V.OD?.[c]?.[q];return d?d[3]-V.C[c][q][0]+1.7:0};
const filmSure=(m,j)=>filmAdim(m,j).reduce((t,k)=>t+sesSn(k,'t')+A(k).y.reduce((s,y,i)=>s+Math.max(2.4,sesSn(k,'y'+i),halkaSn(k,i))+.35,0),0);
const filmDk=(m,j)=>{const d=filmSure(m,j)/60;return d<1.5?'bir dakika':`${Math.round(d)} dakika`};
const filmKart=(m,j)=>{const o=is(m,j),L=o.a.filter(k=>klip(k)&&!testMi(k));if(o.g==='acil'||L.length<2)return '';const k=L.includes(o.nz)?o.nz:L[Math.floor(L.length/2)];return `<button class="fkart" data-e="git|film|${m}|${j}"><img src="p-${klip(k)}.webp" alt="" decoding="async"><span class="oy">${si('oynat')}</span><span><b>Önce baştan sona izleyin</b><small>${o.a.length} adım, ${filmDk(m,j)}, sesli anlatım</small></span></button>`};
EKR.film={tam:1,ciz:(m,j)=>{if(!V.J[m]?.[j])throw new Error('film');const o=is(m,j);return `<div class="is izlek"><div class="is-ust"><div><button class="simge" data-e="geri|plan|${m}|${j}" aria-label="Kapat">${si('kapat')}</button><div class="is-ad"><b>${kac(o.ad)}</b><span id="fm-yer"></span></div><button class="simge" data-e="fmSes" id="fm-ses"></button></div><div class="fcet" id="fm-cet">${o.a.map((k,i)=>`<button data-e="fmGit|${i}" aria-label="${i+1}. adım, ${kac(A(k).t)}"><i></i></button>`).join('')}</div></div><div class="is-govde"><div class="sah-k"><div class="sahne" id="fm-sahne"></div></div><div class="is-ic" id="fm-ic"></div></div><p class="gizli" aria-live="polite" id="fm-duy"></p><div class="is-alt fil"><div><button class="dug" data-e="fmAdim|-1" aria-label="Önceki adım">${si('geri')}</button><button class="dug ana" data-e="fmOy" id="fm-oy"></button><button class="dug" data-e="fmAdim|1" aria-label="Sonraki adım">${si('ileri')}</button></div></div></div>`},
 sonra:(m,j)=>{FM=filmKur(m,j);return()=>{FM?.kapat();FM=null}}};
function filmKur(m,j){
 const L=filmAdim(m,j);let i=0,h=0,jeton=0,oynar=true,sah=null,sahK=null,wl=null,bitti=false,kapandi=false;
 const bek=ms=>new Promise(c=>setTimeout(c,ms));
 const uyanik=async()=>{try{if(UYK.ok!==false&&!wl&&!document.hidden){wl=await navigator.wakeLock?.request('screen');wl?.addEventListener('release',()=>{wl=null})}}catch{}};
 const sesS=()=>{const b=$('#fm-ses');b.innerHTML=si(D.ayar.ses?'ses':'sessiz');b.setAttribute('aria-label',D.ayar.ses?'Sesli anlatımı kapat':'Sesli anlatımı aç');b.setAttribute('aria-pressed',!!D.ayar.ses)};
 const oyS=()=>{const b=$('#fm-oy');b.classList.toggle('ana',!bitti);b.innerHTML=bitti?`${si('tekrar')}Baştan izle`:oynar?`${si('durdur')}Durdur`:`${si('oynat')}Sürdür`};
 const cetS=()=>$$('#fm-cet button').forEach((b,q)=>{b.toggleAttribute('aria-current',q===i&&!bitti);$('i',b).style.setProperty('--dol',bitti||q<i?1:q===i?(h+1)/A(L[q]).y.length:0)});
 const adimKur=()=>{const k=L[i],a=A(k);sah?.kapat();sah=sahneKur($('#fm-sahne'),k,m,{i:h,yukle:1,dokun:()=>FM?.oy()});sahK=k;$('#fm-yer').textContent=`${evre(k)}, adım ${i+1} / ${L.length}`;
  $('#fm-ic').innerHTML=`<h1 tabindex="-1">${kac(a.t)}</h1>${a.w?`<div class="not k">${si('uyari')}<p>${kac(duz(a.w))}</p></div>`:''}<ol class="flis">${a.y.map((y,q)=>`<li><button data-e="fmHar|${q}"><i>${q+1}</i><span>${kac(duz(y[1]))}</span></button></li>`).join('')}</ol>`;scrollTo(0,0);
  const z=L[i+1];if(z&&!CZ[z])setTimeout(()=>{if(!kapandi&&sahK===k){const c=klip(z);if(c&&!onHazir.has(c)&&!D.ayar.az)onYukle(c);SES.onYukle(z)}},1500)};
 const harS=()=>{const a=A(L[i]),l=$$('.flis li');l.forEach((e,q)=>{e.toggleAttribute('aria-current',q===h);e.classList.toggle('gecti',q<h)});sah?.git(h);cetS();if(!D.ayar.ses)$('#fm-duy').textContent=duz(a.y[h][1]);
  const e=l[h];if(e){const y=e.getBoundingClientRect(),alt=innerHeight-$('.is-alt').offsetHeight-12;if(y.bottom>alt)scrollBy({top:y.bottom-alt+40,behavior:'smooth'})}};
 const son=()=>{bitti=true;oynar=false;SES.dur();cetS();oyS();const o=is(m,j);$('#fm-ic').innerHTML=`<div class="fson"><b>Bütün iş bu kadar</b><p style="margin:.6rem 0 1.4rem">Şimdi aynı adımları tek tek, sizi bekleyerek göstereceğim.</p><button class="dug ana tam" data-e="basla|${m}|${j}">${o.g==='bakim'||m==='fpv'?'Başla':'Tamire başla'}</button><div class="dizi" style="justify-content:center"><button class="yazi-dug" data-e="geri|plan|${m}|${j}">Plana dön</button></div></div>`;sah?.dur()};
 const akis=async()=>{const t=++jeton;bitti=false;oynar=true;oyS();if(sahK!==L[i])adimKur();else sah?.oynat();
  while(t===jeton&&!kapandi){harS();const k=L[i],a=A(k),b0=performance.now();let s=false;
   if(D.ayar.ses&&SES.var(k,'y'+h))s=await SES.oku(k,h===0?['t','y0']:['y'+h]);if(t!==jeton||kapandi)return;
   const enaz=Math.max(s?2.4:okuSn(a.y[h][1])+(h===0?1.2:0),halkaSn(k,h))*1000,g=performance.now()-b0;if(g<enaz)await bek(enaz-g);await bek(350);if(t!==jeton||kapandi)return;
   if(++h>=a.y.length){h=0;if(++i>=L.length){i=L.length-1;h=a.y.length-1;son();return}adimKur()}}};
 const dur=()=>{jeton++;oynar=false;SES.dur();sah?.dur();oyS()};
 const gorunur=()=>{if(document.hidden){if(oynar)dur()}else uyanik()};document.addEventListener('visibilitychange',gorunur);uyanik();sesS();akis();
 return {oy:()=>{if(bitti){i=h=0;sahK=null;akis()}else if(oynar)dur();else akis()},git:n=>{SES.dur();i=Math.max(0,Math.min(L.length-1,n));h=0;sahK=null;akis()},adim:d=>FM.git(bitti?(d<0?L.length-1:0):i+d<0?0:i+d>=L.length?i:i+d),har:q=>{SES.dur();h=Math.max(0,Math.min(A(L[i]).y.length-1,q));akis()},ses:()=>{ayarla('ses',D.ayar.ses?0:1);sesS();SES.dur();if(!bitti)akis()},
  kapat:()=>{kapandi=true;jeton++;document.removeEventListener('visibilitychange',gorunur);sah?.kapat();SES.dur();try{wl?.release()}catch{}}}}
EY.fmOy=()=>FM?.oy();EY.fmGit=n=>FM?.git(+n);EY.fmAdim=d=>FM?.adim(+d);EY.fmHar=q=>FM?.har(+q);EY.fmSes=()=>FM?.ses();
