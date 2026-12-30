import json, os, re, subprocess, sys, tempfile, traceback
from playwright.sync_api import sync_playwright, TimeoutError as WaitTimeout
D="/opt/frame-emulator/sets/6252f142c2cdcf16ac40ba271860b3d2b6915a690f399a8907fd96e5af5c7892"
os.environ.setdefault("NO_PROXY","127.0.0.1,localhost")
os.environ["WS_NO_BUFFER_UTIL"]=os.environ["WS_NO_UTF_8_VALIDATE"]="1"
def ac(*ek):
    s=subprocess.Popen(["/usr/local/bin/frame-emulator","serve","/home/claude/app4","--shell-dir",D+"/shell","--runtime-dir",D+"/runtime","--caps","db,user,downloads",*ek],stdout=subprocess.PIPE,stderr=open('/home/claude/app3/ek/serve.log','a'),text=True)
    l=s.stdout.readline()
    if not l: sys.exit('başlamadı: '+open('/home/claude/app3/ek/serve.log').read()[-1500:])
    return s,json.loads(l)
bare=lambda t:re.sub(r"\?[^\s:)]*","",t)
def sayfa(b,R,E,en=400,boy=860):
    g=b.contexts[0].new_page();g.set_viewport_size({'width':en,'height':boy})
    g.on('console',lambda m:m.type in('error','warning') and not m.text.startswith('Unrecognized Content') and E.append(bare(m.text)[:300]))
    g.on('pageerror',lambda e:E.append('HATA '+bare(str(e))[:500]))
    g.goto(R['shellUrl'])
    try:
        g.wait_for_function("()=>(window.__frameEmulator?.diag()?.marks??[]).some(m=>m.ev==='ready')",timeout=20000)
        g.wait_for_function("()=>!document.getElementById('loading')",timeout=2500)
    except WaitTimeout: print('hazır işareti yok')
    f=next((f for f in g.frames if f.url.startswith(R['contentOrigin']+'/_f/')),None)
    g.wait_for_timeout(700)
    return g,f
