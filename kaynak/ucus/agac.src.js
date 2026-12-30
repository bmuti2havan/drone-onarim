import {Tree} from '@dgreenheck/ez-tree';
const YAP=[['mese','Oak Medium',{leaves:{count:7,size:5.2},branch:{levels:2}}],['mese2','Oak Medium',{seed:4711,leaves:{count:7,size:5},branch:{levels:2}}],['cam','Pine Medium',{leaves:{count:12,size:3.4}}],['cam2','Pine Medium',{seed:99,leaves:{count:12,size:3.3}}],['dis','Ash Medium',{leaves:{count:7,size:5},branch:{levels:2}}],['cali','Bush 1',{}]];
window.SON=[];const b64=a=>{let s='';const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)};
const ek=(o,p)=>{for(const k in p)if(p[k]&&typeof p[k]==='object')ek(o[k],p[k]);else o[k]=p[k]};
for(const [ad,pr,op] of YAP){const t=new Tree();t.loadPreset(pr);ek(t.options,op);const o=t.options;for(const k of Object.keys(o.branch.sections)){o.branch.sections[k]=Math.min(o.branch.sections[k],k==0?7:3);o.branch.segments[k]=Math.min(o.branch.segments[k],k==0?7:3)}t.generate();
 const cik=m=>{const g=m.geometry;return {p:b64(new Float32Array(g.attributes.position.array)),n:b64(new Float32Array(g.attributes.normal.array)),u:b64(new Float32Array(g.attributes.uv.array)),i:b64(new Uint32Array(g.index.array)),v:g.attributes.position.count,t:g.index.count/3}};
 SON.push({ad,opt:JSON.parse(JSON.stringify({leaf:o.leaves,bark:o.bark})),dal:cik(t.branchesMesh),yap:cik(t.leavesMesh)})}
window.BITTI=1;
