import base64,json,subprocess,time,numpy as np
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8199','-d','/home/claude/sim/ham'],stderr=subprocess.DEVNULL)
time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader']);g=b.new_page();g.on('pageerror',lambda e:print('HATA',e));g.goto('http://localhost:8199/agac.html');g.wait_for_function('window.BITTI',timeout=90000);S=g.evaluate('SON');b.close()
finally:s.terminate()
buf=b'';M=[]
for a in S:
    e={'ad':a['ad']}
    for k in('dal','yap'):
        o=a[k];P=np.frombuffer(base64.b64decode(o['p']),'<f4').reshape(-1,3);N=np.frombuffer(base64.b64decode(o['n']),'<f4').reshape(-1,3);U=np.frombuffer(base64.b64decode(o['u']),'<f4').reshape(-1,2);I=np.frombuffer(base64.b64decode(o['i']),'<u4')
        if k=='dal':bo=P[:,1].max()
        sc=float(np.abs(P).max());us=float(max(1,np.abs(U).max()))
        if len(P)>65535:print('çok büyük')
        def ekle(x):
            global buf
            while len(buf)%4:buf+=b'\0'
            r=len(buf);buf+=x.tobytes();return r
        nn=np.zeros((len(N),4),'i1');nn[:,:3]=np.round(np.nan_to_num(N)*127)
        pp=np.zeros((len(P),4),'<i2');pp[:,:3]=np.round(P/sc*32767)
        e[k]=dict(p=ekle(pp),n=ekle(nn),u=ekle(np.round(U/us*32767).astype('<i2')),i=ekle(I.astype('<u2')),v=len(P),t=len(I),s=sc,us=us)
    print(a['ad'],'dal',e['dal']['t']//3,'yaprak',e['yap']['t']//3,'boy',round(float(e['yap']['s']),1),a['opt']['bark'].get('type'),a['opt']['leaf'].get('type'),a['opt']['leaf'].get('tint'))
    M.append(e)
open('cikti/agac.bin','wb').write(buf);json.dump(M,open('cikti/agac.json','w'));print(len(buf)//1024,'KB')
