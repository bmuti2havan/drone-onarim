// Motor ve rüzgâr sesi: her pervanenin kanat geçiş sesi ayrı üretilir
export class Ses{
 constructor(){this.acik=true}
 ac(){if(this.c){this.c.resume();return}try{const c=this.c=new (window.AudioContext||window.webkitAudioContext);const g=this.g=c.createGain();g.gain.value=0;const co=c.createDynamicsCompressor();g.connect(co).connect(c.destination);
  const lp=this.lp=c.createBiquadFilter();lp.type='lowpass';lp.frequency.value=2200;lp.Q.value=.4;lp.connect(g);
  const n=8,re=new Float32Array(n),im=new Float32Array(n);[0,1,.55,.4,.22,.16,.1,.07].forEach((x,i)=>im[i]=x);const w=c.createPeriodicWave(re,im);
  this.o=[0,1,2,3].map(()=>{const o=c.createOscillator(),k=c.createGain();o.setPeriodicWave(w);k.gain.value=.09;o.connect(k).connect(lp);o.start();return o});
  const b=c.createBuffer(1,c.sampleRate*2,c.sampleRate),d=b.getChannelData(0);let s=0;for(let i=0;i<d.length;i++){s=s*.6+(Math.random()*2-1)*.4;d[i]=s}const f=c.createBufferSource();f.buffer=b;f.loop=true;f.start();
  this.hf=c.createBiquadFilter();this.hf.type='bandpass';this.hf.Q.value=.6;this.hg=c.createGain();this.hg.gain.value=0;f.connect(this.hf).connect(this.hg).connect(g);this.rf=c.createBiquadFilter();this.rf.type='lowpass';this.rf.frequency.value=420;this.rg=c.createGain();this.rg.gain.value=0;f.connect(this.rf).connect(this.rg).connect(g);this.b=b}catch{}}
 guncel(u,hav){if(!this.c)return;const t=this.c.currentTime,s=(p,v,k=.03)=>p.setTargetAtTime(v,t,k),F=u.c.tip==='fpv';s(this.g.gain,this.acik&&hav?(F?.5:.32):0,.08);const m=u.m;
  u.mot.forEach((x,i)=>{const f=F?60+x*(u.c.h===6?1420:1250):u.c.ses[0]*(x/.6)*(1+[.0,.013,-.011,.006][i]);s(this.o[i].frequency,Math.max(20,f),.018)});
  s(this.lp.frequency,F?700+m*5200:900+m*900);s(this.hf.frequency,F?900+m*3200:1100);s(this.hg.gain,m*m*(F?1.5:.55));const v=u.v.length();s(this.rg.gain,Math.min(1.6,v*v*.0022));}
 carp(g=1){if(!this.c||!this.acik)return;const c=this.c,f=c.createBufferSource(),q=c.createGain(),l=c.createBiquadFilter();f.buffer=this.b;f.playbackRate.value=.6+Math.random()*.4;l.type='lowpass';l.frequency.value=1600;q.gain.setValueAtTime(1.6*g,c.currentTime);q.gain.exponentialRampToValueAtTime(.001,c.currentTime+.38);f.connect(l).connect(q).connect(c.destination);f.start();f.stop(c.currentTime+.4)}
 bip(f=880,n=1,s=.09){if(!this.c||!this.acik)return;const c=this.c;for(let i=0;i<n;i++){const o=c.createOscillator(),q=c.createGain(),t=c.currentTime+i*s*1.7;o.type='triangle';o.frequency.value=Array.isArray(f)?f[i%f.length]:f;q.gain.setValueAtTime(0,t);q.gain.linearRampToValueAtTime(.22,t+.01);q.gain.exponentialRampToValueAtTime(.001,t+s);o.connect(q).connect(c.destination);o.start(t);o.stop(t+s+.02)}}
}
