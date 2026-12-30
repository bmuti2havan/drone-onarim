import sys
sys.path.insert(0,'/home/claude/app3/data');import fpv,fpv6
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1290,'height':900});E=[]
    g.on('pageerror',lambda e:E.append(str(e)))
    def r(route):
        x=route.fetch();route.fulfill(response=x,body=x.text().replace('\nacilis();','\nwindow.__c=cizimi;window.D=D;window.icerik=icerik;acilis();'))
    g.route('**/index.html',r);g.goto('http://localhost:8140/index.html');g.wait_for_timeout(800)
    AA={k:a for k,a in {**fpv.A,**fpv6.A}.items() if any(k in o['a'] for o in fpv6.J.values()) and k not in fpv6.CL}
    g.evaluate("D.m='fpv6';icerik()")
    L=[(k,i,len(a['y'])) for k,a in AA.items() if k not in fpv.CL for i in range(len(a['y']))]
    g.evaluate("L=>{document.body.innerHTML='<div class=\"mat\" style=\"display:grid;grid-template-columns:repeat(5,250px);gap:6px;padding:6px\">'+L.map(([k,i])=>'<div style=\"aspect-ratio:16/9;position:relative;overflow:hidden\"><b style=\"position:absolute;z-index:9;font-size:11px;background:#fff;color:#000\">'+k+' '+i+'</b>'+__c(k,i,'fpv6')+'</div>').join('')+'</div>'}",L)
    g.wait_for_timeout(900);g.screenshot(path='/tmp/ciz6.png',full_page=True);print(len(L),E);b.close()
