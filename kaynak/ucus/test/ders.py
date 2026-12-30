import sys
from playwright.sync_api import sync_playwright
import hashlib,os,subprocess
os.makedirs('/tmp/hk',exist_ok=True)
def yol(r):
    u=r.request.url;f='/tmp/hk/'+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(f):(subprocess.run(['curl','-s','--retry','3','-o',f+str(os.getpid()),u]),os.replace(f+str(os.getpid()),f))
    r.fulfill(body=open(f,'rb').read(),headers={'access-control-allow-origin':'*','content-type':'application/json' if u.endswith('json') else 'application/octet-stream'})
OTO='''window.OTO=(m,ders,mod)=>{const s=__s;localStorage.clear();s.EY.dr(m);s.sec(ders);if(mod)s.EY.yar(mod);s.EY.basla();const R0=s.R.render;s.R.render=()=>{};const S=s.S,k=s.kum,f=m.startsWith('fpv');let t=0,eI=[0,0],h=[],son=-1;
 if(f){k.g.gazH=-1;s.EY.arm()}const cl=(x,a,b)=>Math.max(a,Math.min(b,x));let takla=0;
 for(;t<330&&!S.bitti;t+=1/30){const u=S.u;if(u.kirik){h.push('KAZA '+JSON.stringify(S.kazaO)+' adım '+S.ad+' yer '+u.p.toArray().map(x=>x.toFixed(1)));break}
  if(S.ad!==son){son=S.ad;h.push(S.ad+'@'+t.toFixed(0))}
  let hd=S.h?S.h.clone():null;const a=S.a||{};if(a.kp){const q=u.p.clone().sub(a.kp.p),y=q.dot(a.kp.n),yn=q.addScaledVector(a.kp.n,-y).length();if(yn>1&&y>-7||yn>Math.max(.8,-y*.1))hd.addScaledVector(a.kp.n,-8);else hd.addScaledVector(a.kp.n,2)}const yon=u.yon();let ry=0,g=0,il=0,ya=0;const zem=u.yuk||0;
  if(!f){if(a.s?.includes('Kalk”'))s.EY.kalk();if(a.s?.includes('On metre'))g=1;if(a.s?.includes('Otuz metreye')){g=zem<34&&u.p.y-u.ev.y<34?1:0;il=u.p.y-u.ev.y>30?.7:0}if(a.s?.includes('Üç metreye'))g=-.6;if(a.s?.includes('aşağıda tutun'))g=-1;if(a.s?.includes('“Eve dön”'))s.EY.eve();if(a.s?.includes('“Isı”')&&!S.isi)s.EY.isi();
   const don=(x,z)=>{const e=Math.atan2(-(x-u.p.x),-(z-u.p.z))-yon;ry=-cl(Math.atan2(Math.sin(e),Math.cos(e))*1.5,-1,1)};if(a.s?.includes('Arkanıza'))don(-90,-4);if(a.s?.includes('Değirmeni ekranın'))don(0,-4);if(a.s?.includes('kendinize'))don(-56,-4);
   if(a.ara){const b=s.D.KAYIP.findIndex((q,i)=>!S.bul.has(i)),q=s.D.KAYIP[b];S.gimH=-1.55;hd=q.clone();hd.y=u.ev.y+27}}
  if(hd){const dx=hd.x-u.p.x,dz=hd.z-u.p.z,dy=hd.y-u.p.y,c=Math.cos(yon),n=Math.sin(yon),d=Math.hypot(dx,dz)||1;const dar=S.hr<1.5;if(dar&&Math.abs(dy)>.5&&d>1.5&&0)0;const hz=Math.min(dar?1.4:f?4:6,d*(f?1.1:.9)+(dar?.4:0));const vx=dx/d*hz-(f?u.v.x:0),vz=dz/d*hz-(f?u.v.z:0);const K=f?.17:.12;ya=cl((vx*c-vz*n)*K,-1,1);il=cl(-(vx*n+vz*c)*K,-1,1);g=cl(dy*(f?.8:.5),-1,1);if(f&&u.yerde)g=.6;
   if(a.kp){const e=Math.atan2(-a.kp.n.x,-a.kp.n.z)}}
  else if(f){const y=zem;if(a.s?.includes('İki metreye'))g=.5;else if(a.s?.includes('kaymadan'))g=cl((2.5-y)*.6,-1,1);else if(a.s?.includes('ve inin'))g=-.35;else if(a.s?.includes('geri çekin')){const c=Math.cos(yon),n=Math.sin(yon);il=cl((u.v.x*n+u.v.z*c)*.2,-1,1);ya=cl(-(u.v.x*c-u.v.z*n)*.2,-1,1)}
   if(mod==='ACRO'){const q=u.q.clone().invert(),up=u.p.clone().set(0,1,0).applyQuaternion(q);if(a.takla){const w=a.takla===1;g=.2;ya=w?1:0;il=w?0:1;if(u.v.y<-1&&up.y>.9&&Math.abs(S.don)<1)g=1}else{ya=cl(up.x*1.2,-1,1)*.6;il=cl(-up.z*1.2,-1,1)*.6;const hed=son===0?23:zem;g=cl((Math.sqrt((1+cl((hed-zem)*.25-u.v.y*.25,-.8,2))/u.c.itki)-.06)/.94,0,1)*2-1;if(up.y<.2){g=-.8;il=0;ya=1}}}}
  if(f&&mod&&mod!=='KOLAY'&&mod!=='ACRO')0;k.sol.y=g;k.sol.x=ry;k.sag.x=ya;k.sag.y=il;s.tik(1/30)}
 s.R.render=R0;const r=(S.bitti?'BİTTİ ':'KALDI adım '+S.ad+' ')+S.sure.toFixed(1)+' sn, çarpma '+S.carpma+' | '+h.join(' ');s.EY.menu();return r}'''
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader']);g=b.new_context(viewport={'width':500,'height':300}).new_page();g.set_default_timeout(400000);g.route('**/kartta.hel.fi/**',yol);g.on('pageerror',lambda e:print('HATA',str(e)[:500]))
    g.add_init_script("window.requestAnimationFrame=(f=>c=>window.DURDU&&window.__s&&c===__s.kare?0:f(c))(window.requestAnimationFrame.bind(window))")
    g.goto('http://localhost:8140/ucus/'+(sys.argv[2] if len(sys.argv)>2 else ''));g.wait_for_function('window.__s');g.evaluate('window.DURDU=1;0');g.evaluate(OTO+';0')
    for m,L in(('mini','kalk yon burun pencere salon tur eve'),('mavic','pencere tur'),('neo','yon pencere salon'),('fpv','kalk ileri kiris pencere salon'),('fpv6','takla:ACRO'),('Hmini','kalk tur-katedral eve'),('Hfpv','kalk tur-katedral')):
        if len(sys.argv)>1 and m not in sys.argv[1].split():continue
        m=m.replace('H','')
        for d in L.split():
            d,_,mo=d.partition(':');print(m,d,g.evaluate('([a,b,c])=>OTO(a,b,c)',[m,d,mo or('KOLAY' if m[0]=='f' else None)]))
    b.close()
