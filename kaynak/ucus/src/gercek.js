// Gerçek yer: gerçek dron çekimi (OpenAerialMap, CC BY 4.0), yükseklik (Terrain Tiles), bina ve yol (OpenStreetMap)
import {VectorTile} from '@mapbox/vector-tile';import {PbfReader} from 'pbf';
import {BOY,HN,HD} from './arazi.js';
const TT='https://titiler.hotosm.org/cog/bbox/',S3='https://oin-hotosm-temp.s3.us-east-1.amazonaws.com/';
export const YERLER=[
 {id:'pripyat',ad:'Pripyat',a:'1986’da boşaltılan gerçek şehir, gerçek bina yerleri',lat:51.40585,lon:30.05640,yon:.6,yikik:1,k:[]},
 {id:'tekirova',ad:'Tekirova sahili',a:'Antalya. Plaj, oteller, deniz',lat:36.50655,lon:30.53795,yon:-.5,c:'Valerii Myronov, DJI Mavic Mini, 2021',k:[['60bf4af2ded1430005e42aed/0/60bf4af2ded1430005e42aee',30.531541,36.500252,30.546447,36.513804]]},
 {id:'bozcaada',ad:'Bozcaada',a:'Ada kasabası, taş evler, liman',lat:39.83395,lon:26.0691,yon:.6,c:'Bozcaada Belediyesi ve Yer Çizenler, 2019',k:[['613b6bfe18b2fb000574fb60/0/613b6bfe18b2fb000574fb61',26.065965,39.832466,26.07017,39.835794],['613b6fe718b2fb000574fb63/0/613b6fe718b2fb000574fb64',26.066909,39.831576,26.071372,39.834344],['613b725f18b2fb000574fb66/0/613b725f18b2fb000574fb67',26.068883,39.831576,26.073775,39.833619],['613b77db18b2fb000574fb6c/0/613b77db18b2fb000574fb6d',26.070342,39.832631,26.073775,39.835564],['613b79cd18b2fb000574fb6f/0/613b79cd18b2fb000574fb70',26.070943,39.831477,26.075234,39.834246],['613b75c318b2fb000574fb69/0/613b75c318b2fb000574fb6a',26.0603,39.830851,26.064849,39.833718],['6127f9fab7012200056b5ce4/0/6127f9fab7012200056b5ce5',26.067767,39.835564,26.07017,39.838661],['613bb3ec18b2fb000574fb78/0/613bb3ec18b2fb000574fb79',26.069441,39.83352,26.071587,39.835333],['613b669518b2fb000574fb5d/0/613b669518b2fb000574fb5e',26.069205,39.83446,26.071715,39.836981]]},
 {id:'batum',ad:'Batum eski şehir',a:'Gürcistan. Liman, gemiler, yüksek binalar',lat:41.64906,lon:41.64470,yon:1.3,c:'Nikolai Nowitskii, DJI Mini 2, 2025',k:[['683c7655cc247a2d87916ebc/0/683c7655cc247a2d87916ebd',41.638889,41.645134,41.659101,41.653236]]}];
const bek=(p,ms)=>Promise.race([p,new Promise((_,r)=>setTimeout(()=>r(new Error('süre')),ms))]);
const resim=(u,ms=25000)=>bek(new Promise((ok,ol)=>{const i=new Image;i.crossOrigin='anonymous';i.onload=()=>ok(i);i.onerror=()=>ol(new Error('resim'));i.src=u}),ms);
const kar=(x,y,z)=>`https://s3.amazonaws.com/elevation-tiles-prod/terrarium/${z}/${x}/${y}.png`;
const tx=(lon,z)=>(lon+180)/360*2**z,ty=(lat,z)=>(1-Math.asinh(Math.tan(lat*Math.PI/180))/Math.PI)/2*2**z;
const tuval=(w,h=w,o)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return [c,c.getContext('2d',o)]};
export async function gercekYukle(y,ilerle,iyi){
 const {lat,lon}=y,KX=111320*Math.cos(lat*Math.PI/180),KZ=111132,L=(x,z)=>[lon+x/KX,lat-z/KZ],XZ=(lo,la)=>[(lo-lon)*KX,-(la-lat)*KZ];let n=0;const N=14,ad=()=>ilerle(Math.min(1,++n/N));
 const kutu=(x0,z0,x1,z1)=>{const [a,b]=L(x0,z1),[c,d]=L(x1,z0);return [a,b,c,d]};
 // --- yükseklik
 const dem=async(z,yr)=>{const c=[tx(L(-yr,0)[0],z),ty(L(0,-yr)[1],z),tx(L(yr,0)[0],z),ty(L(0,yr)[1],z)].map(Math.floor),w=c[2]-c[0]+1,h=c[3]-c[1]+1;const [,x]=tuval(w*256,h*256,{willReadFrequently:true});await Promise.all(Array.from({length:w*h},(_,i)=>resim(kar(c[0]+i%w,c[1]+(i/w|0),z)).then(r=>x.drawImage(r,(i%w)*256,(i/w|0)*256))));const d=x.getImageData(0,0,w*256,h*256).data,W=w*256,E=new Float32Array(W*h*256);for(let i=0;i<E.length;i++)E[i]=d[i*4]*256+d[i*4+1]+d[i*4+2]/256-32768;
  return (X,Z)=>{const [lo,la]=L(X,Z);let u=(tx(lo,z)-c[0])*256-.5,v=(ty(la,z)-c[1])*256-.5;u=Math.max(0,Math.min(W-1.01,u));v=Math.max(0,Math.min(h*256-1.01,v));const i=u|0,j=v|0,f=u-i,g=v-j,q=j*W+i;return (E[q]*(1-f)+E[q+1]*f)*(1-g)+(E[q+W]*(1-f)+E[q+W+1]*f)*g}};
 const G={lat,lon,L,XZ,ad:y.ad,yikik:y.yikik,c:y.c||'',yon:y.yon||0,H:new Float32Array(HN*HN),e0:0};
 const isD=dem(14,BOY/2+40).then(f=>{ad();G.e0=f(0,0);const T=new Float32Array(HN*HN);for(let j=0;j<HN;j++)for(let i=0;i<HN;i++){const x=i*HD-BOY/2,z=j*HD-BOY/2;let s=0;for(const [a,b] of[[0,0],[9,0],[-9,0],[0,9],[0,-9]])s+=f(x+a,z+b);T[j*HN+i]=s/5-G.e0}
  for(let j=0;j<HN;j++)for(let i=0;i<HN;i++){let s=0,k=0;for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){const p=j+a,q=i+b;if(p<0||q<0||p>=HN||q>=HN)continue;s+=T[p*HN+q];k++}G.H[j*HN+i]=s/k}}).catch(e=>{console.warn('yükseklik',e);G.duz=1});
 const isU=dem(iyi?11:10,15000).then(f=>{ad();G.uzak=(x,z)=>f(x,z)-G.e0}).catch(()=>{});
 // --- harita verisi
 G.bina=[];G.yol=[];G.alan=[];G.su=[];
 const isH=(async()=>{const j=await bek(fetch('https://tiles.openfreemap.org/planet').then(r=>r.json()),15000),url=j.tiles[0],z=14,R0=BOY/2+20,a=tx(L(-R0,0)[0],z)|0,b=tx(L(R0,0)[0],z)|0,c=ty(L(0,-R0)[1],z)|0,d=ty(L(0,R0)[1],z)|0,Is=[];
  for(let X=a;X<=b;X++)for(let Yy=c;Yy<=d;Yy++)Is.push(bek(fetch(url.replace('{z}',z).replace('{x}',X).replace('{y}',Yy)).then(r=>r.arrayBuffer()),20000).then(buf=>{const vt=new VectorTile(new PbfReader(new Uint8Array(buf)));ad();
   const nok=(p,e)=>{const n2=2**z,lo=(X+p.x/e)/n2*360-180,la=Math.atan(Math.sinh(Math.PI*(1-2*(Yy+p.y/e)/n2)))*180/Math.PI;return XZ(lo,la)};const al=(k,f)=>{const l=vt.layers[k];if(l)for(let i=0;i<l.length;i++){const q=l.feature(i);f(q,q.loadGeometry().map(r=>r.map(p=>nok(p,l.extent))),q.loadGeometry(),l.extent)}};
   const ic=r=>r.some(([x,z])=>Math.abs(x)<R0&&Math.abs(z)<R0);
   al('building',(q,g,ham,ex)=>{if(q.properties.hide_3d)return;g.forEach((r,i)=>{if(r.length<4||!ic(r))return;let s=0,cx=0,cy=0;for(let k=0;k<r.length-1;k++){s+=r[k][0]*r[k+1][1]-r[k+1][0]*r[k][1]}for(const p of ham[i]){cx+=p.x;cy+=p.y}cx/=r.length;cy/=r.length;if(cx<0||cy<0||cx>=ex||cy>=ex)return;const al2=Math.abs(s)/2;if(al2<9||s<0)return;G.bina.push({p:r.slice(0,-1),h:+q.properties.render_height||5,m:+q.properties.render_min_height||0,al:al2,rk:q.properties.colour})})});
   al('transportation',(q,g)=>{const c=q.properties.class;for(const r of g)if(ic(r)&&q.properties.brunnel!=='tunnel')G.yol.push({p:r,c})});al('landcover',(q,g)=>{if(g.some(ic))G.alan.push({p:g,c:q.properties.class})});al('landuse',(q,g)=>{if(g.some(ic))G.alan.push({p:g,c:q.properties.class,u:1})});al('water',(q,g)=>{if(g.some(ic))G.su.push({p:g,c:q.properties.class})})}).catch(e=>console.warn('harita',e)));await Promise.all(Is)})().catch(e=>{console.warn('harita',e);G.haritaYok=1});
 // --- gerçek dron çekimi
 let KA=y.k?.map(k=>({u:S3+k[0]+'.tif',b:k.slice(1)}));
 if(!KA)try{const [a,b,c,d]=kutu(-350,-350,350,350),j=await bek(fetch(`https://api.openaerialmap.org/meta?bbox=${[a,b,c,d].map(v=>v.toFixed(6))}&has_tiled=true&limit=12&order_by=gsd&sort=asc`).then(r=>r.json()),9000);KA=(j.results||[]).filter(r=>r.gsd<.6&&r.uuid).slice(0,8).reverse().map(r=>({u:r.uuid,b:r.bbox,c:r.provider||r.user?.name}));if(KA.length)G.c=[...new Set(KA.map(k=>k.c))].join(', ')}catch{KA=[]}
 G.foto=KA;const cak=(k,[a,b,c,d])=>k.b[0]<c&&k.b[2]>a&&k.b[1]<d&&k.b[3]>b;
 G.fotoUrl=(k,b,px,u)=>`${TT}${b.map(v=>v.toFixed(7)).join()}/${px}x${px}.${u}?url=${k.u}`;
 G.parca=async(x0,z0,b,px)=>{const q=kutu(x0,z0,x0+b,z0+b),L2=[];for(const k of KA){const w=Math.min(k.b[2],q[2])-Math.max(k.b[0],q[0]),h=Math.min(k.b[3],q[3])-Math.max(k.b[1],q[1]);if(w>0&&h>0)L2.push([w*h,k])}if(!L2.length)return null;L2.sort((a,b)=>a[0]-b[0]);const [c,x]=tuval(px),R=await Promise.all(L2.slice(-3).map(([,k])=>resim(G.fotoUrl(k,q,px,'webp'),20000).catch(()=>null)));if(!R.some(r=>r))throw new Error('parça');for(const r of R)if(r)x.drawImage(r,0,0);return c};
 const TB=G.TB=iyi?4096:2048;let isF=null;if(KA.length){const [c,x]=tuval(TB);G.fotoC=c;const B=[];for(let i=0;i<2;i++)for(let j=0;j<2;j++)B.push([i,j]);isF=Promise.all(B.map(async([i,j])=>{const q=kutu(-BOY/2+i*BOY/2,-BOY/2+j*BOY/2,-BOY/2+(i+1)*BOY/2,-BOY/2+(j+1)*BOY/2);const Rr=await Promise.all(KA.filter(k=>cak(k,q)).map(k=>resim(G.fotoUrl(k,q,TB/2,'webp'),45000).catch(()=>null)));Rr.forEach(r=>{if(r){x.drawImage(r,i*TB/2,j*TB/2,TB/2,TB/2);G.fotoVar=1}});ad()}))}
 await Promise.all([isD,isU,isH,isF]);ilerle(1);if(G.duz&&G.haritaYok&&!G.fotoVar)throw new Error('yer');G.resim=resim;G.tuval=tuval;return G}
export async function yerAra(q){const m=q.match(/^\s*(-?\d{1,2}[.,]\d+)\s*[,; ]\s*(-?\d{1,3}[.,]\d+)\s*$/);if(m)return [{ad:'Seçilen nokta',a:q,lat:+m[1].replace(',','.'),lon:+m[2].replace(',','.')}];const e=encodeURIComponent(q);
 const A=async()=>{const j=await bek(fetch('https://nominatim.openstreetmap.org/search?format=jsonv2&limit=6&accept-language=tr&q='+e).then(r=>r.json()),7000);return j.map(r=>({ad:r.name||r.display_name.split(',')[0],a:r.display_name.split(',').slice(1).join(',').trim(),lat:+r.lat,lon:+r.lon}))},
 B=async()=>{const j=await bek(fetch('https://photon.komoot.io/api/?limit=6&q='+e).then(r=>r.json()),9000);return j.features.map(f=>{const p=f.properties;return {ad:p.name||q,a:[p.district,p.county,p.state,p.country].filter(Boolean).join(', '),lat:f.geometry.coordinates[1],lon:f.geometry.coordinates[0]}})};
 const sd=t=>t.toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ı/g,'i').replace(/[^\p{L}\d ]/gu,' ').trim(),
 C=async()=>{SEH=SEH||await fetch('sehir.json').then(r=>r.json());const k=sd(q),w=k.split(/ +/),r=SEH.filter(v=>{const t=(v.t=v.t||sd(v[0]+' '+v[1]));return w.every(x=>t.split(' ').some(y=>y.startsWith(x)))});r.sort((a,b)=>(sd(b[0])===k||sd(b[0])===w[0])-(sd(a[0])===k||sd(a[0])===w[0]));return r.slice(0,6).map(v=>({ad:v[0],a:v[1],lat:v[2],lon:v[3]}))};
 for(const f of [A,B])try{const r=await f();if(r.length)return r}catch{}return C()}
let SEH;

