import sys,subprocess,time,io,json
from playwright.sync_api import sync_playwright
from PIL import Image
G=json.loads(sys.argv[1]);cik=sys.argv[2];w,h=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (900,506)
subprocess.run('cp -u cikti/* ham/ && npx esbuild ham/dene.src.js --bundle --format=esm --outfile=ham/dene.js --log-level=warning',shell=True,cwd='/home/claude/sim',check=True)
s=subprocess.Popen(['python3','-m','http.server','8199','-d','/home/claude/sim/ham'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.7)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader']);g=b.new_page(viewport={'width':w,'height':h});g.set_default_timeout(240000);g.on('pageerror',lambda e:print('HATA',str(e)[:600]));g.on('console',lambda m:m.type in('error','warning') and print('K',m.text[:700]))
    t=time.time();g.goto('http://localhost:8199/dene.html');g.wait_for_function('window.HAZIR',timeout=200000);print('yük',round(time.time()-t,1));I=[]
    for a in G:t=time.time();print(g.evaluate('a=>{const r=bak(...a);window.Z=1;return r}',a),round(time.time()-t,1));I.append(Image.open(io.BytesIO(g.screenshot(timeout=200000))).convert('RGB'))
    k=2;W=Image.new('RGB',(w*k,-(-len(I)//k)*h))
    for i,a in enumerate(I):W.paste(a,(i%k*w,i//k*h))
    W.save(cik,quality=90);b.close()
finally:s.terminate()
