import subprocess,time,json,sys,os,io,urllib.request,shutil,hashlib
from playwright.sync_api import sync_playwright
from PIL import Image
env={k:v for k,v in os.environ.items() if k not in('JAVA_TOOL_OPTIONS','_JAVA_OPTIONS')}
def site():
    p=subprocess.Popen(['python3','/home/claude/app3/sunucu.py','/tmp/site','8155'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1);return p
class U:
    def __init__(s):s.p=subprocess.Popen(['java','-cp','out/c:out/t','Dene','as/s','/tmp/tel','http://127.0.0.1:8155/','47900'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=env);s.a=s.p.stdout.readline().strip()
    def k(s,x):s.p.stdin.write(x+'\n');s.p.stdin.flush();return s.p.stdout.readline().strip()
    def kapat(s):s.p.kill();s.p.wait()
def al(a,h={}):
    try:
        r=urllib.request.urlopen(urllib.request.Request(a,headers=h),timeout=40);return r.status,dict(r.headers),r.read()
    except urllib.error.HTTPError as e:return e.code,{},b''
S=site();u=U();print('adres',u.a)
R='/home/claude/drone-onarim/'
for y,h in(('index.html',{}),('v-s01.mp4',{'Range':'bytes=1000-1999'}),('ses-01.mp3',{'Range':'bytes=500-'}),('v-s01.mp4',{'Range':'bytes=-100'}),('v-s01.mp4',{'Range':'bytes=999999999-'}),('yok.txt',{}),('../anahtar',{}),('index.html',{'Host':'kotu.com'})):
    k,b,v=al(u.a+y,h);d=open(R+y,'rb').read() if os.path.exists(R+y) and k<300 else b'';r=h.get('Range','')
    es=d if not r else d[1000:2000] if '1999' in r else d[500:] if '500' in r else d[-100:];print(y,h,k,b.get('Content-Range'),'AYNI' if k<300 and es==v else '')
print('indir',u.k('indir h1'),u.k('indir v1'),u.k('indir dm'));t=time.time()
while True:
    d=json.loads(u.k('durum'));g=d['g']
    if not any(x['is'] for x in g.values()):break
    time.sleep(.5)
print('süre',round(time.time()-t,1),{k:(x['tam'],x.get('hata')) for k,x in g.items()},'artık',[f for f in os.listdir('/tmp/tel/d') if '.' in f])
# internet kesik
S.kill();S.wait();u.kapat();u=U();print('--- internet yok');print({k:x['tam'] for k,x in json.loads(u.k('durum'))['g'].items()})
print('inmemiş video',al(u.a+'v-xs01.mp4')[0]);I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':412,'height':880},has_touch=True,is_mobile=True);
    c.add_init_script("window.__q=[];window.Cihaz={durum:()=>%s,indir:g=>__q.push('indir '+g),durdur(){},sil(){},olculu:()=>false,yenidenBasla(){},tam:a=>__q.push('tam '+a),yan:a=>__q.push('yan '+a),uyanik:a=>__q.push('uyanik '+a),kaydet:(a,t,v)=>__q.push('kaydet '+a+' '+t+' '+v.length)};window.requestAnimationFrame=(f=>c=>window.DURDU&&window.__s&&c===__s.kare?0:f(c))(window.requestAnimationFrame.bind(window))"%json.dumps(u.k('durum')))
    g=c.new_page();g.set_default_timeout(200000);K=[];g.on('response',lambda r:K.append((r.status,r.url)) if r.status>=400 else 0);g.on('requestfailed',lambda r:K.append(('X',r.url)));g.on('pageerror',lambda e:print('HATA',str(e)[:300]))
    F=lambda:I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    g.goto(u.a);g.wait_for_timeout(2500);F();g.click('.kr-uyg');g.wait_for_timeout(1500);F()
    print('video',g.evaluate("""async()=>{const v=document.createElement('video');v.muted=true;v.src='v-s01.mp4';document.body.append(v);await v.play();const d=v.duration;v.currentTime=d*.7;await new Promise(r=>v.onseeked=r);const o=[d,v.currentTime,v.videoWidth];v.remove();return o}"""))
    g.evaluate("(()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['selam']));a.download='yedek.json';a.click()})()");g.wait_for_timeout(500);print('kaydet',g.evaluate('__q'))
    for y in('d=mini','d=mini&y=katedral'):
        g.goto(u.a+'ucus/?'+y);g.wait_for_function('window.__s');g.evaluate("window.DURDU=1;0");g.evaluate("__s.EY.basla()");g.wait_for_timeout(800);print(y,g.evaluate('__q'));g.evaluate("__s.tik(1/60)");F();print('geri',g.evaluate('geriTus()'),g.evaluate('__s.S.mod'),g.evaluate('__q.slice(-3)'),'ikinci',g.evaluate('geriTus()'))
    print('hatalı istek',K[:6],len(K));b.close()
W=Image.new('RGB',(412*len(I),880))
for i,a in enumerate(I):W.paste(a,(412*i,0))
W.save('/tmp/uy.jpg')
# güncelleme
print('--- güncelleme');h=open('/tmp/site/index.html','rb').read()+b'<!--yeni-->';open('/tmp/site/index.html','wb').write(h);L=open('/tmp/site/dosyalar.txt').read().split('\n');n=int(L[0].split()[1])
def yaz(oz):open('/tmp/site/dosyalar.txt','w').write('\n'.join([f'surum {n+1} - #surum']+[f'{oz} {len(h)} c index.html' if x.endswith(' index.html') and x.split(' ',3)[3]=='index.html' else x for x in L[1:]]))
yaz('0'*20);S=site();print('bozuk',u.k('guncelle')[:120],al(u.a)[2].endswith(b'<!--yeni-->'));yaz(hashlib.sha256(h).hexdigest()[:20]);print('sağlam',u.k('guncelle'));print('hemen',al(u.a)[2].endswith(b'yeni-->'));u.kapat();u=U();print('yeniden açınca',al(u.a)[2].endswith(b'yeni-->'),json.loads(u.k('durum'))['surum'])
a0=len(os.listdir('/tmp/tel/d'));u.k('sil h1');print('silindi',a0,len(os.listdir('/tmp/tel/d')));u.k('indir h2');time.sleep(.3);S.kill();S.wait();time.sleep(16);print('kesinti',json.loads(u.k('durum'))['g']['h2']);u.kapat()
