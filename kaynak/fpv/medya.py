import sys,subprocess; sys.path.insert(0,'/home/claude/fpv'); import metin
V='/mnt/user-data/uploads/1000386425.mp4';O='/home/claude/drone-onarim/fpv/'
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
for k,_,_,t,(x0,y0,x1,y1) in metin.PARCA:
    ff('-ss',str(t),'-i',V,'-frames:v','1','-vf',f'crop={x1-x0}:{y1-y0}:{x0}:{y0},scale=640:-2:flags=lanczos,unsharp=5:5:0.6','-quality','86',O+f'p-{k}.webp')
for i,(k,_,a,b,_,_) in enumerate(metin.ADIM):
    d=b-a; hiz=max(1,min(8,d/24))
    ff('-ss',str(a),'-t',str(d),'-i',V,'-an','-vf',f'setpts=PTS/{hiz:.3f},fps=24,scale=960:-2:flags=lanczos,unsharp=5:5:0.4','-c:v','libx264','-preset','medium','-crf','28','-pix_fmt','yuv420p','-movflags','+faststart',O+f'v-{i+1:02}.mp4')
    ff('-ss',str(a+d*0.5),'-i',V,'-frames:v','1','-vf','scale=960:-2','-quality','80',O+f'k-{i+1:02}.webp')
    print(i+1,round(hiz,1),flush=True)
