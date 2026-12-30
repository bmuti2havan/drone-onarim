// Kameranın gözü: mercek, analog karıncalanma, dijital bozulma, ısı görüntüsü. Ekran yazısı da aynı görüntüden geçer.
import * as T from 'three';
export class Goz{
 constructor(R,orn=7){this.R=R;const o={type:T.HalfFloatType,samples:4};try{this.rt=new T.WebGLRenderTarget(8,8,o)}catch{this.rt=new T.WebGLRenderTarget(8,8)}
  this.rt.depthTexture=new T.DepthTexture(8,8,T.UnsignedIntType);this.ep=new T.Matrix4;this.vp=new T.Matrix4;this.ilk=1;
  this.u={der:{value:this.rt.depthTexture},ge:{value:new T.Matrix4},bul:{value:.5},gun:{value:new T.Vector3(0,0,0)},ks:{value:new T.Vector2(1,1)},s:{value:this.rt.texture},o:{value:null},mod:{value:0},z:{value:0},sy:{value:1},th:{value:0},src:{value:new T.Vector2(1,1)},ar:{value:1.78},yan:{value:0},boz:{value:0},po:{value:1},px:{value:new T.Vector2(1,1)},hiz:{value:0},pal:{value:0},duz:{value:1}};
  this.m=new T.ShaderMaterial({uniforms:this.u,defines:{ORN:orn},depthTest:false,depthWrite:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`
  varying vec2 v;uniform sampler2D s,o,der;uniform mat4 ge;uniform float bul;uniform vec3 gun;uniform vec2 ks;uniform float mod,z,th,ar,yan,boz,po,hiz,pal;uniform float sy,duz;uniform vec2 src,px;
  float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
  vec3 ton(vec3 x){x*=po;if(duz>.5){x=clamp(x,0.,1.);return mix(x*12.92,1.055*pow(max(x,vec3(1e-4)),vec3(1./2.4))-.055,step(.0031308,x));}const mat3 a=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);x=a*x;x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.4329510)+.238081);x=clamp(b*x,0.,1.);return mix(x*12.92,1.055*pow(max(x,1e-4),vec3(1./2.4))-.055,step(.0031308,x));}
  vec2 mercek(vec2 q){if(th<=0.)return q;vec2 p=(q-.5)*2.;p.y/=ar;float r=length(p);if(r<1e-4)return q;float t=tan(r*th)/r;vec2 w=p*t/src;return w*.5+.5;}
  vec3 al(vec2 q){return ton(texture2D(s,mercek(q)).rgb);}
  vec3 ham(vec2 q){return min(texture2D(s,q).rgb,vec3(6.));}
  // pozlama süresi: kamera ve hız görüntüyü sürükler
  vec3 cek(vec2 q){vec2 m=mercek(q);if(bul<=0.)return ton(ham(m));float d=texture2D(der,m).r;vec4 e=ge*vec4(m*2.-1.,d*2.-1.,1.);vec2 w=((e.xy/e.w)*.5+.5-m)*bul;float l=length(w);if(l<.0008)return ton(ham(m));w*=min(1.,.06/l);float j=h(q*px+z)-.5;vec3 c=vec3(0.);for(int i=0;i<ORN;i++)c+=ham(m+w*((float(i)+.5+j)/float(ORN)-.5));return ton(c/float(ORN));}
  // güneş kameraya girince: hale ve mercek yansımaları
  vec3 parla(vec2 q){if(gun.z<=0.)return vec3(0.);vec2 a=vec2(ar,1.),p=(q-.5)*a,g=(gun.xy-.5)*a;float r=length(p-g);float an=atan(p.y-g.y,p.x-g.x);vec3 c=vec3(1.,.86,.62)*(.34*exp(-r*5.)+.10*exp(-r*1.5))*(1.+.16*sin(an*7.+1.)+.1*sin(an*13.));for(int i=0;i<4;i++){float k=float(i);vec2 y=-g*(.28+k*.34);float R=.035+.03*(fract(k*.85)*2.);float b=smoothstep(R,R*.86,length(p-y));c+=b*vec3(.05+.02*k,.055,.09-.018*k)*.55;}return c*gun.z;}
  void main(){vec2 q=v;
   if(yan>0.){q.x=(q.x-.5)/yan+.5;if(q.x<0.||q.x>1.){gl_FragColor=vec4(0.,0.,0.,1.);return;}}
   if(yan<0.){q.y=(q.y-.5)/-yan+.5;if(q.y<0.||q.y>1.){gl_FragColor=vec4(0.,0.,0.,1.);return;}}
   vec3 c;
   if(mod<.5){c=cek(q);vec2 e=vec2(1.)/px;vec3 bl=(al(q+vec2(e.x,e.y))+al(q-vec2(e.x,e.y)))*.5;c+=(al(q)-bl)*.35;c=1.-(1.-c)*(1.-parla(q));float lu=dot(c,vec3(.3,.6,.1));float gr=(h(floor(q*px/1.4)+fract(z)*91.)-.5);c+=gr*.03*(1.15-lu);c=mix(vec3(lu),c,1.06);}
   else if(mod<1.5){ // analog PAL
    float k=1.-sy,sat=floor(q.y*288.),f=floor(z*25.);float d=(h(vec2(sat,f))-.5)*k*k*.035;d+=smoothstep(.985-k*.16,1.,h(vec2(floor(q.y*14.),f)))*k*(h(vec2(f,3.))-.5)*.35;
    vec2 p=vec2(q.x+d,(floor(q.y*576.)+.5)/576.);float dx=1./520.;vec3 a=1.-(1.-cek(p))*(1.-parla(p)*1.25);float l=dot(a,vec3(.299,.587,.114));float l1=dot(al(p-vec2(dx*1.6,0.)),vec3(.299,.587,.114));l+=(l-l1)*.55;vec3 cr=(al(p-vec2(dx*4.,0.))+al(p-vec2(dx*8.,0.))+a)/3.;vec3 kr=cr-dot(cr,vec3(.299,.587,.114));
    vec4 y=texture2D(o,p);vec4 y2=texture2D(o,p-vec2(dx*2.,0.));l=mix(l,y.r,y.a);l=mix(l,l*.6,y2.a*(1.-y.a)*.5);kr*=1.-y.a;
    float n=h(vec2(floor(q.x*720.),sat)+f*7.13);float g=.05+k*.35;l=mix(l,n,clamp(g*g*2.2+k*k*k*.85,0.,.96));l+=(n-.5)*g*.5;kr*=.86*(1.-k*.75);
    c=(l+kr*vec3(1.04,1.,.94));c=(c-.5)*1.1+.5;c*=.93+.07*step(.5,fract(q.y*288.));c+=vec3(.018,.02,.03);
    if(boz>.5)c=vec3(n)*.75;}
   else if(mod<2.5){ // dijital
    float k=1.-sy;vec2 p=q;float f=floor(z*30.);if(k>.35){vec2 b=vec2(40.,22.);vec2 i=floor(q*b);float e=h(i+floor(z*8.)*3.1);if(e<(k-.35)*1.1){p=(i+.5)/b+(fract(q*b)-.5)/b*.25;p.x+=(h(i+f)-.5)*.05*k;}}
    c=cek(p);c=1.-(1.-c)*(1.-parla(p)*1.1);vec2 e=vec2(1.2)/px;vec3 bl=(al(p+vec2(e.x,0.))+al(p-vec2(e.x,0.))+al(p+vec2(0.,e.y))+al(p-vec2(0.,e.y)))*.25;c+=(al(p)-bl)*.45;c+=(h(floor(q*px/1.6)+fract(z)*77.)-.5)*.028;c=mix(vec3(dot(c,vec3(.33))),c,1.1);if(boz>.5)c=mix(c,vec3(dot(c,vec3(.33)))*.5,.8);vec4 y=texture2D(o,q);c=mix(c,y.rgb,y.a);}
   else { // ısı: 640x512
    vec2 g=vec2(640.,360.);vec2 p=(floor(q*g)+.5)/g;vec2 e=1.1/g;float l=0.;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)l+=texture2D(s,p+vec2(float(i),float(j))*e).r*(i==0&&j==0?.28:.09);l+=(h(floor(q*g)+floor(z*30.))-.5)*.022;l=clamp((l-.12)/.86,0.,1.);
    vec3 w=vec3(l),i=l<.25?mix(vec3(0.,0.,.03),vec3(.30,0.,.55),l*4.):l<.5?mix(vec3(.30,0.,.55),vec3(.85,.12,.35),l*4.-1.):l<.75?mix(vec3(.85,.12,.35),vec3(1.,.62,.05),l*4.-2.):mix(vec3(1.,.62,.05),vec3(1.,1.,.86),l*4.-3.);c=pal<.5?w:pal<1.5?vec3(1.-l):i;}
   vec2 a=(q-.5)*2.;c*=1.-dot(a,a)*(th>0.?.13:.035);gl_FragColor=vec4(c,1.);}`});
  this.q=new T.Mesh(new T.PlaneGeometry(2,2),this.m);this.sah=new T.Scene;this.sah.add(this.q);this.k=new T.Camera}
 // th: yarı yatay görüş açısı (rad). Merceğin köşesi de dolacak kadar geniş çekilir.
 boyut(w,h,olc,kam,cap,balik,gorAr){const ar=gorAr,u=this.u;u.ar.value=ar;if(balik){const th=cap/2*Math.PI/180;const kö=(x,y)=>{const r=Math.hypot(x,y),t=Math.tan(Math.min(1.5,r*th))/r;return [Math.abs(x*t),Math.abs(y*t)]};let X=0,Y=0;for(const [x,y] of[[1,0],[0,1/ar],[1,1/ar]]){const a=kö(x,y);X=Math.max(X,a[0]);Y=Math.max(Y,a[1])}u.th.value=th;u.src.value.set(X,Y);kam.fov=2*Math.atan(Y)*180/Math.PI;kam.aspect=X/Y}
  else{u.th.value=0;kam.aspect=ar;kam.fov=2*Math.atan(Math.tan(cap/2*Math.PI/180)/ar)*180/Math.PI}
  kam.updateProjectionMatrix();const W=Math.max(2,Math.round(w*olc*(balik?1.25:1))),Hh=Math.max(2,Math.round(balik?W/kam.aspect:h*olc));if(this.rt.width!==W||this.rt.height!==Hh){this.rt.setSize(W,Hh);this.ilk=1}u.px.value.set(w,h)}
 ciz(sah,kam,dt=1/30,gunes=null){const R=this.R;this.vp.multiplyMatrices(kam.projectionMatrix,kam.matrixWorldInverse);if(this.ilk){this.ep.copy(this.vp);this.ilk=0}this.u.ge.value.copy(this.vp).invert().premultiply(this.ep);this.ep.copy(this.vp);this.u.bul.value=this.dur?0:Math.min(1,(1/60)/Math.max(dt,.008)*(this.u.mod.value>.5?1.15:.8));
  if(gunes){const w=gunes.y,q=this.gv||(this.gv=new T.Vector3);q.copy(gunes).multiplyScalar(1000).add(kam.position).project(kam);const on=new T.Vector3(0,0,-1).applyQuaternion(kam.quaternion).dot(gunes);let x=q.x,y=q.y;if(this.u.th.value>0&&on>0){const s=this.u.src.value,r=Math.hypot(x*s.x,y*s.y),k=r>1e-4?Math.atan(r)/this.u.th.value/r:1/this.u.th.value;x=x*s.x*k;y=y*s.y*k*this.u.ar.value}this.u.gun.value.x=x*.5+.5;this.u.gun.value.y=y*.5+.5;const h=on>0&&Math.abs(x)<1.5&&Math.abs(y)<1.5?(this.gorun??1)*(1-Math.max(0,Math.max(Math.abs(x),Math.abs(y))-1)*2):0;this.u.gun.value.z+=(Math.max(0,h)-this.u.gun.value.z)*Math.min(1,dt*9)}R.setRenderTarget(this.rt);R.render(sah,kam);R.setRenderTarget(null);R.render(this.sah,this.k)}
}
