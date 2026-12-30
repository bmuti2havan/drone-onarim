from e1 import *
import e1
def ac2(src,caps):
    s=subprocess.Popen(["/usr/local/bin/frame-emulator","serve",src,"--shell-dir",D+"/shell","--runtime-dir",D+"/runtime",*(["--caps",caps] if caps else [])],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
    return s,json.loads(s.stdout.readline())
for caps in ('sample,db,user,downloads','sample','user','db',''):
    s,R=ac2('/tmp/bos',caps)
    try:
        with sync_playwright() as p:
            b=p.chromium.connect_over_cdp(R['cdp']);E=[]
            g,f=sayfa(b,R,E,390,650);g.wait_for_timeout(800)
            print(caps,json.dumps(g.evaluate("()=>window.__frameEmulator.diag().events")))
            if not caps:
                n=len(b.contexts[0].pages)
                f.click('#l');g.wait_for_timeout(1500);g.screenshot(path='ek/e90.png');print('sayfa sayısı',n,len(b.contexts[0].pages),[x.url[:80] for x in b.contexts[0].pages]);print(E[-3:])
    finally:
        s.terminate();s.wait(10)
