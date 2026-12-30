import subprocess,os,io,time,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from yukle import kameralar
B='https://huggingface.co/datasets/Matt1up/abandoned-graffiti-mill-photogrammetry/resolve/main/mill/images/'
def f(n):
    o='foto/'+n[:-4]+'.jpg'
    if os.path.exists(o):return 1
    for k in range(12):
        r=subprocess.run(['curl','-sL','--max-time','120','-f',B+n],capture_output=True)
        if r.returncode==0 and r.stdout[:2]==b'\xff\xd8':
            try:
                i=Image.open(io.BytesIO(r.stdout));i.draft('RGB',(2048,1536));i=i.convert('RGB');assert i.size==(2048,1536),i.size;i.save(o+'.t','JPEG',quality=93);os.rename(o+'.t',o);return 1
            except Exception as e:print(n,e,flush=True)
        time.sleep(10+15*k)
    print('YOK',n,flush=True);return 0
L=[k[0] for k in kameralar()]
with ThreadPoolExecutor(6) as p:print(sum(p.map(f,L)),flush=True)
