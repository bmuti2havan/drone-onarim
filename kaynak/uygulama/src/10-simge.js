// ================= SİMGELER VE ÇİZİMLER =================
const SI={cubuk:'<path d="M4 15h16v5H4zM12 15V8.4"/><circle cx="12" cy="5.6" r="2.8"/>',
geri:'<path d="M15 5l-7 7 7 7"/>',ileri:'<path d="M9 5l7 7-7 7"/>',asagi:'<path d="M6 9l6 6 6-6"/>',kapat:'<path d="M6 6l12 12M18 6L6 18"/>',tik:'<path d="M5 12.5l4.5 4.5L19 7.5"/>',arti:'<path d="M12 5v14M5 12h14"/>',eksi:'<path d="M5 12h14"/>',
ara:'<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
menu:'<path d="M4 7h16M4 12h16M4 17h16"/>',oynat:'<path d="M8 5l11 7-11 7z" fill="currentColor"/>',durdur:'<path d="M8.500 5v14M15.500 5v14" stroke-width="3.200"/>',
ses:'<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z"/><path d="M15.500 9a4 4 0 010 6M18 6.500a7.500 7.500 0 010 11"/>',sessiz:'<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z"/><path d="M16 9.500l5 5M21 9.500l-5 5"/>',
foto:'<path d="M4 8h3.500l1.500-2.500h6L16.500 8H20v11H4z"/><circle cx="12" cy="13" r="3.500"/>',kalem:'<path d="M4 20l1-4.500L16 4.500l3.500 3.500-11 11z"/><path d="M13.500 7l3.500 3.500"/>',
vida:'<circle cx="12" cy="12" r="8.500"/><path d="M12 7.300v9.400M7.900 9.650l8.200 4.700M7.900 14.350l8.200-4.700"/>',saat:'<circle cx="12" cy="12" r="8.500"/><path d="M12 7v5.500l3.500 2"/>',
uyari:'<path d="M12 3.500L22 20H2z"/><path d="M12 10v4.500M12 17.200v.05"/>',bilgi:'<circle cx="12" cy="12" r="9"/><path d="M12 11v5.500M12 7.500v.05"/>',dis:'<path d="M9 5H5v14h14v-4M13 5h6v6M19 5l-8.500 8.500"/>',
kopya:'<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 5V4H4v12h1"/>',indir:'<path d="M12 4v11M7 11l5 5 5-5M5 20h14"/>',cop:'<path d="M5 7h14M10 7V4h4v3M7 7l1 13h8l1-13"/>',
ayar:'<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2.200"/><circle cx="9" cy="17" r="2.200"/>',goz:'<rect x="3.500" y="4" width="17" height="16" rx="2"/><path d="M12 4v16M3.500 12h17"/>',
ariza:'<rect x="9" y="8" width="6" height="8" rx="2"/><path d="M9.200 9.500L6.500 7M14.800 9.500L17.500 7M9.200 14.500L6.500 17M14.800 14.500L17.500 17"/><circle cx="5" cy="5.800" r="2.500"/><circle cx="19" cy="5.800" r="2.500"/><circle cx="5" cy="18.200" r="2.500"/><circle cx="19" cy="18.200" r="2.500"/>',
tamir:'<path d="M14 10l6-6M4.500 19.500l6-6"/><path d="M9 11.500l3.500 3.500-5.500 5.500a2.400 2.400 0 01-3.500-3.500z"/>',defter:'<path d="M6 3.500h13v17H6z"/><path d="M3.500 7.500H7M3.500 12H7M3.500 16.500H7M10.500 8.500h5M10.500 12.500h5"/>',
parca:'<path d="M12 2.800l8 4.600v9.200l-8 4.600-8-4.600V7.400z"/><circle cx="12" cy="12" r="3.600"/>',kitap:'<path d="M12 6.500C10 5 7 4.500 3.500 4.500v14C7 18.500 10 19 12 20.500c2-1.500 5-2 8.500-2v-14C17 4.500 14 5 12 6.500zM12 6.500v14"/>',
yavas:'<path d="M4 12a8 8 0 1116 0"/><path d="M12 12L8 9.500M4 16h16"/>',buyut:'<path d="M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5"/>',buyutec:'<circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500L21 21M10.500 7.800v5.400M7.800 10.500h5.400"/>',tekrar:'<path d="M5 12a7 7 0 107-7H8M11 2L8 5l3 3"/>',
mola:'<path d="M5 9h11v6a4 4 0 01-4 4H9a4 4 0 01-4-4zM16 10.500h1.500a2.500 2.500 0 010 5H16M8.500 3.500v2M12.500 3.500v2"/>',kamera:'<rect x="3" y="6" width="12" height="12" rx="2"/><path d="M15 10.500l6-3v9l-6-3"/>',pil:'<rect x="3" y="7.500" width="16" height="9" rx="2"/><path d="M21.500 11v2"/>',cetvel:'<path d="M3 15.500L15.500 3 21 8.500 8.500 21z"/><path d="M6.700 11.800l2 2M9.700 8.800l2.800 2.800M12.700 5.800l2 2"/>',sepet:'<path d="M3 5h2.500L8 15h10l2-7H6.500"/><circle cx="9" cy="19" r="1.300"/><circle cx="17" cy="19" r="1.300"/>'};
const si=(n,c='')=>`<svg class="sm ${c}" viewBox="0 0 24 24" aria-hidden="true">${SI[n]||''}</svg>`;

// ---- belirti simgeleri: aynı drone, bozuk yer turuncu ----
const BS=(()=>{const P='stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none"',U='stroke="var(--uc)" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" fill="none"',
kollar='<path d="M20 18.500L12 12M28 18.500L36 12M20 29.500L12 36M28 29.500L36 36"/>',per='<circle cx="9" cy="10" r="5.500"/><circle cx="39" cy="10" r="5.500"/><circle cx="9" cy="38" r="5.500"/><circle cx="39" cy="38" r="5.500"/>',gov='<rect x="19" y="14.500" width="10" height="19" rx="3.500"/>',
ust=`<g ${P}>${kollar}${per}${gov}</g>`,yan=(e='')=>`<g ${P} ${e}><path d="M12 20h24l-3 7H15zM12 20V16M36 20V16M5 15.500h14M29 15.500h14M17 27l-2 6M31 27l2 6"/></g>`;return {
bilmiyorum:`<g ${P}><path d="M18 17L12 12M30 17L36 12M18 31L12 36M30 31L36 36"/>${per}</g><path d="M19 19.500a5 5 0 118.100 3.900c-2 1.600-3.100 2.400-3.100 4.800M24 33.500v.05" ${U} stroke-width="3.600"/>`,
acilmiyor:`${ust}<path d="M26 14.500l-5.500 9.500h7l-5.500 9.500" ${U}/>`,
kalkmiyor:`${yan('transform="translate(0 6)"')}<path d="M4 41.500h40" ${P}/><path d="M24 15V5M19.500 9.500L24 5l4.500 4.500" ${U} stroke-dasharray="3 4.500"/>`,
motor:`<g ${P}>${kollar}<circle cx="9" cy="10" r="5.500"/><circle cx="9" cy="38" r="5.500"/><circle cx="39" cy="38" r="5.500"/>${gov}</g><circle cx="38" cy="11" r="6" fill="var(--uc)"/><path d="M28.500 6.500a11 11 0 016-5M47 15a11 11 0 01-4 5.500" ${U}/>`,
gimbal:`<g ${P}><path d="M14 8h20M24 8v5"/><rect x="11" y="15" width="26" height="22" rx="6"/><circle cx="24" cy="26" r="6.500"/><circle cx="24" cy="26" r="2"/></g><path d="M5 20a20 20 0 000 13M43 20a20 20 0 010 13" ${U}/>`,
goruntu:`<g ${P}><rect x="5" y="9" width="38" height="25" rx="3.500"/><path d="M17 41h14M24 34v7"/></g><path d="M15 16l18 11M33 16L15 27" ${U}/>`,
kumanda:`<g ${P}><path d="M9 20h30a4 4 0 014 4.500l-2 11.500a4 4 0 01-7 1.500L31 33H17l-3 4.500a4 4 0 01-7-1.500L5 24.500A4 4 0 019 20z"/><circle cx="15" cy="26.500" r="2.600"/><circle cx="33" cy="26.500" r="2.600"/></g><path d="M15 13a13 13 0 0118 0M20 17.200a6.500 6.500 0 014-1.200M30 5L18 17" ${U}/>`,
kol:`<g ${P}><path d="M20 18.500L12 12M20 29.500L12 36M28 29.500L36 36"/><circle cx="9" cy="10" r="5.500"/><circle cx="9" cy="38" r="5.500"/><circle cx="39" cy="38" r="5.500"/>${gov}</g><g ${U}><path d="M28 18.500l3-1M35 9.500l2-1.500"/><circle cx="41" cy="6.500" r="4.800"/><path d="M33.500 11.500l-3 1.500 4 2.500-3 2.500" stroke-width="2.400"/></g>`,
kayiyor:`<g transform="translate(3.500 0)">${ust}</g><path d="M2 19h6M1 24h9M2 29h6" ${U}/>`,
konum:`<g ${P}><path d="M24 43C17 34 12 27.500 12 20a12 12 0 0124 0c0 7.500-5 14-12 23z"/></g><path d="M20.500 17.500a3.700 3.700 0 116 3c-1.500 1.200-2.500 1.700-2.500 3.500M24 28.500v.05" ${U}/>`,
sensor:`<g ${P}><rect x="5" y="16" width="17" height="16" rx="5"/><circle cx="15.500" cy="24" r="3"/><path d="M43 7v34"/></g><path d="M27 18a9 9 0 010 12M32 14a15 15 0 010 20" ${U}/>`,
isinma:`<g transform="translate(0 6) scale(1 .88)">${ust}</g><path d="M17 11c-3-3 3-5 0-8M24 11c-3-3 3-5 0-8M31 11c-3-3 3-5 0-8" ${U}/>`,
yazilim:`<g ${P}><rect x="13" y="13" width="22" height="22" rx="3"/><path d="M19 8v5M24 8v5M29 8v5M19 35v5M24 35v5M29 35v5M8 19h5M8 24h5M8 29h5M35 19h5M35 24h5M35 29h5"/></g><path d="M24 18v10M19.500 24l4.500 4.500 4.500-4.500" ${U}/>`,
kart:`<g ${P}><path d="M14 6h15l6 7v29H14zM20 6v6M25 6v6"/></g><path d="M24 20v9M24 35v.05" ${U}/>`,
dustu:`${yan('transform="rotate(24 24 20) translate(1 -4)"')}<path d="M3 43h42" ${P}/><path d="M36 38l3-6M42 38l4-3M29 38l-1-4" ${U}/>`,
su:`<g ${P}><path d="M3 32c4-4 7-4 10.500 0s7 4 10.500 0 7-4 10.500 0 7 4 10.500 0M3 40c4-4 7-4 10.500 0s7 4 10.500 0 7-4 10.500 0 7 4 10.500 0"/></g><path d="M24 4c5 6.500 8 10 8 14.200a8 8 0 01-16 0C16 14 19 10.500 24 4z" ${U}/>`}})();
const bsi=i=>`<svg viewBox="0 0 48 48" aria-hidden="true">${BS[i]||''}</svg>`;

// ---- alet çizimleri ----
const yildiz=(cx,cy,r)=>{let d='';for(let i=0;i<12;i++){const a=i*Math.PI/6,q=i%2?r*.68:r;d+=(i?'L':'M')+(cx+q*Math.sin(a)).toFixed(1)+' '+(cy-q*Math.cos(a)).toFixed(1)}return d+'Z'};
const AC=(()=>{const P='stroke="currentColor" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round" fill="none"',U='stroke="var(--uc)" stroke-width="3.200" stroke-linecap="round" stroke-linejoin="round" fill="none"',F='fill="var(--uc)"',
uc=(s,l=20)=>`<g ${P}><path d="M32 ${34-l}v${l}M27 34h10v6l-2 20h-6l-2-20z"/></g>${s}`;return {
el:`<path d="M20 34V18a3.500 3.500 0 017 0v12M27 29V13a3.500 3.500 0 017 0v16M34 29V16a3.500 3.500 0 017 0v16M41 31v-8a3.500 3.500 0 017 0v16c0 9-5 15-13 15-7 0-10-3-14-9l-7-10c-2-4 3-6 6-3z" ${P}/>`,
uclar:`<g ${P}><rect x="7" y="28" width="50" height="28" rx="4"/><path d="M17 28V17M27 28V17M37 28V17M47 28V17"/></g><path d="${yildiz(17,12,4.500)}" ${F}/><path d="${yildiz(27,12,5.500)}" ${F}/><path d="M37 7.500v9M32.500 12h9M47 6v12M41 12h12" ${U}/>`,
t3:uc(`<path d="${yildiz(50,18,8)}" ${F}/>`,24),t5:uc(`<path d="${yildiz(49,19,11)}" ${F}/>`,24),ph:uc(`<path d="M49 9v20M39 19h20" stroke="var(--uc)" stroke-width="6" stroke-linecap="round"/>`,24),uzun:`<g ${P}><path d="M32 4v36M27 40h10v5l-2 15h-6l-2-15z"/></g><path d="M44 6v32M40 10l4-4 4 4M40 34l4 4 4-4" ${U}/>`,
plastik:`<path d="M20 50L46 14c4-5 9 0 5 5L24 53c-4 4-8 1-4-3z" ${P}/><path d="M10 40c6-1 9 2 9 8" ${U}/>`,cimbiz:`<path d="M30 60L20 30 30 8M34 60l10-30L34 8M28 8h8" ${P}/><path d="M32 62v.05" ${U}/>`,
isi:`<g ${P}><path d="M8 16h26a9 9 0 010 18H8zM20 34l3 22h9l-2-22"/></g><path d="M47 16c4 3 4 6 0 9s-4 6 0 9M55 16c4 3 4 6 0 9s-4 6 0 9" ${U}/>`,
havya:`<g ${P}><path d="M56 8L38 26M42 22l-6 6M39 25L14 50"/><path d="M58 14l-8-8-10 14 4 4z"/></g><path d="M14 50l-6 6M8 40c-3-3 2-5-1-9" ${U}/>`,
kutu:`<g ${P}><path d="M12 24h40v28a4 4 0 01-4 4H16a4 4 0 01-4-4zM9 14h46v10H9z"/></g><path d="M22 40h20" ${U}/>`,orgu:`<g ${P}><circle cx="26" cy="28" r="19"/><circle cx="26" cy="28" r="7"/></g><path d="M45 28v24h10M41 36l8-4M41 44l8-4" ${U}/>`,
firca:`<g ${P}><path d="M8 20h36v10H8zM44 25h13"/></g><path d="M13 30v12M20 30v12M27 30v12M34 30v12" ${U}/>`,sise:`<g ${P}><path d="M25 6h14v10l6 8v32H19V24l6-8z"/></g><path d="M25 36h14v10H25z" ${U}/>`,
tup:`<g ${P}><path d="M14 56h36l-4-34H18zM26 22v-8h12v8"/></g><path d="M32 6v.05M24 40h16" ${U}/>`,goz:`<g ${P}><rect x="6" y="14" width="52" height="38" rx="4"/><path d="M23.300 14v38M40.600 14v38M6 33h52"/></g><path d="M14.500 24v.05M32 24v.05M32 43v.05M49.500 43v.05" ${U} stroke-width="6"/>`,
tel:`<path d="M8 48c14 10 12-26 24-26s6 26 24 14" ${P}/><path d="M50 26l8 8-10 5" ${U}/>`,telefon:`<g ${P}><rect x="17" y="5" width="30" height="54" rx="5"/><path d="M29 52h6"/></g><path d="M25 26l5 5 9-10" ${U}/>`,
sarj:`<g ${P}><rect x="8" y="12" width="22" height="26" rx="4"/><path d="M14 12V6M24 12V6M19 38v8c0 8 20 8 20-2v-6"/><rect x="33" y="26" width="12" height="12" rx="2"/></g><path d="M53 16l-5 8h7l-5 8" ${U}/>`,
alan:`<g ${P}><path d="M4 52h56M12 52V40M12 40c-6-2-6-12 0-16 6 4 6 14 0 16z"/></g><path d="M36 34h16M40 34v-4M48 34v-4M35 28h10M43 28h10M44 22V12M40 16l4-4 4 4" ${U}/>`,olcu:`<g ${P}><rect x="14" y="6" width="36" height="52" rx="5"/><rect x="21" y="13" width="22" height="12" rx="2"/><circle cx="32" cy="40" r="8"/></g><path d="M32 40l4-5" ${U}/>`}})();
const aletCiz=i=>{const t=V.T[i];return `<svg viewBox="0 0 64 64" aria-hidden="true">${AC[t?.c]||AC.uclar}</svg>`};
