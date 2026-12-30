import {Vector3} from 'three';import {Ucak,DT,RD} from '../src/fizik.js';import {DR} from '../src/dronlar.js';
const env={yer:()=>0,yerN:(x,z,o)=>o.set(0,1,0),carp:()=>null,ruzgar:new Vector3,isin:null};
const g=o=>({gaz:0,don:0,ileri:0,yan:0,mod:'N',...o}),kos=(u,s,f)=>{for(let i=0;i<s/DT;i++)u.adim(typeof f==='function'?f(u,i*DT):f,env)};
const n=x=>+x.toFixed(2);
for(const k of['mini','mavic','neo']){const u=new Ucak(DR[k]);u.sifirla(new Vector3(0,.06,0),0);u.durum='kalkis';kos(u,6,g());console.log(k,'kalkış',u.durum,n(u.p.y));
 for(const m of['N','S']){kos(u,3,g({gaz:1,mod:m}));const vy=n(u.v.y);kos(u,3,g({mod:m}));kos(u,9,g({ileri:1,mod:m}));const v=n(-u.v.z),e=n(u.egim()/RD);const z=u.p.z;let t=0;while(Math.hypot(u.v.x,u.v.z)>.3&&t<9){u.adim(g({mod:m}),env);t+=DT}console.log(' ',m,'çıkış',vy,'ileri',v,'eğim',e,'duruş s',n(t),'m',n(z-u.p.z),'y',n(u.p.y))}
 const y0=u.yon();kos(u,1,g({don:1}));console.log('  dönüş sağ °/s',n((y0-u.yon())/RD));kos(u,3,g());env.ruzgar.set(8,0,0);const x=u.p.x;kos(u,8,g());console.log('  8 m/s rüzgârda kayma',n(u.p.x-x),'pil',n(u.pil*100));env.ruzgar.set(0,0,0);
 u.rthY=30;u.durum='rth';let t=0;while(u.durum!=='yerde'&&t<200){u.adim(g(),env);t+=DT}console.log('  eve dönüş s',n(t),n(u.p.x),n(u.p.z),u.olay,u.durum)}
for(const k of['fpv','fpv6']){const u=new Ucak(DR[k]);u.sifirla(new Vector3(0,.05,0),0);u.arm=true;kos(u,3,g({gaz:.8,mod:'KOLAY'}));kos(u,3,g({gaz:.5,mod:'KOLAY'}));const y=u.p.y;kos(u,4,g({gaz:.5,mod:'KOLAY'}));console.log(k,'irtifa tutma',n(y),n(u.p.y),'motor',n(u.m),'gaz',n((u.m-.06)/.94));
 u.p.y=100;u.v.set(0,0,0);kos(u,.5,g({gaz:1,mod:'ANGLE'}));console.log('  tam gaz .5s vy',n(u.v.y),'V',n(u.volt),'A',n(u.akim));u.p.y=300;kos(u,8,(u)=>g({gaz:1,ileri:0,mod:'ACRO'}));console.log('  düz tırmanış km/h',n(u.v.y*3.6));
 u.v.set(0,0,0);u.q.identity();kos(u,.24,g({gaz:.8,ileri:.65,mod:'ACRO'}));kos(u,7,(u)=>g({gaz:1,ileri:0,mod:'ACRO'}));console.log('  hız km/h',n(Math.hypot(u.v.x,u.v.z)*3.6),'eğim',n(u.egim()/RD),'dy',n(u.v.y));
 u.q.identity();u.w.set(0,0,0);let t=0,top=0;while(top<2*Math.PI&&t<3){u.adim(g({gaz:.3,yan:1,mod:'ACRO'}),env);top+=-u.w.z*DT;t+=DT}console.log('  tam takla s',n(t),'mah',n(u.mah));
 u.sifirla(new Vector3(0,12,0),0);u.arm=true;kos(u,3,g({gaz:0,mod:'ANGLE'}));console.log('  12 m düşüş',u.olay)}
