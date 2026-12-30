// Arazi yüksekliği ve çarpışma: ekran kartından bağımsız, düz sayılar
import {Vector3 as V3,Quaternion as Q} from 'three';
export const BOY=1400,HN=281,HD=BOY/(HN-1),SU=-1.6;
export const ras=t=>()=>{t|=0;t=t+0x6D2B79F5|0;let r=Math.imul(t^t>>>15,1|t);r=r+Math.imul(r^r>>>7,61|r)^r;return((r^r>>>14)>>>0)/4294967296};
const h2=(x,y)=>{let n=Math.imul(x,374761393)+Math.imul(y,668265263)|0;n=Math.imul(n^n>>>13,1274126177);return((n^n>>>16)>>>0)/4294967296};
const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*f*(f*(f*6-15)+10);g=g*g*g*(g*(g*6-15)+10);const a=h2(i,j),b=h2(i+1,j),c=h2(i,j+1),d=h2(i+1,j+1);return a+(b-a)*f+(c-a)*g+(a-b-c+d)*f*g};
export const fbm=(x,y,o=5)=>{let s=0,a=.5,t=0;for(let i=0;i<o;i++){s+=vn(x,y)*a;t+=a;x=x*2.03+17.1;y=y*2.03+9.7;a*=.5}return s/t};
export const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
export const BLOK=typeof location!=='undefined'&&/[?&]y=blok/.test(location.search);
export const yolZ=x=>(BLOK?165:78)+20*Math.sin(x/150)+8*Math.sin(x/61);
export const GOL={x:BLOK?-9000:-215,z:-150,r:72};
// yapıların altı düz olsun
export const DUZ=BLOK?[[0,0,185]]:[[0,0,46],[72,-92,34],[-64,-74,28],[118,8,26],[24,40,20]];
const ham=(x,z)=>{const r=Math.hypot(x,z);let h=(fbm(x/170+3,z/170+8)-.5)*22*ss(30,240,r)+(fbm(x/38,z/38,3)-.5)*1.5*ss(40,130,r);
 h+=ss(260,640,r)*(28+70*fbm(x/260+40,z/260+11));
 const yd=Math.abs(z-yolZ(x));h=h*ss(4,38,yd)+(fbm(x/170+3,.9)-.5)*7*ss(60,300,Math.abs(x))*(1-ss(4,38,yd));
 const g=Math.hypot(x-GOL.x,(z-GOL.z)*1.25)+(fbm(x/40,z/40,3)-.5)*34,k=ss(GOL.r*.45,GOL.r*1.25,g);h=h*k+(-6)*(1-k);return h};
const H=new Float32Array(HN*HN);{const D=DUZ.map(([x,z,r])=>[x,z,r,ham(x,z)*.35]);for(let j=0;j<HN;j++)for(let i=0;i<HN;i++){const x=i*HD-BOY/2,z=j*HD-BOY/2;let h=ham(x,z);for(const [a,b,r,y] of D){const k=ss(r*.75,r*1.7,Math.hypot(x-a,z-b));h=h*k+y*(1-k)}H[j*HN+i]=h}}
export {H};
// gerçek yer seçilince yükseklik ve su dışarıdan gelir
let SUF=(x,z)=>yer(x,z)<SU?SU:-1e9;export const suY=(x,z)=>SUF(x,z);export const araziKur=(h,su)=>{H.set(h);if(su)SUF=su};
const cl=(x,a,b)=>x<a?a:x>b?b:x;
// ağın üçgenleriyle birebir aynı yükseklik
export const yer=(x,z)=>{const u=cl((x+BOY/2)/HD,0,HN-1.001),w=cl((z+BOY/2)/HD,0,HN-1.001),i=u|0,j=w|0,f=u-i,g=w-j,a=H[j*HN+i],b=H[j*HN+i+1],c=H[(j+1)*HN+i],d=H[(j+1)*HN+i+1];return f+g<1?a+(b-a)*f+(c-a)*g:d+(c-d)*(1-f)+(b-d)*(1-g)};
export const yerN=(x,z,o)=>o.set(yer(x-.6,z)-yer(x+.6,z),1.2,yer(x,z-.6)-yer(x,z+.6)).normalize();
// çarpışma cisimleri
const HU=20,IZ=new Map,ek=(o,x,z,r)=>{for(let i=Math.floor((x-r)/HU);i<=Math.floor((x+r)/HU);i++)for(let j=Math.floor((z-r)/HU);j<=Math.floor((z+r)/HU);j++){const k=i*4096+j;(IZ.get(k)||IZ.set(k,[]).get(k)).push(o)}};
export const kutuEk=(p,q,w,h,d,tur='duvar')=>ek({t:0,p:p.clone(),q:q.clone(),qi:q.clone().invert(),h:[w/2,h/2,d/2],tur},p.x,p.z,Math.hypot(w,h,d)/2+.5);
export const silindirEk=(x,z,r,y0,y1,tur='direk')=>ek({t:1,x,z,r,y0,y1,tur},x,z,r+.5);
export const kureEk=(x,y,z,r,ry,tur='yaprak')=>ek({t:2,x,y,z,r,ry,tur},x,z,r+.5);
const a=new V3,b=new V3,BN=new V3,S={n:BN,der:0,tur:''};
export const carp=(p,r)=>{const L=IZ.get(Math.floor(p.x/HU)*4096+Math.floor(p.z/HU));S.der=0;if(!L)return null;
 for(const o of L){if(o.t===0){a.copy(p).sub(o.p).applyQuaternion(o.qi);const [hx,hy,hz]=o.h,cx=cl(a.x,-hx,hx),cy=cl(a.y,-hy,hy),cz=cl(a.z,-hz,hz);b.set(a.x-cx,a.y-cy,a.z-cz);const d=b.length();if(d>=r)continue;let de;
   if(d>1e-5){b.multiplyScalar(1/d);de=r-d}else{const mx=hx-Math.abs(a.x),my=hy-Math.abs(a.y),mz=hz-Math.abs(a.z);if(mx<my&&mx<mz){b.set(Math.sign(a.x)||1,0,0);de=mx+r}else if(my<mz){b.set(0,Math.sign(a.y)||1,0);de=my+r}else{b.set(0,0,Math.sign(a.z)||1);de=mz+r}}
   if(de>S.der){S.der=de;BN.copy(b).applyQuaternion(o.q);S.tur=o.tur}}
  else if(o.t===1){if(p.y<o.y0||p.y>o.y1)continue;const dx=p.x-o.x,dz=p.z-o.z,d=Math.hypot(dx,dz),de=o.r+r-d;if(de>S.der){S.der=de;BN.set(dx/(d||1),0,dz/(d||1));S.tur=o.tur}}
  else if(o.t===3){if(p.y-r>o.y1||p.y+r<o.y0)continue;const k=kenar(o,p.x,p.z);if(k.d>r)continue;const us=o.y1-p.y;if(k.d<0&&us<-k.d+.3){const de=us+r;if(de>S.der){S.der=de;BN.set(0,1,0);S.tur=o.tur}}else if(p.y<o.y1){const de=r-k.d,g=k.d<0?-1:1,m=Math.hypot(k.x,k.z)||1;if(de>S.der){S.der=de;BN.set(g*k.x/m,0,g*k.z/m);S.tur=o.tur}}else if(k.d<=0){const de=r-(p.y-o.y1);if(de>S.der){S.der=de;BN.set(0,1,0);S.tur=o.tur}}}
  else{const dx=(p.x-o.x)/o.r,dy=(p.y-o.y)/o.ry,dz=(p.z-o.z)/o.r;if(dx*dx+dy*dy+dz*dz<1&&S.der<=0){S.der=.001;BN.set(0,1,0);S.tur='yaprak'}}}
 return S.der>0?S:null};
// bina: tabanı çokgen, dik duvarlı
export const prizmaEk=(p,y0,y1)=>{let a0=1e9,b0=1e9,a1=-1e9,b1=-1e9;for(const [x,z] of p){a0=Math.min(a0,x);a1=Math.max(a1,x);b0=Math.min(b0,z);b1=Math.max(b1,z)}const o={t:3,p,y0,y1,tur:'duvar'};for(let i=Math.floor((a0-.6)/HU);i<=Math.floor((a1+.6)/HU);i++)for(let j=Math.floor((b0-.6)/HU);j<=Math.floor((b1+.6)/HU);j++){const k=i*4096+j;(IZ.get(k)||IZ.set(k,[]).get(k)).push(o)}return o};
const KK={d:0,x:0,z:0};const kenar=(o,x,z)=>{let ic=false,en=1e18;const P=o.p;for(let i=0,j=P.length-1;i<P.length;j=i++){const [ax,az]=P[i],[bx,bz]=P[j];if((az>z)!==(bz>z)&&x<(bx-ax)*(z-az)/(bz-az)+ax)ic=!ic;const ux=bx-ax,uz=bz-az,t=cl(((x-ax)*ux+(z-az)*uz)/(ux*ux+uz*uz||1),0,1),dx=x-ax-ux*t,dz=z-az-uz*t,d=dx*dx+dz*dz;if(d<en){en=d;KK.x=dx;KK.z=dz}}KK.d=Math.sqrt(en)*(ic?-1:1);return KK};
export const icinde=(p,x,z)=>kenar({p},x,z).d<0;
// en yakın engele uzaklık (duyarga ve sinyal için ışın yürütme)
const uzak=(p,yap)=>{let d=p.y-yer(p.x,p.z),m=HU*.5;const L=IZ.get(Math.floor(p.x/HU)*4096+Math.floor(p.z/HU));if(L)for(const o of L){let e;if(o.t===0){a.copy(p).sub(o.p).applyQuaternion(o.qi);const x=Math.max(0,Math.abs(a.x)-o.h[0]),y=Math.max(0,Math.abs(a.y)-o.h[1]),z=Math.max(0,Math.abs(a.z)-o.h[2]);e=Math.hypot(x,y,z)}else if(o.t===1){if(p.y>o.y1+1)continue;e=Math.hypot(p.x-o.x,p.z-o.z)-o.r}else if(o.t===3){const k=Math.max(0,kenar(o,p.x,p.z).d);e=Math.hypot(k,Math.max(0,p.y-o.y1))}else{if(!yap)continue;e=(Math.hypot((p.x-o.x)/o.r,(p.y-o.y)/o.ry,(p.z-o.z)/o.r)-1)*Math.min(o.r,o.ry)}if(e<d)d=e}return Math.min(d,m)};
const c=new V3;
export const isin=(p,yon,en,yap=true)=>{let t=0;for(let i=0;i<40&&t<en;i++){c.copy(p).addScaledVector(yon,t);const d=uzak(c,yap);if(d<.12&&t>.3)return t;t+=Math.max(.2,d*(yap?.9:.95))}return t>=en?99:t};
