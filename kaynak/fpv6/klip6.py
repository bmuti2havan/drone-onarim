import sys,subprocess,os,json
sys.path.insert(0,'/home/claude/app3/data');import fpv6
V='/mnt/user-data/uploads/1000386623.mp4';O='/home/claude/v2/cik/'
KS=[0]+[float(x) for x in open('/home/claude/v2/kesik.txt')]+[1463]
def pencere(s,d):  # sahne kesmesine denk gelmeyen en uzun dilim
    a,b=s-.25,s+d+.25;en=(0,s,d)
    for x,y in zip(KS,KS[1:]):
        l,r=max(a,x+.1),min(b,y-.12)
        if r-l>en[0]:en=(r-l,l,min(r-l,d))
    return round(en[1],2),round(en[2],2)
C,OD={},{};PQ=dict(wh01=0,wh02=3,wg02=2,wl05=3,wl07=1,wt01=1,wk03=2,wk05=4,wk08=2,wb05=2,wb03=1,wb04=1,wg05=2,wg06=2,wl01=1,wk07=2,wb07=1,wb01=1,wb02=1)
for k,L in fpv6.CL.items():
    t=0;C[k]=[];f=[];inp=[]
    for i,(s0,d0,h,y,od) in enumerate(L):
        s0=s0+(1.7 if s0>252 else 0);s,d=pencere(s0,d0);u=max(1.6,d/h) if d/h<1.6 else d/h
        h2=d/u;n=round(u*25);C[k].append([round(t,2),y])
        if d<d0*.7:print('kisa',k,i,s0,d0,'->',s,d)
        if od:OD.setdefault(k,{})[str(i)]=[*od,45,round(t+u*.5,2)] if False else [*od,round(t+u*.5,2)]
        inp+=['-ss',str(s),'-t',str(d),'-i',V];f.append(f'[{i}:v]setpts=(PTS-STARTPTS)/{h2:.4f},fps=25,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={n},setpts=PTS-STARTPTS[a{i}]');t+=n/25
    if len(sys.argv)>1 and k not in sys.argv[1:]:continue
    fc=';'.join(f)+';'+''.join(f'[a{i}]' for i in range(len(L)))+f'concat=n={len(L)}:v=1,unsharp=5:5:0.35:5:5:0,pad=1280:872:0:0,format=yuv420p[o]'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[o]','-an','-c:v','libx264','-crf','26','-g','25','-movflags','+faststart',O+f'v-{k}.mp4'],check=True)
    q=PQ.get(k,min(1,len(L)-1));e=C[k][q+1][0] if q+1<len(L) else t;tt=(C[k][q][0]+e)/2
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{tt}','-i',O+f'v-{k}.mp4','-frames:v','1','-vf','crop=1280:720:0:0,scale=960:540','-quality','82',O+f'p-{k}.webp'],check=True)
json.dump(dict(C=C,OD=OD,SV={}),open('/home/claude/v2/klip.json','w'),ensure_ascii=False);print('bitti',sum(os.path.getsize(O+x) for x in os.listdir(O))/1e6)
