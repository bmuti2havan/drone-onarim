// Gerçek uçuş yeri: dron fotoğraflarından üretilmiş ağ, çarpışma ve 360 derece çevre
import * as T from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';import {KTX2Loader} from 'three/examples/jsm/loaders/KTX2Loader.js';import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import {MeshBVH} from 'three-mesh-bvh';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),K='degirmen/';
export const GUNES=V(-.55,.42,.72).normalize();
let DIS=null;export const disari=x=>{DIS=x};
let bvh=null;const ray=new T.Ray,h={point:V(),distance:0,faceIndex:0},cn=V(),A=V(),B=V(),C=V(),N=V(),S={n:N,der:0,tur:''},yn=V(0,1,0);let geo=null;
export const isin=(p,yon,en)=>{if(DIS)return DIS.isin(p,yon,en);if(!bvh)return 99;ray.origin.copy(p);ray.direction.copy(yon);const r=bvh.raycastFirst(ray,T.DoubleSide,0,en);return r&&r.distance<en?r.distance:99};
// altındaki ilk yüzey: içeride döşeme, dışarıda toprak ya da çatı
const AS=V(0,-1,0),yo=V();let ys={x:1e9,y:0,z:0,s:0};
export const yer=(x,z,y)=>{if(DIS)return DIS.yer(x,z,y);y??=90;if(!bvh)return 0;if(Math.abs(x-ys.x)<.03&&Math.abs(z-ys.z)<.03&&Math.abs(y-ys.y)<.03)return ys.s;ray.origin.copy(yo.set(x,y,z));ray.direction.copy(AS);const r=bvh.raycastFirst(ray,T.DoubleSide,0,200);ys.x=x;ys.y=y;ys.z=z;if(r){yn.copy(r.face.normal);if(yn.y<0)yn.negate();return ys.s=y-r.distance}yn.set(0,1,0);return ys.s=-12};
export const yerN=(x,z,o)=>DIS?DIS.yerN(x,z,o):o.copy(yn);
export const carp=(p,r)=>{if(DIS)return DIS.carp(p,r);if(!bvh)return null;const q=bvh.closestPointToPoint(p,h,0,r);if(!q||q.distance>=r)return null;N.copy(p).sub(q.point);const d=N.length();if(d<1e-5)N.set(0,1,0);else N.multiplyScalar(1/d);S.der=r-d;S.tur=N.y>.7?'zemin':'duvar';return S};
const indir=async(u,ilerle)=>{const r=await fetch(u);if(!r.ok)throw new Error(u+' '+r.status);const top=+r.headers.get('content-length')||0;if(!r.body||!top){const b=await r.arrayBuffer();ilerle(1);return b}const o=r.body.getReader(),L=[];let n=0;for(;;){const {done,value}=await o.read();if(done)break;L.push(value);n+=value.length;ilerle(Math.min(1,n/top))}const b=new Uint8Array(n);let i=0;for(const x of L){b.set(x,i);i+=x.length}return b.buffer};
export async function saha(R,{az,sayfa,surum=''},ilerle){
 const sah=new T.Scene,P={},pay={yer:.42,carp:.12,doku:.4,gok:.02},say=()=>ilerle(Object.entries(pay).reduce((s,[k,w])=>s+w*(P[k]||0),0));const kt=new KTX2Loader().setTranscoderPath('basis/').detectSupport(R);
 let dn=0;const doku=(t,i)=>kt.loadAsync(K+t+i+'.ktx2'+surum).then(x=>{x.colorSpace=T.SRGBColorSpace;x.anisotropy=az?2:6;x.flipY=false;x.needsUpdate=true;return x});
 const [gb,cb,ilk,gok]=await Promise.all([indir(K+'yer.glb'+surum,p=>{P.yer=p;say()}),indir(K+'carp.bin'+surum,p=>{P.carp=p;say()}),Promise.all(Array.from({length:sayfa},(_,i)=>doku('k',i).then(x=>{P.doku=++dn/sayfa;say();return x}))),new T.TextureLoader().loadAsync(K+'gok.webp'+surum).then(x=>{P.gok=1;say();return x})]);
 // çarpışma ağacı
 const u=new Uint32Array(cb,0,2),W=new Int16Array(cb,8,u[0]*3),q=new Float32Array(u[0]*3);for(let i=0;i<q.length;i++)q[i]=W[i]*.004;let o=8+u[0]*6;o+=o%4;geo=new T.BufferGeometry;geo.setAttribute('position',new T.BufferAttribute(q,3));geo.setIndex(new T.BufferAttribute(new Uint32Array(cb,o,u[1]*3).slice(),1));await new Promise(r=>setTimeout(r));bvh=new MeshBVH(geo,{maxLeafTris:8});
 // görünen ağ: her sayfa bir gereç, köşe rengi yalnız parlaklık eşitler
 const g=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(gb,''),M={};
 const ger=n=>M[n]||(M[n]=(()=>{const i=+n.slice(1),m=new T.MeshBasicMaterial({map:i>=0?ilk[i]:null,vertexColors:true,side:T.DoubleSide,fog:false});m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <color_fragment>',i>=0?'diffuseColor.rgb*=vColor.rgb*vColor.rgb*2.;':'diffuseColor.rgb=vColor.rgb*vColor.rgb;')};m.customProgramCacheKey=()=>i>=0?'f':'r';return m})());
 g.scene.traverse(x=>{if(x.isMesh){x.material=ger(x.material.name);x.matrixAutoUpdate=false;x.updateMatrix();x.frustumCulled=true}});sah.add(g.scene);
 // çevre: uzak zemin düz, gök kubbe; ikisi de aynı panoramadan
 gok.colorSpace=T.SRGBColorSpace;gok.minFilter=T.LinearFilter;gok.generateMipmaps=false;gok.wrapS=T.RepeatWrapping;const H0=58,RR=1900,kg=new T.SphereGeometry(1,96,90),kp=kg.attributes.position;for(let i=0;i<kp.count;i++){const d=A.fromBufferAttribute(kp,i).normalize();let t=RR;if(d.y<0)t=Math.min(RR,(H0+3)/-d.y);let y=H0+d.y*t,r=Math.hypot(d.x*t,d.z*t);if(d.y<0&&r<150)y=-40;kp.setXYZ(i,d.x*t,y,d.z*t)}
 const km=new T.ShaderMaterial({side:T.DoubleSide,uniforms:{g:{value:gok}},vertexShader:'varying vec3 w;void main(){w=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 w;uniform sampler2D g;void main(){vec3 d=normalize(w-vec3(0.,58.,0.));vec3 c=texture2D(g,vec2(atan(-d.z,d.x)/6.2831853+.5,asin(d.y)/3.14159265+.5)).rgb;gl_FragColor=vec4(mix(c,vec3(.115,.112,.108),smoothstep(-4.,-12.,w.y)),1.);}'});const kub=new T.Mesh(kg,km);kub.frustumCulled=false;kub.renderOrder=5;sah.add(kub);
 // keskin sayfalar arkadan gelir
 const keskin=async()=>{for(let i=0;i<sayfa;i++){try{const x=await doku('b',i);R.initTexture(x);const m=M['s'+i];if(m){const e=m.map;m.map=x;e?.dispose()}}catch(e){console.warn(e);return}await new Promise(r=>setTimeout(r,120))}};
 return {sah,keskin,guncel(){},KP:[],KAYIP:[]}}
