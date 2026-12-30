// Bütün şehir: Helsinki belediyesinin hava fotoğraflarından ürettiği 3B ağ, uçtukça yüklenir
import * as T from 'three';
import {TilesRenderer} from '3d-tiles-renderer';import {GLTFExtensionsPlugin,ReorientationPlugin} from '3d-tiles-renderer/plugins';
import {DRACOLoader} from 'three/examples/jsm/loaders/DRACOLoader.js';import {KTX2Loader} from 'three/examples/jsm/loaders/KTX2Loader.js';import {MeshBVH} from 'three-mesh-bvh';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),RD=Math.PI/180;
export const YERLER=[
 {id:'katedral',ad:'Helsinki, Katedral',a:'Şehir merkezi, meydan ve liman',lat:60.16955,lon:24.95225,h:18,yon:0,tur:{id:'katedral',ad:'Katedralin çevresinde tur',a:'Çatıların üstünde sekiz halka',s:'Yükselin ve ilk halkaya girin. Katedral hep ekranda kalsın.',r:6,h:[[0,62,50],[92,62,12],[130,62,-80],[92,62,-172],[-0,62,-210],[-92,62,-172],[-130,62,-80],[-92,62,12]]}},
 {id:'santral',ad:'Helsinki, Suvilahti',a:'Eski santral ve gaz depoları',lat:60.18640,lon:24.97080,h:18,yon:0,tur:{id:'santral',ad:'Santralin çevresinde tur',a:'Bacalara dikkat, sekiz halka',s:'Yükselin ve ilk halkaya girin. Bacalardan uzak durun.',r:6,h:[[-0,75,-130],[-134,75,-74],[-190,75,60],[-134,75,194],[0,75,250],[134,75,194],[190,75,60],[134,75,-74]]}},
 {id:'kale',ad:'Helsinki, Suomenlinna',a:'Deniz kalesi, surlar ve adalar',lat:60.14330,lon:24.98420,h:18,yon:0,tur:{id:'kale',ad:'Kale turu',a:'Surların ve kıyının üstünden',s:'Yükselin ve kıyıya doğru ilk halkaya girin.',r:6,h:[[-0,40,-170],[-120,40,-120],[-170,40,0],[-120,40,120],[0,40,170],[120,40,120],[170,40,-0],[120,40,-120]]}}];
const DENIZ=-17;let M=[],bak=null;const ray=new T.Ray,r2=new T.Ray,h={point:V(),distance:0,faceIndex:0},N=V(0,1,0),S={n:V(),der:0,tur:''},yn=V(0,1,0),p2=V(),q=V(),im=new T.Matrix4;
// yakın karolar: her kare bir kez seçilir
const yakin=(p,r)=>{const L=[];for(const m of M){if(!m.parent||!m.aktif)continue;const s=m.kure;if(s.center.distanceToSquared(p)<(s.radius+r)**2)L.push(m)}return L};
const agac=m=>m.bvh||(m.bvh=new MeshBVH(m.geometry,{maxLeafTris:10}));
const isinH=(p,y,en)=>{let b=en,H=null;ray.origin.copy(p);ray.direction.copy(y);for(const m of M){if(!m.aktif)continue;const s=m.kure;q.copy(s.center).sub(p);const t=q.dot(y);if(t<-s.radius||t>b+s.radius||q.lengthSq()-t*t>s.radius*s.radius)continue;r2.copy(ray).applyMatrix4(m.ters);const k=agac(m).raycastFirst(r2,T.DoubleSide,0,b);if(k&&k.distance<b){b=k.distance;H=[k,m]}}return H?{d:b,k:H[0],m:H[1]}:null};
export const isin=(p,y,en)=>isinH(p,y,en)?.d??99;
const AS=V(0,-1,0),yo=V();let ys={x:1e9,y:0,z:0,s:0};
export const yer=(x,z,y=150)=>{if(Math.abs(x-ys.x)<.03&&Math.abs(z-ys.z)<.03&&Math.abs(y-ys.y)<.03)return ys.s;const r=isinH(yo.set(x,y,z),AS,400);ys.x=x;ys.y=y;ys.z=z;if(r){yn.copy(r.k.face.normal).transformDirection(r.m.matrixWorld);if(yn.y<0)yn.negate();return ys.s=y-r.d}yn.copy(N);const u=isinH(yo.set(x,y,z),N,40);return ys.s=u?y+u.d:-60};
export const yerN=(x,z,o)=>o.copy(yn);
export const carp=(p,r)=>{S.der=0;if(!bak||bak.p.distanceToSquared(p)>9||bak.n!==M.surum){bak={p:p.clone(),L:yakin(p,5),n:M.surum}}for(const m of bak.L){p2.copy(p).applyMatrix4(m.ters);const k=agac(m).closestPointToPoint(p2,h,0,r);if(!k||k.distance>=r)continue;const de=r-k.distance;if(de>S.der){S.der=de;S.n.copy(k.point).applyMatrix4(m.matrixWorld).sub(p).negate();const d=S.n.length();d<1e-5?S.n.set(0,1,0):S.n.multiplyScalar(1/d);S.tur=S.n.y>.7?'zemin':'duvar'}}return S.der>0?S:null};
export async function sehir(R,kam,Y,{az,iyi},ilerle){
 const bosM=new T.MeshBasicMaterial({color:0xffffff,side:T.DoubleSide});bosM.onBeforeCompile=s=>{s.vertexShader='varying vec3 vw;\n'+s.vertexShader.replace('#include <fog_vertex>','#include <fog_vertex>\nvw=(modelMatrix*vec4(transformed,1.)).xyz;');s.fragmentShader='varying vec3 vw;\n'+s.fragmentShader.replace('#include <color_fragment>','float dn=smoothstep('+(DENIZ+.9).toFixed(2)+','+(DENIZ+2.2).toFixed(2)+',vw.y);vec2 q=vw.xz*.35;float dl=sin(q.x+sin(q.y*1.7))*sin(q.y*1.3+sin(q.x*.8));diffuseColor.rgb=mix(vec3(.030,.066,.082)*(1.+dl*.16),vec3(.20,.19,.17),dn);')};
 const sah=new T.Scene,dl=new DRACOLoader().setDecoderPath('draco/').setWorkerLimit(2),kt=new KTX2Loader().setTranscoderPath('basis/').detectSupport(R),t=new TilesRenderer('helsinki/yakin.json?s=__SURUM2__');M.surum=0;
 t.registerPlugin(new GLTFExtensionsPlugin({dracoLoader:dl,ktxLoader:kt}));t.registerPlugin(new ReorientationPlugin({lat:Y.lat*RD,lon:Y.lon*RD,height:Y.h,azimuth:Math.PI}));
 t.errorTarget=15;t.lruCache.maxBytesSize=8e9;t.lruCache.minBytesSize=8e9;t.downloadQueue.maxJobs=10;t.parseQueue.maxJobs=2;
 sah.fog=new T.FogExp2(new T.Color(.70,.80,.89),.00021);
 t.addEventListener('load-model',({scene,tile})=>{scene.updateMatrixWorld(true);scene.traverse(m=>{if(!m.isMesh)return;const e=m.material,x=e.map;if(x){x.anisotropy=az?1:4}m.material=x?new T.MeshBasicMaterial({map:x,side:T.DoubleSide}):bosM;e.dispose?.();m.karo=tile;M.push(m)})});
 t.addEventListener('dispose-model',({scene})=>{scene.traverse(m=>{if(m.isMesh){m.bvh=null;const i=M.indexOf(m);if(i>=0)M.splice(i,1)}});M.surum++;bak=null});
 t.addEventListener('tile-visibility-change',({scene,visible})=>{scene?.traverse(m=>{if(m.isMesh){m.aktif=visible;if(visible){m.updateWorldMatrix(true,false);m.ters=(m.ters||new T.Matrix4).copy(m.matrixWorld).invert();m.geometry.boundingSphere||m.geometry.computeBoundingSphere();m.kure=m.geometry.boundingSphere.clone().applyMatrix4(m.matrixWorld)}}});M.surum++;ys.x=1e9});
 sah.add(t.group);
 // gök: gerçek gökyüzü fotoğrafının ufuk üstü bölümü
 const gok=await new T.TextureLoader().loadAsync('degirmen/gok.webp');gok.colorSpace=T.SRGBColorSpace;gok.minFilter=T.LinearFilter;gok.generateMipmaps=false;gok.wrapS=T.RepeatWrapping;
 const kub=new T.Mesh(new T.SphereGeometry(1,48,32),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{g:{value:gok}},vertexShader:'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position*100.,1.);gl_Position=p.xyww;}',fragmentShader:'varying vec3 d;uniform sampler2D g;void main(){vec3 n=normalize(d);float e=asin(n.y);vec3 c=texture2D(g,vec2(atan(-n.z,n.x)/6.2831853+.5,(max(e,0.)*.93+.13)/3.14159265+.5)).rgb;gl_FragColor=vec4(mix(vec3(.70,.80,.89),c,smoothstep(-.005,.10,e)),1.);}'}));kub.frustumCulled=false;kub.renderOrder=-1;sah.add(kub);
 // Halkalar: kalkış yerine göre sabittir, bakış yönüne bağlı değildir. İnen parça silinmez.
 const HALKA=az?[[[4000,45],[120,2.5],[40,.8]],[[300,8]],[[800,20]]]:iyi?[[[4000,45],[160,1.3],[90,.5]],[[350,3]],[[800,8]],[[1600,14]],[[2500,14]]]:[[[4000,45],[160,1.5],[50,.5]],[[350,5]],[[800,12]],[[1600,20]],[[2500,20]]],BEK=az?165:iyi?360:325;let as=-1,bosT=0,bitti=false,son=performance.now(),sonY=0;const top=HALKA.length;
 const ekle=()=>{for(const [r,g] of HALKA[++as]){const c=new T.OrthographicCamera(-r,r,r,-r,1,2400);c.position.y=1200;c.rotation.x=-Math.PI/2;c.updateMatrixWorld();c.updateProjectionMatrix();t.setCamera(c);t.setResolution(c,Math.round(2*r*15/g),Math.round(2*r*15/g))}bosT=0};
 const bekleyen=()=>t.stats.queued+t.stats.downloading+t.stats.parsing;
 // bir halka bitmeden öbürü başlamaz
 const guncel=()=>{if(bitti)return;t.update();const n=performance.now();if(t.stats.loaded!==sonY){sonY=t.stats.loaded;son=n}if(bekleyen()||t.stats.loaded<20){bosT=0;return}if(!bosT)bosT=n;if(n-bosT>500){if(as<top-1)ekle();else bitti=true}};
 const durum=()=>bitti?1:(as+(bosT?1:.5))/top;
 const hazir=async yaz=>{ekle();for(;;){t.update();const n=performance.now();if(t.stats.loaded!==sonY){sonY=t.stats.loaded;son=n}ilerle(Math.min(.99,t.stats.loaded/BEK));yaz?.(Math.min(99,Math.round(t.stats.loaded/BEK*100)));if(bekleyen()===0&&t.stats.loaded>20){if(!bosT)bosT=n;if(n-bosT>500)break}else bosT=0;if(n-son>60000)throw new Error('Harita inmiyor, inen parça '+t.stats.loaded+', hatalı '+t.stats.failed);await new Promise(r=>setTimeout(r,50))}};
 return {sah,t,guncel,durum,hazir,keskin(){},KP:[],KAYIP:[]}}
