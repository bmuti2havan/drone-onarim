// Uçuş fiziği. Eksen: Y yukarı, burun -Z, sağ +X. Sabit 1/500 s adım.
import {Vector3 as V3,Quaternion as Q} from 'three';
export const G=9.81,DT=1/500,RD=Math.PI/180;
const Y=new V3(0,1,0),X=new V3(1,0,0),Z=new V3(0,0,1),cl=(x,a,b)=>x<a?a:x>b?b:x;
const NV=new V3,t1=new V3,t2=new V3,t3=new V3,t4=new V3,q1=new Q,q2=new Q,q3=new Q;
// Betaflight “Actual” hız eğrisi: orta 70, en çok 670 derece/saniye
export const oran=(x,orta=70,tepe=670,ex=0)=>{const a=Math.abs(x),e=Math.pow(a,5)*ex+a*(1-ex);return x*orta+(tepe-orta)*x*e};
export class Ucak{
 constructor(c){this.c=c;this.p=new V3;this.v=new V3;this.q=new Q;this.w=new V3;this.ivme=new V3;this.ruzgar=new V3;this.sars=new V3;this.sifirla(new V3,0)}
 sifirla(p,yon){this.p.copy(p);this.v.set(0,0,0);this.w.set(0,0,0);this.q.setFromAxisAngle(Y,yon);this.ev=p.clone();this.evYon=yon;
  this.m=0;this.mot=[0,0,0,0];this.arm=false;this.durum='yerde';this.yerde=true;this.pil=1;this.mah=0;this.volt=this.c.tip==='fpv'?this.c.h*4.2:0;this.t=0;this.tilt=0;
  this.olay=null;this.kilit=null;this.vT=new V3;this.engel=99;this.engelYon=null;this.yT=0;this.kirik=false;this.sakin=0;this.gun=0;this.akim=0;this.golge=0}
 yon(){t1.set(0,0,-1).applyQuaternion(this.q);if(Math.hypot(t1.x,t1.z)<.15){t1.set(0,1,0).applyQuaternion(this.q).multiplyScalar(t1.y>0?-1:1)}return Math.atan2(-t1.x,-t1.z)}
 egim(){t1.set(0,1,0).applyQuaternion(this.q);return Math.acos(cl(t1.y,-1,1))}
 // gövdeyi hedef yönelime çeviren açısal hız isteği (gövde ekseninde)
 hedefe(qT,P,out){q3.copy(this.q).invert().multiply(qT);if(q3.w<0){q3.x*=-1;q3.y*=-1;q3.z*=-1;q3.w*=-1}const s=Math.hypot(q3.x,q3.y,q3.z),a=2*Math.atan2(s,q3.w);return out.set(q3.x,q3.y,q3.z).multiplyScalar(s>1e-6?a/s*P:0)}
 adim(g,env){const dt=DT;this.t+=dt;
  // rüzgâr ve esinti
  this.gun-=dt;if(this.gun<0){this.gun=.25+Math.random()*.5;const s=env.ruzgar.length();this.hamle=(this.hamle||new V3).set((Math.random()-.5),(Math.random()-.5)*.4,(Math.random()-.5)).multiplyScalar(s*.7)}
  const zem=env.yer(this.p.x,this.p.z,this.p.y+.25),yuk=this.p.y-zem;this.yuk=yuk;
  t1.copy(env.ruzgar);if(this.hamle)t1.add(this.hamle);t1.multiplyScalar(cl(yuk/8,.15,1));this.ruzgar.lerp(t1,dt*2.5);
  if(this.kirik)this.kirikAdim(dt,env);else this.c.tip==='fpv'?this.fpv(g,env,dt):this.dji(g,env,dt);
  this.p.addScaledVector(this.v,dt);
  const a=this.w.length();if(a>1e-6){q1.setFromAxisAngle(t1.copy(this.w).multiplyScalar(1/a),a*dt);this.q.multiply(q1).normalize()}
  this.temas(env)}
 // havanın sürüklemesi + motorun itkisi
 kuvvet(T,kx,ky,lin,dt){const m=this.c.kg;t1.copy(this.v).sub(this.ruzgar);t2.copy(t1).applyQuaternion(q1.copy(this.q).invert());
  const f=(v,k)=>-v*(Math.abs(v)*k+lin);t3.set(f(t2.x,kx),f(t2.y,ky)+T,f(t2.z,kx)).applyQuaternion(this.q);t3.multiplyScalar(1/m);t3.y-=G;this.ivme.lerp(t3,dt*40);this.v.addScaledVector(t3,dt);return t2}
 fpv(g,env,dt){const c=this.c;let thr=g.gaz;
  t4.copy(this.v).sub(this.ruzgar).applyQuaternion(q1.copy(this.q).invert());const vax=t4.y,yon=this.yon();
  const w=t2.set(0,0,0);let yaw=-oran(g.don,70,500)*RD;
  if(g.mod==='ACRO')w.set(-oran(g.ileri)*RD,yaw,-oran(g.yan)*RD);
  else{const en=(g.mod==='KOLAY'?32:55)*RD;q1.setFromAxisAngle(Y,yon);q2.setFromAxisAngle(t1.set(-g.ileri*en,0,-g.yan*en).length()>1e-5?t3.copy(t1).normalize():X,t1.length());q1.multiply(q2);this.hedefe(q1,9,w);
   // yön dönüşü dünya dikeyinde
   t3.set(0,yaw,0).applyQuaternion(q2.copy(this.q).invert());w.add(t3)}
  if(g.mod==='KOLAY'&&this.arm){// irtifa tutma: gaz ortada dururken yükseklik sabit
   const vy=cl((g.gaz-.5)*2,-1,1),hv=Math.abs(vy)<.08?0:vy*(vy>0?4.5:3);if(hv===0&&this.hT===undefined)this.hT=this.p.y;if(hv!==0||this.yerde)this.hT=undefined;
   const vh=hv===0?cl((this.hT-this.p.y)*1.6,-2,2):hv,az=cl((vh-this.v.y)*5,-7,9),cs=Math.max(.45,Math.cos(this.egim()));
   const T=(G+az)/cs;thr=Math.sqrt(cl(T/(c.itki*G),0,1));if(this.yerde&&g.gaz<.56)thr=0}
  const sag=this.volt/(c.h*4.2),hed=this.arm?.06+cl(thr,0,1)*.94:0;this.m+=(hed-this.m)*(1-Math.exp(-dt/(hed>this.m?c.tau:c.tau*1.5)));
  let T=c.kg*G*c.itki*this.m*this.m*cl(1-Math.max(0,vax)/c.v0,.0,1.12)*sag*sag;if(vax<0)T*=1+Math.min(.12,-vax*.012);
  if(this.yuk<.35&&this.arm)T*=1+.16*(1-this.yuk/.35);
  // kendi rüzgârına çökme: alçalırken gaz verince titrer
  const pw=vax<-2.5&&this.m>.25?cl((-vax-2.5)*.16,0,1.1):0;if(pw){this.sars.x+=(Math.random()-.5)*pw*2.4;this.sars.z+=(Math.random()-.5)*pw*2.4}this.sars.multiplyScalar(1-dt*22);
  const yet=this.arm?cl(this.m*5,.25,1):0;
  if(this.arm&&!(this.yerde&&g.gaz<.08))this.w.lerp(t1.copy(w).add(this.sars),1-Math.exp(-dt*yet/.024));else this.w.multiplyScalar(1-dt*2);
  const mx=[[1,1],[-1,1],[1,-1],[-1,-1]];for(let i=0;i<4;i++){const h=this.m*(1+(this.sars.x*mx[i][1]+this.sars.z*mx[i][0])*.05+((w.x-this.w.x)*mx[i][1]*-1+(w.z-this.w.z)*mx[i][0])*.03);this.mot[i]+=(cl(h,0,1.05)-this.mot[i])*dt*45}
  this.kuvvet(T,.0062,.0125,.07,dt);
  // pil: akım gazın küpüne yakın artar
  this.akim=this.arm?.6+c.tepe*Math.pow(this.m,2.7):.3;this.mah+=this.akim*1000/3600*dt;this.pil=cl(1-this.mah/c.mah,0,1);
  const d=this.pil,hc=d>.9?4.05+(d-.9)*1.5:d>.15?3.62+(d-.15)*.573:3.1+d*3.47;this.volt+=(c.h*(hc-this.akim*.0042)-this.volt)*dt*8;if(this.pil<=0)this.arm=false}
 dji(g,env,dt){const c=this.c,H=c.hiz[g.mod]||c.hiz.N,yon=this.yon();
  const ex=(x,k)=>x*(1-k)+x*x*x*k;let ix=ex(g.yan,.42),iz=ex(g.ileri,.42),iy=ex(g.gaz,.3),ir=ex(g.don,.5);const top=Math.hypot(ix,iz);if(top>1){ix/=top;iz/=top}
  if(this.durum==='yerde'){this.m+=(0-this.m)*dt*4;this.mot.fill(this.m);this.arm=this.m>.05;this.w.multiplyScalar(1-dt*8);if(!this.yerde)this.kuvvet(0,.02,.05,.05,dt);else this.v.multiplyScalar(1-dt*10);this.kilit=null;this.tiltDrain(dt,0);return}
  this.arm=true;let vx=ix*H[0],vz=iz*H[0],vy=iy>0?iy*H[1]:iy*H[2],yr=-ir*c.don[g.mod]*RD;
  if(this.durum==='kalkis'){vx=vz=0;yr=0;vy=this.p.y<this.ev.y+1.25?1.1:0;if(this.p.y>=this.ev.y+1.2){this.durum='ucus';this.kilit=null}if(this.m<.6){this.m+=dt*.55;this.mot.fill(this.m);this.tiltDrain(dt,.2);if(this.m<.55){this.v.set(0,0,0);return}}}
  if(this.durum==='rth'){const dx=this.ev.x-this.p.x,dz=this.ev.z-this.p.z,d=Math.hypot(dx,dz),yk=Math.max(this.rthY,this.p.y>this.rthY?this.p.y:0);
   if(d>1.2&&this.p.y<this.rthY-1){vx=vz=0;vy=H[1]*.8}
   else if(d>.12){const s=Math.min(12,d*.7),cs=Math.cos(yon),sn=Math.sin(yon);const hx=dx/d*s,hz=dz/d*s;vx=hx*cs-hz*sn;vz=-(hx*sn+hz*cs);vy=0;const hd=Math.atan2(-dx,-dz);let e=hd-yon;e=Math.atan2(Math.sin(e),Math.cos(e));yr=d>3?cl(e*1.5,-1.3,1.3):0;if(d>3&&Math.abs(e)>.5){vx*=.15;vz*=.15}}
   else this.durum='inis'}
  if(this.durum==='inis'){vy=-Math.min(H[2],this.yuk>4?2.5:this.yuk>.8?1.1:.4);vx*=.25;vz*=.25}
  else if(this.durum==='ucus'&&vy<0)vy=Math.max(vy,-(.38+Math.max(0,this.yuk-.5)*.85));
  // engel algılama: Spor modunda kapalı
  this.engel=99;if(g.mod!=='S'&&env.isin&&(this.durum==='ucus'||this.durum==='rth')){t1.set(this.v.x,0,this.v.z);const s=t1.length();t2.set(vx*Math.cos(yon)-vz*Math.sin(yon)*1,0,-(vx*Math.sin(yon))-vz*Math.cos(yon));const d2=t2.length();const yn=s>.6?t1.multiplyScalar(1/s):d2>.2?t1.copy(t2).multiplyScalar(1/d2):null;
   if(yn){if(!this.isT||this.t-this.isT>.05){this.isT=this.t;this.isD=env.isin(this.p,yn,18)}this.engel=this.isD;const iz2=Math.sqrt(Math.max(0,2*3.6*(this.isD-1.2-c.r)));if(d2>iz2&&t2.dot(yn)>0){const k=iz2/d2;vx*=k;vz*=k}}}
  const cs=Math.cos(yon),sn=Math.sin(yon);t1.set(vx*cs-vz*sn,vy,-vx*sn-vz*cs);
  // çubuk yumuşatma ve konum kilidi
  const bos=vx===0&&vz===0,oto=this.durum!=='ucus',hz=Math.hypot(this.vT.x,this.vT.z),artan=Math.hypot(t1.x,t1.z)>hz,iv=(oto?3:artan?{C:2,N:4,S:7.2}[g.mod]:{C:3.2,N:5,S:6.2}[g.mod])*dt,ddx=t1.x-this.vT.x,ddz=t1.z-this.vT.z,dm=Math.hypot(ddx,ddz),kk=dm>iv?iv/dm:1;this.vT.x+=ddx*kk;this.vT.z+=ddz*kk;this.vT.y+=cl(t1.y-this.vT.y,-5*dt,4*dt);
  t2.copy(this.vT);if(bos&&Math.hypot(this.v.x,this.v.z)<.35){if(!this.kilit)this.kilit=this.p.clone();const gz=this.t*.31;t2.x=cl((this.kilit.x+Math.sin(gz)*.09+Math.sin(gz*2.7)*.04-this.p.x)*1.2,-1,1);t2.z=cl((this.kilit.z+Math.cos(gz*.83)*.09-this.p.z)*1.2,-1,1)}else this.kilit=null;
  if(vy===0&&Math.abs(this.v.y)<.3){if(this.kY===undefined)this.kY=this.p.y;t2.y=cl((this.kY+Math.sin(this.t*.47)*.05-this.p.y)*2,-1,1)}else this.kY=undefined;
  const at=G*Math.tan((oto?28:{C:16,N:28,S:c.egim}[g.mod])*RD),k=.0055*c.kg;t3.copy(this.v).sub(this.ruzgar);
  let ax=(t2.x-this.v.x)*2.1+t3.x*(Math.abs(t3.x)*k+.12*c.kg)/c.kg,az=(t2.z-this.v.z)*2.1+t3.z*(Math.abs(t3.z)*k+.12*c.kg)/c.kg,ay=cl((t2.y-this.v.y)*5,-6,8);const ah=Math.hypot(ax,az);if(ah>at){ax*=at/ah;az*=at/ah}
  // istenen itki yönü -> yönelim
  t1.set(ax,G+ay,az);const Tn=t1.length();t1.normalize();this.yT+=(yr-this.yT)*dt*4;q1.setFromAxisAngle(Y,yon);q2.setFromUnitVectors(Y,t3.copy(t1).applyQuaternion(q3.copy(q1).invert()));q1.multiply(q2);
  const w=this.hedefe(q1,7.5,t4);w.y=0;t3.set(0,this.yT,0).applyQuaternion(q2.copy(this.q).invert());w.add(t3);const wx=w.x,wy=w.y,wz=w.z;this.w.x+=(wx-this.w.x)*dt*22;this.w.y+=(wy-this.w.y)*dt*22;this.w.z+=(wz-this.w.z)*dt*22;
  this.T=(this.T||Tn*c.kg)+(Tn*c.kg-(this.T||0))*dt*18;this.m=.6*Math.sqrt(this.T/(c.kg*G));const mm=[[1,1],[-1,1],[1,-1],[-1,-1]];for(let i=0;i<4;i++)this.mot[i]=this.m*(1+(-(wx-this.w.x)*mm[i][1]+(wz-this.w.z)*mm[i][0])*.02);
  this.kuvvetD(this.T,k,.12*c.kg,dt);this.tiltDrain(dt,Tn/G)}
 kuvvetD(T,k,lin,dt){t1.copy(this.v).sub(this.ruzgar);t3.set(0,T,0).applyQuaternion(this.q);t3.x-=t1.x*(Math.abs(t1.x)*k+lin);t3.z-=t1.z*(Math.abs(t1.z)*k+lin);t3.y-=t1.y*(Math.abs(t1.y)*k*.6);t3.multiplyScalar(1/this.c.kg);t3.y-=G;this.ivme.lerp(t3,dt*40);this.v.addScaledVector(t3,dt)}
 tiltDrain(dt,g){const v=Math.hypot(this.v.x,this.v.z);this.pil=cl(this.pil-dt/this.c.sure*(g?Math.pow(g,1.5)*(1+Math.pow(v/22,2)*.7):.04),0,1);if(this.pil<.06&&this.durum==='ucus')this.durum='inis'}
 kirikAdim(dt,env){this.arm=false;this.m*=1-dt*6;for(let i=0;i<4;i++)this.mot[i]*=1-dt*5;this.kuvvet(0,.02,.04,.05,dt);if(this.yerde)this.w.multiplyScalar(1-dt*5)}
 temas(env){const c=this.c,ay=c.tip==='fpv'?.05:.06,zem=env.yer(this.p.x,this.p.z,this.p.y+.25);this.yerde=false;
  let n=null,der=0,tur='';const a=this.p.y-ay-zem;if(a<0){n=env.yerN(this.p.x,this.p.z,NV);der=-a*n.y;tur='zemin'}
  const sy=env.su?env.su(this.p.x,this.p.z):-1e9;if(this.p.y<sy){this.olay={tur:'su',hiz:this.v.length()};this.kirik=true;this.arm=false;this.v.multiplyScalar(1-dt0*3);if(this.p.y<sy-.4)this.v.y=0;return}
  const h=env.carp(this.p,c.r);if(h&&h.der>der){n=NV.copy(h.n);der=h.der;tur=h.tur}
  if(!n)return;const vn=this.v.dot(n);
  if(tur==='yaprak'){this.v.multiplyScalar(1-DT*(2.2+this.v.length()*.25));if(this.v.length()>2){this.w.x+=(Math.random()-.5)*2.6;this.w.z+=(Math.random()-.5)*2.6;this.dal=(this.dal||0)+DT}if(this.dal>.55&&!this.kirik){this.olay={tur:'yaprak',hiz:this.v.length()};this.kirik=true}return}
  this.p.addScaledVector(n,der);
  if(vn<0){const siddet=-vn,eg=this.egim(),yan=this.v.length();
   const zor=tur==='zemin'?siddet>(eg<.45?c.kir*.62:c.kir*.8)||(eg>1.0&&siddet>1.2&&c.tip==='dji')||(yan>11&&siddet>.8):siddet>(c.r===.12?c.kir:c.kir*.62);
   if(!this.kirik&&zor){this.olay={tur,hiz:Math.max(siddet,yan*.7),eg};this.kirik=true;this.dal=0;this.w.add(t2.set(Math.random()-.5,Math.random()-.5,Math.random()-.5).multiplyScalar(9))}
   else if(!this.kirik&&siddet>.35)this.degdi={tur,siddet,t:this.t};
   this.v.addScaledVector(n,siddet*(1+(siddet>.8?.28:0)));t2.copy(this.v).addScaledVector(n,-this.v.dot(n));this.v.addScaledVector(t2,-Math.min(1,tur==='zemin'?dt0*9:dt0*4))}
  if(n.y>.7){this.yerde=true;if(!this.kirik&&(this.m<.3||this.durum==='yerde'||this.durum==='inis')){// ayakları üstünde düzelir
    const yon=this.yon();if(this.egim()<1.1){q1.setFromUnitVectors(Y,n);q2.setFromAxisAngle(Y,yon);q1.multiply(q2);this.hedefe(q1,10,t2);this.w.lerp(t2,.08)}else this.w.multiplyScalar(1-dt0*6);
    this.v.multiplyScalar(1-dt0*5)}
   if(c.tip==='dji'&&(this.durum==='inis'||(this.durum==='ucus'&&this.v.y<=.05&&this.iniyor))){this.durum='yerde';this.kilit=null;this.indi=this.t}}}
}
const dt0=DT;
