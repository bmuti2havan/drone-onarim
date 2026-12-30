// Dokunmatik çubuklar, klavye ve USB / Bluetooth kumanda
const cl=(x,a=-1,b=1)=>x<a?a:x>b?b:x,olu=x=>Math.abs(x)<.045?0:(x-Math.sign(x)*.045)/.955;
// gerçek kumanda kolu: yuva, bilye, metal mil, tırtıklı başlık
export const cubukCiz=(c,x,y,fpv,tut,ad)=>{const n=c.canvas.width,m=n/2,R=n*.31;c.clearRect(0,0,n,n);c.save();c.translate(m,m);const G=(x0,y0,r0,x1,y1,r1,...s)=>{const g=c.createRadialGradient(x0,y0,r0,x1,y1,r1);s.forEach(([a,b])=>g.addColorStop(a,b));return g},L=(x0,y0,x1,y1,...s)=>{const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach(([a,b])=>g.addColorStop(a,b));return g},D=(X,Y,r,f)=>{c.beginPath();c.arc(X,Y,r,0,7);c.fillStyle=f;c.fill()};
 c.globalAlpha=tut?.5:.42;const px=x*R*.92,py=-y*R*.92;
 if(fpv){const k=n*.43;c.beginPath();c.roundRect(-k,-k,2*k,2*k,n*.055);c.fillStyle=L(-k,-k,k,k,[0,'#3d4247'],[.5,'#24282c'],[1,'#14171a']);c.fill();c.lineWidth=n*.006;c.strokeStyle='rgba(255,255,255,.22)';c.stroke();for(const [a,b] of[[-1,-1],[1,-1],[-1,1],[1,1]]){const X=a*k*.86,Y=b*k*.86;D(X,Y,n*.022,G(X-2,Y-3,0,X,Y,n*.022,[0,'#b9bec4'],[1,'#54595f']));c.strokeStyle='#1a1d20';c.lineWidth=n*.006;c.beginPath();c.moveTo(X-n*.012,Y-n*.012);c.lineTo(X+n*.012,Y+n*.012);c.stroke()}}
 D(0,0,n*.405,L(0,-n*.4,0,n*.4,[0,'#0d0f11'],[1,'#5a6066']));D(0,0,n*.385,G(0,-n*.06,n*.05,0,0,n*.385,[0,'#2b3035'],[.6,'#171a1d'],[1,'#07090a']));
 c.strokeStyle='rgba(255,255,255,.20)';c.lineWidth=n*.006;for(let i=0;i<4;i++){c.save();c.rotate(i*Math.PI/2);c.beginPath();c.moveTo(0,-n*.365);c.lineTo(0,-n*.33);c.stroke();c.restore()}
 c.globalAlpha=1;
 // körük
 for(let i=4;i>0;i--){const t=i/4,X=px*.34*(1-t*.6),Y=py*.34*(1-t*.6),r=n*(.09+.055*t);D(X,Y,r,G(X-r*.3,Y-r*.4,0,X,Y,r,[0,i%2?'#3a4046':'#2a2f34'],[1,'#0c0e10']))}
 // gölge ve mil
 c.save();c.filter='blur('+n*.018+'px)';D(px*.95+n*.03,py*.95+n*.055,n*.1,'rgba(0,0,0,.55)');c.restore();
 const a=Math.atan2(py,px),l=Math.hypot(px,py);if(l>2){c.save();c.rotate(a);c.beginPath();c.moveTo(l*.2,-n*.03);c.lineTo(l,-n*.05);c.lineTo(l,n*.05);c.lineTo(l*.2,n*.03);c.closePath();c.fillStyle=L(0,-n*.05,0,n*.05,[0,'#6f767d'],[.35,'#f3f6f8'],[.6,'#a8afb6'],[1,'#474d53']);c.fill();c.restore()}
 // başlık
 const r=n*(fpv?.088:.118),X=px*1.06,Y=py*1.06;D(X,Y,r*1.06,'#0a0b0c');D(X,Y,r,L(X-r,Y-r,X+r,Y+r,[0,'#eef1f3'],[.35,'#b4bac0'],[.7,'#757b82'],[1,'#c9ced3']));c.save();c.translate(X,Y);c.rotate(a*0);c.strokeStyle='rgba(20,24,28,.55)';c.lineWidth=n*.0065;const N=fpv?26:34;for(let i=0;i<N;i++){c.save();c.rotate(i/N*Math.PI*2);c.beginPath();c.moveTo(0,-r*.99);c.lineTo(0,-r*.8);c.stroke();c.restore()}c.restore();
 D(X,Y,r*.76,G(X-r*.25,Y-r*.35,0,X,Y,r*.8,[0,'#5b6168'],[.7,'#2f3439'],[1,'#1b1f23']));
 if(fpv){for(let i=0;i<4;i++){const b=i*Math.PI/2+.785;D(X+Math.cos(b)*r*.45,Y+Math.sin(b)*r*.45,r*.13,'#d7dce0')}}else{for(let i=0;i<3;i++){c.strokeStyle='rgba(255,255,255,.13)';c.lineWidth=n*.005;c.beginPath();c.arc(X,Y,r*(.22+i*.19),0,7);c.stroke()}}
 if(tut){c.strokeStyle='#ff6a1f';c.lineWidth=n*.012;c.beginPath();c.arc(X,Y,r*1.12,0,7);c.stroke()}
 c.restore()};
export class Kumanda{
 constructor(kok,ist){this.ist=ist;this.g={gaz:0,don:0,ileri:0,yan:0};this.sol=this.cubuk(kok.querySelector('#csol'),'sol');this.sag=this.cubuk(kok.querySelector('#csag'),'sag');this.gazYay=true;this.gazS=-1;this.t={};this.pad=null;this.esle=null;this.dg=[];
  try{this.har=JSON.parse(localStorage.getItem('ucus-kumanda')||'{}')}catch{this.har={}}
  const h=(e,d)=>{if(e.target.closest?.('input,select'))return;const k=e.code;if(/^(Arrow|Space|Key[WASDQE])/.test(k)&&document.body.classList.contains('ucuyor'))e.preventDefault();if(d&&!this.t[k]&&!e.repeat)ist.tus?.(k);this.t[k]=d};addEventListener('keydown',e=>h(e,true));addEventListener('keyup',e=>h(e,false));addEventListener('blur',()=>{this.t={}});
  addEventListener('gamepadconnected',e=>ist.pad?.(true,e.gamepad));addEventListener('gamepaddisconnected',e=>{this.pad=null;ist.pad?.(false,e.gamepad)})}
 cubuk(el,ad){const o={x:0,y:0,el,id:null};const cz=el.querySelector('canvas').getContext('2d'),ciz=()=>cubukCiz(cz,o.x,o.y,document.body.classList.contains('fpv'),o.id!==null,ad);o.ciz=ciz;const son=()=>el.offsetWidth*.31;const yer=e=>document.documentElement.classList.contains('cevir')?[e.clientY,-e.clientX]:[e.clientX,e.clientY];
  const bol=el.parentElement;bol.addEventListener('pointerdown',e=>{if(o.id!==null||e.target.closest('button'))return;o.id=e.pointerId;bol.setPointerCapture(e.pointerId);[o.sx,o.sy]=yer(e);o.bx=0;o.by=ad==='sol'&&!this.gazYay?o.y:0;ciz();e.preventDefault()});
  bol.addEventListener('pointermove',e=>{if(e.pointerId!==o.id)return;const R=son(),[X,Yy]=yer(e);let nx=o.bx+(X-o.sx)/R,ny=o.by-(Yy-o.sy)/R;const m=Math.hypot(nx,ny);if(!document.body.classList.contains('fpv')&&m>1){nx/=m;ny/=m}o.x=cl(nx);o.y=cl(ny);ciz()});
  const bir=e=>{if(e.pointerId!==o.id)return;o.id=null;const yb=ad==='sol'&&!this.gazYay?o.y:0,x0=o.x,y0=o.y,t0=performance.now();o.x=0;o.y=yb;const geri=()=>{if(o.id!==null)return;const t=(performance.now()-t0)/1000,k=Math.exp(-t*22)*Math.cos(t*38);cubukCiz(cz,x0*k,yb+(y0-yb)*k,document.body.classList.contains('fpv'),false,ad);t<.28?requestAnimationFrame(geri):ciz()};geri()};bol.addEventListener('pointerup',bir);bol.addEventListener('pointercancel',bir);bol.addEventListener('contextmenu',e=>e.preventDefault());return o}
 // yay: gaz çubuğu ortaya döner mi
 kur(yay){this.gazYay=yay;this.sol.x=0;this.sol.y=yay?0:-1;this.sag.x=this.sag.y=0;this.kg=yay?0:-1;this.sol.ciz();this.sag.ciz()}
 padOku(){const p=[...(navigator.getGamepads?.()||[])].find(x=>x&&x.connected&&x.axes.length>=3);if(!p){this.pad=null;return null}this.pad=p;let m=this.har[p.id];if(!m){const tx=/tx|radio|jumper|taranis|frsky|edge|elrs|betafpv|dji|joystick/i.test(p.id)&&p.mapping!=='standard';m=tx?{yan:[0,1],ileri:[1,1],gaz:[2,1],don:[3,1]}:{don:[0,1],gaz:[1,-1],yan:[2,1],ileri:[3,-1]};m.yayli=!tx}
  const o={};for(const k of['yan','ileri','gaz','don'])o[k]=cl((p.axes[m[k][0]]||0)*m[k][1]);o.yayli=m.yayli;const b=p.buttons.map(x=>x.pressed);b.forEach((x,i)=>{if(x&&!this.dg[i])this.ist.dugme?.(i)});this.dg=b;return o}
 oku(dt){const t=this.t,T=(a,b)=>(t[a]?1:0)-(t[b]?1:0),k=this.k||(this.k={don:0,yan:0,ileri:0});for(const [n,h] of[['don',T('KeyD','KeyA')],['yan',T('ArrowRight','ArrowLeft')],['ileri',T('ArrowUp','ArrowDown')]])k[n]+=cl(h*.85-k[n],-dt*5,dt*5);
  const w=T('KeyW','KeyS');if(this.gazYay)this.kg+=cl(w-this.kg,-dt*6,dt*6);else{this.kg=cl(this.kg+w*dt*1.3);if(w)this.sol.y=this.kg;else this.kg=this.sol.y;if(w)this.sol.ciz()}
  const p=this.padOku();let gaz=this.gazYay?cl(this.sol.y+this.kg):this.sol.y,don=this.sol.x+k.don,yan=this.sag.x+k.yan,il=this.sag.y+k.ileri;
  if(p&&this.sol.id===null&&this.sag.id===null){const h=Math.abs(p.yan)+Math.abs(p.ileri)+Math.abs(p.don)+Math.abs(p.gaz);if(h>.05||this.pk){this.pk=1;gaz=p.gaz;don=p.don;yan=p.yan;il=p.ileri;this.sol.x=don;this.sol.y=gaz;this.sag.x=yan;this.sag.y=il;this.sol.ciz();this.sag.ciz()}}
  const g=this.g;g.gazH=cl(gaz);g.don=olu(cl(don));g.yan=olu(cl(yan));g.ileri=olu(cl(il));return g}
 // kumanda tanıtma: dört hareketi sırayla sorar
 async tanit(sor){const p0=this.padOku()&&this.pad;if(!p0)return false;const har={},S=[['gaz','Sol çubuğu en yukarı itin ve bekleyin'],['don','Sol çubuğu en sağa itin ve bekleyin'],['ileri','Sağ çubuğu en ileri itin ve bekleyin'],['yan','Sağ çubuğu en sağa itin ve bekleyin']],bek=ms=>new Promise(r=>setTimeout(r,ms)),ax=()=>{const p=[...navigator.getGamepads()].find(x=>x&&x.id===p0.id);return p?[...p.axes]:null};
  sor('Çubukları ortada bırakın, gazı en aşağı çekin',0);await bek(2600);const b=ax();if(!b)return false;const kul=new Set;for(const [k,m] of S){sor(m,1);let n=0;for(;;){await bek(60);const a=ax();if(!a||this.iptal){this.iptal=0;return false}let e=-1,d=.55;a.forEach((x,i)=>{if(!kul.has(i)&&Math.abs(x-b[i])>d){d=Math.abs(x-b[i]);e=i}});n=e>=0?n+1:0;if(n>7){har[k]=[e,Math.sign(a[e]-b[e])];kul.add(e);break}}sor('Tamam, çubuğu bırakın',2);await bek(900)}
  har.yayli=Math.abs(b[har.gaz[0]])<.4;this.har[p0.id]=har;try{localStorage.setItem('ucus-kumanda',JSON.stringify(this.har))}catch{}return true}
}
