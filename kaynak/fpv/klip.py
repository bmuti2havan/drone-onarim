import sys,subprocess,os,json
sys.path.insert(0,'/home/claude/app3/data');import fpv
V='/mnt/user-data/uploads/1000386425.mp4';O='/home/claude/fpv/cik/';os.makedirs(O,exist_ok=True)
C,OD,SV={},{},{}
for k,L in fpv.CL.items():
    t=0;C[k]=[];f=[];inp=[]
    for i,(s,d,h,y,od) in enumerate(L):
        u=d/h;C[k].append([round(t,2),y])
        if od:OD.setdefault(k,{})[str(i)]=[*od,round(t+u*.5,2)]
        inp+=['-ss',str(s),'-t',str(d),'-i',V];f.append(f'[{i}:v]setpts=(PTS-STARTPTS)/{h},fps=25,trim=duration={u:.3f},setpts=PTS-STARTPTS[a{i}]');t+=round(u*25)/25
    SV[k]=[fpv.YT,[int(s[0]) for s in L]]
    if len(sys.argv)>1 and k not in sys.argv[1:]:continue
    fc=';'.join(f)+';'+''.join(f'[a{i}]' for i in range(len(L)))+f'concat=n={len(L)}:v=1,hqdn3d=1.2:1:3:3,unsharp=5:5:0.55:5:5:0,pad=1280:872:0:0,format=yuv420p[o]'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[o]','-an','-c:v','libx264','-crf','22','-g','25','-movflags','+faststart',O+f'v-{k}.mp4'],check=True,stderr=subprocess.DEVNULL)
    m=max(range(len(L)),key=lambda i:0 if L[i][4] is None else 1)
    q=dict(zh01=0,zh02=2,zh03=1,zm05=0,zm06=0,zm07=2,zm08=1,zm09=0,zt01=3,zl08=3,zl05=1,zl01=0,zl09=2).get(k,min(1,len(L)-1));tt=C[k][q][0]+(1.6 if k in('zm05','zl01','zh02') else .9)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{tt}','-i',O+f'v-{k}.mp4','-frames:v','1','-vf','crop=1280:720:0:0,scale=960:540','-quality','82',O+f'p-{k}.webp'],check=True)
    print(k,round(t,1),os.path.getsize(O+f'v-{k}.mp4')//1000,flush=True)
json.dump(dict(C=C,OD=OD,SV=SV),open('/home/claude/fpv/klip.json','w'),ensure_ascii=False)
