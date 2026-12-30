// Gözlükteki yazılar
import * as T from 'three';
export class Osd{
 constructor(){this.c=document.createElement('canvas');this.x=this.c.getContext('2d');this.t=new T.CanvasTexture(this.c);this.t.colorSpace=T.NoColorSpace;this.t.generateMipmaps=false;this.t.minFilter=T.LinearFilter;this.kur('analog')}
 kur(g){this.g=g;const [w,h]=g==='o3'?[1280,720]:[720,576];this.c.width=w;this.c.height=h;this.t.dispose();this.t.needsUpdate=true}
 oran(ar){const w=Math.round(this.c.height*Math.min(2.4,ar)/2)*2;if(this.c.width!==w){this.c.width=w;this.t.dispose();this.t.needsUpdate=true}}
 ciz(o){const {x,c}=this,w=c.width,h=c.height,A=this.g!=='o3',s=Math.min(A?34:48,Math.max(A?25:26,12.5*w/(o.en||w))),m=s*1.3;x.clearRect(0,0,w,h);x.font=`700 ${s}px ${A?'"Courier New",ui-monospace,monospace':'Govde,sans-serif'}`;x.textBaseline='middle';x.lineJoin='round';
  const y=(t,px,py,al='left',k=1)=>{x.textAlign=al;if(k!==1)x.font=x.font.replace(/\d+px/,Math.round(s*k)+'px');x.lineWidth=A?6:5;x.strokeStyle='rgba(0,0,0,.95)';x.strokeText(t,px,py);x.fillStyle='#fff';x.fillText(t,px,py);if(k!==1)x.font=x.font.replace(/\d+px/,s+'px')};
  const u=o.u,L=w*.07,R=w*.93,U=h*(o.dik?.09:.2),D=h*.91,L2=o.dik?L:w*.25,R2=o.dik?R:w*.75,sa=q=>String(q|0).padStart(2,'0'),hv=u.volt/u.c.h,yan=(o.z*2|0)%2;
  y(sa(o.sure/60)+':'+sa(o.sure%60),L,U+(A?m:2*m));y((A?'RSSI ':'LQ ')+Math.round(o.sin*(A?99:100)),L,U);if(!A)y((o.sin*50|0)+' Mbps',L,U+m);
  if(hv>3.5||yan)y(u.volt.toFixed(1)+'V  '+hv.toFixed(2),L2,D);y((u.mah|0)+' mAh',L2,D-m);y(u.akim.toFixed(0)+' A',L2,D-2*m);y(o.mod,R2,D,'right');y('GAZ '+Math.round(o.gaz*100),R2,D-m,'right');
  y(o.yuk.toFixed(0)+' m',w*.87,h*.5,'right');y((u.v.length()*3.6).toFixed(0)+' km/sa',w*.13,h*.5);
  if(u.arm||o.z<1e9){x.strokeStyle='rgba(0,0,0,.8)';for(const [q,r] of[['rgba(0,0,0,.8)',5],['#fff',2.4]]){x.strokeStyle=q;x.lineWidth=r;x.beginPath();x.moveTo(w/2-20,h/2);x.lineTo(w/2-7,h/2);x.moveTo(w/2+7,h/2);x.lineTo(w/2+20,h/2);x.moveTo(w/2,h/2-7);x.lineTo(w/2,h/2-13);x.stroke()}}
  if(o.mod!=='ACRO'&&!u.kirik){x.save();x.translate(w/2,h/2);x.rotate(-o.yat);const e=Math.max(-h*.28,Math.min(h*.28,o.bas*h*.42));for(const [q,r] of[['rgba(0,0,0,.7)',5],['#fff',2.2]]){x.strokeStyle=q;x.lineWidth=r;x.beginPath();for(const k of[-1,1]){x.moveTo(k*w*.10,e);x.lineTo(k*w*.17,e)}x.stroke()}x.restore()}
  const uy=u.kirik?'KAZA':!u.arm?(u.pil<=0?'PİL BİTTİ':'DISARMED'):hv<3.3&&yan?'PİL BİTİYOR, İNİN':hv<3.5&&yan?'PİL AZ':o.sin<.3&&yan?'SİNYAL ZAYIF':'';if(uy)y(uy,w/2,h*.72,'center',1.15);if(o.not)y(o.not,w/2,h*.79,'center');this.t.needsUpdate=true}
}
