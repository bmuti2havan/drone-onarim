// ================= VİDA ÖLÇER: ekranda gerçek boy cetvel =================
// D.mm: bu ekranda bir milimetrenin kaç nokta ettiği. Yalnız bu cihazda durur, hesaba gitmez.
const mmYaz=v=>`${String(Math.round(v*2)/2).replace('.',',')} mm`;
EY.olcer=(...p)=>{const k=typeof p[0]==='string'?p[0]:'',gz=k&&TM?gozler(TM.r.m,TM.r.is).find(g=>g.k===k):null,r=gz?TM.r:null;TM?.dur();let deger=6,ne='kart',mm=D.mm||6;
 const OL={kart:[53.98,'Banka ya da kimlik kartınızın kısa kenarını'],para:[26.15,'Bir liralık madenî parayı']};
 pencere('Vida ölçer','<div id="olc"></div>',{kapaninca:()=>{if(!$('dialog[open]'))TM?.oyna()},sonra:d=>{const e=$('#olc',d);
  const ayar=()=>{const son=Math.min(9.5,(e.clientWidth-4)/OL[ne][0]);mm=Math.min(mm,son);
   e.innerHTML=`<p style="padding-top:.6rem">Cetvelin gerçek boyda çıkması için bir kez ayarlayın. ${OL[ne][1]} ${ne==='kart'?'turuncu çizgilerin arasına':'turuncu halkanın içine'} koyun.</p>
   <div class="dizi" role="radiogroup" aria-label="Neyle ayarlayacaksınız" style="margin-top:.7rem">${[['kart','Kart'],['para','1 lira']].map(([v,a])=>`<button class="dug kc ${ne===v?'koyu':''}" role="radio" aria-checked="${ne===v}" data-ne="${v}">${a}</button>`).join('')}</div>
   <div class="olc-ayar"><div class="olc-${ne}">${ne==='kart'?'<b>Kartın kısa kenarı</b>':'<b>1 lira</b>'}</div></div>
   <div class="olc-dug"><button data-ek="-1" aria-label="Daralt">${si('eksi')}</button><input type="range" min="3" max="${son}" step=".01" value="${mm}" aria-label="Genişlik"><button data-ek="1" aria-label="Genişlet">${si('arti')}</button></div>
   <p class="kucuk">${ne==='kart'?'Çizgiler kartın iki kenarına tam değene':'Halka paranın kenarıyla aynı olana'} kadar kaydırın.</p>
   <div class="dizi"><button class="dug ana tam" data-tamam>Tamam, aynı oldu</button></div>`;
   $('.pen-ic',d).scrollTop=0;const kut=$('.olc-'+ne,e),g=$('input',e),c=()=>{kut.style.width=mm*OL[ne][0]+'px';if(ne==='para')kut.style.height=kut.style.width};c();
   g.oninput=()=>{mm=+g.value;c()};$$('[data-ek]',e).forEach(b=>b.onclick=()=>{mm=Math.max(3,Math.min(son,mm+ +b.dataset.ek*.5/OL[ne][0]));g.value=mm;c()});$$('[data-ne]',e).forEach(b=>b.onclick=()=>{ne=b.dataset.ne;ayar()});
   $('[data-tamam]',e).onclick=()=>{D.mm=Math.round(mm*1000)/1000;kaydet();olc()}};
  const olc=()=>{mm=D.mm;const G=Math.floor((e.clientWidth-30)/mm),EN=Math.min(G,60);let c='';for(let i=0;i<=EN*2;i++){const x=(16+i*mm/2).toFixed(2),u=i%10===0?34:i%2===0?22:12;c+=`<path d="M${x} 0v${u}" stroke-width="${i%10===0?2.2:1.2}"/>`}for(let i=0;i<=EN;i+=5)c+=`<text x="${(16+i*mm).toFixed(1)}" y="52" text-anchor="middle">${i}</text>`;
   e.innerHTML=`<p style="padding-top:.6rem">Vidayı ekrana yatırın, başının altı sıfıra gelsin. Turuncu çizgiyi ucuna sürükleyin.</p>
   <div class="olc-alan" id="olc-al"><div class="olc-yer"><svg viewBox="0 0 150 44" aria-hidden="true"><path d="M2 4h9v36H2z"/><path d="M12 15h118l14 7-14 7H12z"/></svg></div><svg class="olc-cet" width="100%" height="60" aria-hidden="true"><g stroke="currentColor">${c}</g></svg><i class="olc-ciz"></i></div>
   <div class="olc-dug say"><button data-ek="-1" aria-label="Yarım milimetre azalt">${si('eksi')}</button><output aria-live="polite">${mmYaz(deger)}</output><button data-ek="1" aria-label="Yarım milimetre artır">${si('arti')}</button></div>
   ${r?`<div class="dizi"><button class="dug ana tam" data-yaz>${gz.n}. göze yaz</button></div><p class="kucuk" id="olc-yz" style="margin-top:.5rem"></p>`:''}
   <div class="not">${si('uyari')}<p><b>Boy neden önemli?</b>Uzun vida kartı deler, kısa vida tutmaz. Aynı gözden farklı boyda vida çıktıysa ikisini de yazın.</p></div>
   <div class="dizi"><button class="yazi-dug" data-yine>Cetveli yeniden ayarla</button></div>`;
   $('.pen-ic',d).scrollTop=0;const al=$('#olc-al',e),ciz=$('.olc-ciz',e),o=$('output',e),yz=$('#olc-yz',e),c2=()=>{ciz.style.left=16+deger*mm+'px';o.textContent=mmYaz(deger)},ys=()=>{if(yz)yz.innerHTML=r.boy?.[k]?`Yazılan: <b>${kac(r.boy[k])}</b> <button class="soz" data-sil>sil</button>`:''};c2();ys();
   const tas=x=>{deger=Math.max(.5,Math.min(EN,Math.round((x-$('.olc-cet',e).getBoundingClientRect().left-16)/mm*2)/2));c2()};al.onpointerdown=x=>{al.setPointerCapture?.(x.pointerId);tas(x.clientX)};al.onpointermove=x=>{if(x.buttons||x.pointerType==='touch')tas(x.clientX)};
   $$('[data-ek]',e).forEach(b=>b.onclick=()=>{deger=Math.max(.5,Math.min(EN,deger+ +b.dataset.ek/2));c2()});$('[data-yine]',e).onclick=ayar;
   e.onclick=x=>{if(x.target.closest('[data-yaz]')){r.boy=r.boy||{};const L=(r.boy[k]||'').split(', ').filter(Boolean),t=mmYaz(deger);if(!L.includes(t))L.push(t);r.boy[k]=L.slice(0,6).join(', ');kaydet(r);ys();TM?.yenile();bildir('Boyu yazıldı')}else if(x.target.closest('[data-sil]')){delete r.boy[k];kaydet(r);ys();TM?.yenile()}}};
  requestAnimationFrame(()=>D.mm?olc():ayar())}})};
