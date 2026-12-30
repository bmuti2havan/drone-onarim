// Terk edilmiş bloklar: içinden uçulan, yıkılmaya yüz tutmuş apartmanlar
import {yer,ras,kutuEk,fbm} from './arazi.js';
export const BLOKLAR=[// x,z,yön,açıklık sayısı,kat,yıkım ucu(-1 sol,1 sağ,0 yok),hasar
 [-6,-62,0,9,7,1,.42],[52,-22,1.5708,8,9,-1,.34],[-58,-18,1.5708,8,6,1,.5],[8,-118,.12,10,9,0,.30],[84,-92,.7,7,5,-1,.62],[-92,-86,1.2,7,8,1,.38],[60,58,-.25,8,7,1,.45],[-54,64,.35,7,5,-1,.58]];
const AC=6,D=13,K=3.05;
export function blokYap({T,grup,kat,TK,agacKoy}){
 const r=ras(8812),V=(x,y,z)=>new T.Vector3(x,y,z),KP=[],bt=[1,1,1];
 const demir=(g,x,y,z,yon,n,u)=>{for(let i=0;i<n;i++){const L=.35+r()*u;g.sil('duz',x+(r()-.5)*AC*.8,y+(r()-.5)*.12,z,.011,.011,L,[.30,.15,.08],{bos:1,n:4,e:yon==='z'?[Math.PI/2+(r()-.5)*.9,0,(r()-.5)*.7]:[(r()-.5)*.7,0,Math.PI/2+(r()-.5)*.9]})}};
 BLOKLAR.forEach(([bx,bz,ry,N,KS,uc,ha],bi)=>{const g=grup(bx,yer(bx,bz)+.1,bz,ry),W=N*AC,rk=[[.97,.95,.90],[.90,.94,.93],[1,.93,.82],[.93,.91,.95],[.96,.90,.86]][bi%5],ic=[[.90,.95,.86],[1,.92,.80],[.88,.93,.95]];
  // yıkılan uçta her açıklığın ayakta kalan kat sayısı
  const boyu=i=>{if(!uc)return KS;const u=uc>0?N-1-i:i;return u===0?Math.max(1,Math.round(KS*.25)):u===1?Math.max(2,Math.round(KS*.55)):u===2?KS-1:KS};
  const tun=bi===0?2:bi===1?3:-1; // uçuş koridoru olan kat
  g.kutu('beton',0,-.05,0,W+1,.3,D+1.2,[.62,.62,.6]);
  const dos=[];for(let i=0;i<N;i++){dos[i]=[];for(let k=1;k<=KS;k++){const var_=k<=boyu(i);dos[i][k]=var_&&!(r()<ha*.34&&k<KS&&k!==tun&&k!==tun+1&&boyu(i)===KS);}}
  for(let i=0;i<N;i++){const x=-W/2+AC*(i+.5),H=boyu(i);
   for(let k=1;k<=H;k++)if(dos[i][k])g.kutu('beton',x,k*K,0,AC+.02,.22,D,[.86,.86,.84]);else{// yarım kalmış döşeme ve sarkan demir
     const w=1.6+r()*1.6;g.kutu('beton',x,k*K,-D/2+w/2,AC,.22,w,bt);demir(g,x,k*K,-D/2+w+.2,'z',7,1.1);if(r()<.6){g.kutu('beton',x+.4,k*K-1.25,D/2-1.5,AC*.7,.2,2.9,[.8,.8,.78],{e:[-.95,r()*.2,.06]})}}
   if(H<KS){demir(g,x,H*K+.2,D/2*(r()-.5),'z',5,1.3);if(uc)g.kutu('beton',x,H*K-.35+K*.55,(r()-.5)*4,AC*.9,.2,D*.45,[.8,.79,.77],{e:[(r()-.5)*.3,0,uc*(.5+r()*.4)]})}
   for(let k=0;k<H;k++){const y=k*K+.11,h=K-.22,yb=k*K+K/2;
    // taşıyıcı enine duvar, kapı boşluğuyla
    const du=(X)=>{const kp=k===tun;if(kp){g.kutu('isli',X,yb,-D/2+2.1,.2,h,4.2,ic[k%3]);g.kutu('isli',X,yb,D/2-2.1,.2,h,4.2,ic[k%3]);return}if(r()<ha*.45)return;const p=-1.2+r()*2.4;g.kutu('isli',X,yb,(-D/2+p-.55)/2,.2,h,p-.55+D/2,ic[(k+i)%3]);g.kutu('isli',X,yb,(D/2+p+.55)/2,.2,h,D/2-p-.55,ic[(k+i)%3]);g.kutu('isli',X,y+h-.35,p,.2,.7,1.1,ic[(k+i)%3])};
    if(i%2===0||k===0)du(x-AC/2+(i===0?.1:0));if(i===N-1||k>=boyu(i+1))if(k!==tun)g.kutu('yikik',x+AC/2-.1,yb,0,.2,h,D*(r()<.3?.55:1),rk);
    if(i===0&&k!==tun&&r()>.15)g.kutu('yikik',x-AC/2+.1,yb,0,.2,h,D,rk);
    // orta koridor duvarı
    if(k!==tun&&r()>ha*.8){const p=(r()-.5)*2;g.kutu('isli',x-AC/4+p/2-.3,yb,1.1,AC/2+p-.6,h,.14,ic[k%3]);if(r()>.4)g.kutu('isli',x+AC/4+p/2+.35,yb,1.1,AC/2-p-.7,h,.14,ic[k%3])}
    // cephe: iki yüz, pencere boşluğu, kimi pano düşmüş
    for(const yz of[-1,1]){const z=yz*(D/2-.1),dus=r()<ha*.62&&k>0;if(dus){if(r()<.45)g.kutu('yikik',x-AC*.32,y+.5,z,AC*.36,1,.2,rk);if(r()<.4)demir(g,x,y+.1,z+yz*.2,'z',5,.8);continue}
     const giris=k===0&&r()<.35,pw=giris?1.8:2.3+r()*.5,ph=giris?2.35:1.45,alt=giris?0:.85,yn=(AC-pw)/2;g.kutu('yikik',x-pw/2-yn/2,yb,z,yn,h,.2,rk);g.kutu('yikik',x+pw/2+yn/2,yb,z,yn,h,.2,rk);if(alt)g.kutu('yikik',x,y+alt/2,z,pw,alt,.2,rk);const us=h-alt-ph;if(us>.05)g.kutu('yikik',x,y+h-us/2,z,pw,us,.2,rk);
     if(!giris&&r()<.42){const c=[.55,.50,.42];g.kutu('duz',x,y+alt+.04,z,pw,.07,.08,c,{bos:1});g.kutu('duz',x,y+alt+ph-.04,z,pw,.07,.08,c,{bos:1});for(const q of[-.5,0,.5])if(r()<.8)g.kutu('duz',x+q*(pw-.07),y+alt+ph/2,z,.07,ph,.08,c,{bos:1,e:[0,0,r()<.15?.25:0]});if(r()<.5)g.kutu('cam',x-pw/4,y+alt+ph*.3,z,pw*.42,ph*.5,.012,[.12,.16,.17],{bos:1,e:[0,0,.05]})}
     // balkon
     if(yz>0&&k>0&&i%2===(bi%2)&&r()>.22){const eg=r()<ha*.45?.22+r()*.5:0;g.kutu('beton',x,y-.06-eg*.45,z+.75,AC*.78,.16,1.4,[.88,.87,.85],{e:[eg,0,0]});if(!eg){if(r()<.5)g.kutu('yikik',x,y+.5,z+1.4,AC*.78,.95,.09,rk.map(v=>v*.92));else for(let q=0;q<9;q++)if(r()<.7)g.sil('duz',x-AC*.38+q*AC*.095,y+.5,z+1.4,.013,.013,.95,[.33,.18,.1],{bos:1,n:4});g.kutu('duz',x,y+.98,z+1.4,AC*.78,.04,.05,[.36,.2,.12],{bos:1})}else demir(g,x,y-.3,z+1.3,'z',4,.7)}}
    // içeride enkaz
    if(k!==tun)for(let q=0;q<2;q++)if(r()<.5){const s=.2+r()*.5;g.kutu('isli',x+(r()-.5)*4.5,y+s*.25,(r()-.5)*10,s*1.6,s*.5,s,[.9,.86,.8],{bos:1,e:[r()*.4,r()*3,r()*.4]})}}}
  // çatı: parapet, asansör kulesi, anten, yosun
  for(let i=0;i<N;i++)if(boyu(i)===KS){const x=-W/2+AC*(i+.5),y=KS*K+.11;for(const s of[-1,1])if(r()>.25)g.kutu('yikik',x,y+.35,s*(D/2-.1),AC,.7,.2,rk);if(i===(N>>1)){g.kutu('yikik',x,y+1.4,0,4.2,2.8,4.6,rk);g.kutu('beton',x,y+2.9,0,4.8,.2,5.2,bt)}else if(r()<.45){const n=1+r()*3|0;for(let q=0;q<n;q++)g.sil('duz',x+(r()-.5)*4,y+1.1,(r()-.5)*8,.02,.025,2.2+r(),[.36,.34,.32],{bos:1,n:5,e:[(r()-.5)*.4,0,(r()-.5)*.4]})}}
  // moloz yığını
  const mol=(cx,cz,R1,n)=>{for(let q=0;q<n;q++){const a=r()*6.28,d=Math.sqrt(r())*R1,yk=(1-d/R1)*R1*.36,s=.25+r()*r()*1.7;g.kutu(r()<.3?'yikik':r()<.5?'isli':'beton',cx+Math.cos(a)*d,yk*r(),cz+Math.sin(a)*d*.8,s*(1+r()),s*.35+.1,s*(.8+r()*.6),[.86,.83,.79],{e:[(r()-.5)*1.1,r()*3,(r()-.5)*1.1],bos:s<.7,tur:'yok'})}for(let q=0;q<n/5;q++){const a=r()*6.28,d=r()*R1*.8;g.sil('duz',cx+Math.cos(a)*d,(1-d/R1)*R1*.36+.4,cz+Math.sin(a)*d*.8,.012,.012,1.3+r(),[.34,.18,.1],{bos:1,n:4,e:[r()*1.6,r()*3,r()*1.6]})}};
  if(uc)mol(uc*(W/2+1),0,8.5,95);for(let q=0;q<3;q++)mol((r()-.5)*W*.8,(r()<.5?-1:1)*(D/2+1.8),2.4,14);
  // uçuş yolu: koridorun içinden halkalar
  if(tun>=0){const y=tun*K+K/2,s=uc>0?1:-1;KP.push([bi,[-s*(W/2+7),y,0],2.2],[bi,[-s*(W/2-AC*1.5),y,0],1.35],[bi,[s*AC*.5,y,0],1.35])}
  const nk=[[-W/2-3,D/2+3],[W/2-4,-D/2-3],[W/2+6,D/2+4],[-W/4,D/2+4.5]];nk.forEach(([x,z],i)=>{if(r()<.75){const p=g.don(x,0,z);agacKoy(p.x,p.z,[0,1,4][r()*3|0],-.7+r()*.5)}})});
 // avlu: hurda arabalar, varil, kopuk direkler, salıncak
 const A=[[14,-30,.5],[-22,-36,2.2],[30,18,1.1],[-30,26,.2],[24,-84,2.8]];for(const [x,z,a] of A){const g=grup(x,yer(x,z)-.16,z,a),p=[.36+r()*.12,.20+r()*.06,.13];g.kutu('hurda',0,.62,0,1.72,.62,4.2,p);g.kutu('hurda',0,1.18,.2,1.5,.1,1.9,p);for(const s of[-.7,.7])for(const q of[-.7,.2,1.1])g.kutu('hurda',s,.98,q,.07,.4,.09,p,{bos:1});g.kutu('duz',0,.86,.2,1.4,.16,1.7,[.05,.05,.05],{bos:1})}
 for(const [x,z] of[[-10,-24],[-11,-23.2],[-10.4,-22.4],[35,-50],[-36,-60]]){const g=grup(x,yer(x,z),z,r()*3);if(r()<.5)g.sil('hurda',0,.44,0,.3,.3,.88,[.42,.24,.14]);else g.sil('hurda',0,.3,0,.3,.3,.88,[.20,.34,.40],{e:[Math.PI/2,0,0],bos:1})}
 {const g=grup(20,yer(20,-6),-6,.6),c=[.36,.42,.40];for(const s of[-1.7,1.7])for(const q of[-1,1])g.sil('hurda',s,1.2,q*.62,.035,.035,2.6,c,{bos:1,n:6,e:[-q*.5,0,0]});g.sil('hurda',0,2.36,0,.04,.04,3.6,c,{bos:1,n:6,e:[0,0,Math.PI/2]});for(const s of[-.8,.7]){for(const q of[-.2,.2])g.sil('duz',s+q,1.45,0,.008,.008,1.8,[.3,.28,.26],{bos:1,n:4});g.kutu('kabuk',s,.55,0,.5,.04,.2,[.7,.55,.4],{bos:1})}}
 for(const [x,z,e] of[[-14,8,.05],[18,-14,-.35],[-24,-8,.1],[34,-64,.02]]){const g=grup(x,yer(x,z),z,r()*3);g.sil('hurda',0,3.6,0,.06,.1,7.2,[.5,.5,.48],{n:8,e:[e,0,0]});g.kutu('hurda',0,7.1,.55+e*4,.12,.1,1.2,[.5,.5,.48],{bos:1})}
 // baca ve su kulesi
 {const x=112,z=-22,g=grup(x,yer(x,z),z,0);g.sil('tugla',0,19,0,1.25,2,38,[.92,.86,.82],{n:18});for(const y of[30,34,37])g.sil('duz',0,y,0,1.42,1.42,.3,[.5,.12,.08],{bos:1,n:18});g.kutu('yikik',8,3,0,11,6,16,[.95,.93,.9])}
 {const x=-108,z=4,g=grup(x,yer(x,z),z,.4);for(const a of[-1,1])for(const b of[-1,1])g.sil('hurda',a*2.6,7,b*2.6,.12,.14,14,[.42,.27,.18],{n:6,e:[b*.06,0,-a*.06]});for(const y of[4,8.5,12.5])for(const a of[-1,1]){g.kutu('hurda',a*2.5,y,0,.08,.08,5,[.4,.25,.17],{bos:1});g.kutu('hurda',0,y,a*2.5,5,.08,.08,[.4,.25,.17],{bos:1})}g.sil('hurda',0,16.2,0,3.4,3.4,4.6,[.50,.42,.36],{n:22});g.sil('hurda',0,19.3,0,.2,3.7,1.6,[.45,.30,.22],{n:22})}
 return KP.map(([bi,p,rr])=>{const [x,z,ry]=BLOKLAR[bi],q=V(...p).applyAxisAngle(V(0,1,0),ry);return [x+q.x,yer(x,z)+.1+q.y,z+q.z,rr]})}
