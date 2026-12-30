// Dokunmatik çubuklar, klavye ve USB / Bluetooth kumanda
const cl=(x,a=-1,b=1)=>x<a?a:x>b?b:x,olu=x=>Math.abs(x)<.045?0:(x-Math.sign(x)*.045)/.955;
export class Kumanda{
 constructor(kok,ist){this.ist=ist;this.g={gaz:0,don:0,ileri:0,yan:0};this.sol=this.cubuk(kok.querySelector('#csol'),'sol');this.sag=this.cubuk(kok.querySelector('#csag'),'sag');this.gazYay=true;this.gazS=-1;this.t={};this.pad=null;this.esle=null;this.dg=[];
  try{this.har=JSON.parse(localStorage.getItem('ucus-kumanda')||'{}')}catch{this.har={}}
  const h=(e,d)=>{if(e.target.closest?.('input,select'))return;const k=e.code;if(/^(Arrow|Space|Key[WASDQE])/.test(k)&&document.body.classList.contains('ucuyor'))e.preventDefault();if(d&&!this.t[k]&&!e.repeat)ist.tus?.(k);this.t[k]=d};addEventListener('keydown',e=>h(e,true));addEventListener('keyup',e=>h(e,false));addEventListener('blur',()=>{this.t={}});
  addEventListener('gamepadconnected',e=>ist.pad?.(true,e.gamepad));addEventListener('gamepaddisconnected',e=>{this.pad=null;ist.pad?.(false,e.gamepad)})}
 cubuk(el,ad){const o={x:0,y:0,el,top:el.querySelector('i'),id:null};const ciz=()=>o.top.style.transform=`translate(${o.x*50}cqw,${-o.y*50}cqw)`;o.ciz=ciz;const son=()=>{const r=el.getBoundingClientRect();return r.width*.37};
  const bol=el.parentElement;bol.addEventListener('pointerdown',e=>{if(o.id!==null||e.target.closest('button'))return;o.id=e.pointerId;bol.setPointerCapture(e.pointerId);o.sx=e.clientX;o.sy=e.clientY;o.bx=0;o.by=ad==='sol'&&!this.gazYay?o.y:0;el.classList.add('tut');e.preventDefault()});
  bol.addEventListener('pointermove',e=>{if(e.pointerId!==o.id)return;const R=son();o.x=cl(o.bx+(e.clientX-o.sx)/R);o.y=cl(o.by-(e.clientY-o.sy)/R);ciz()});
  const bir=e=>{if(e.pointerId!==o.id)return;o.id=null;o.x=0;if(!(ad==='sol'&&!this.gazYay))o.y=0;el.classList.remove('tut');ciz()};bol.addEventListener('pointerup',bir);bol.addEventListener('pointercancel',bir);bol.addEventListener('contextmenu',e=>e.preventDefault());return o}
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
