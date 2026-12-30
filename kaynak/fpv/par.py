# parça fotoğrafları: durgun kareleri birleştirip netleştir, sonra arka planı ayır
import sys,subprocess,glob,os,shutil,json
sys.path.insert(0,'/home/claude/app3')
import cv2,numpy as np
import sr_cok
V='/mnt/user-data/uploads/1000386425.mp4'
# ad: (saniye, süre, kare/sn, kutu, kat)
P={
'drone':(1557,8,4,(60,0,1010,720),2),
'acik':(1416,1.2,15,(250,0,1280,720),2),
'escli':(1323,4,6,(0,0,1280,720),2),
'govde':(20.5,5,4,(320,0,975,720),2),
'motor':(1557,8,4,(845,65,1000,190),5),
'kamera':(20.5,5,4,(370,255,470,365),7),
'vtx':(20.5,5,4,(335,370,455,495),7),
'anten':(20.5,5,4,(290,225,370,495),5),
'pigtail':(20.5,5,4,(205,255,300,485),5),
'alici':(20.5,5,4,(120,40,320,610),3),
'kond':(20.5,5,4,(790,40,905,140),7),
'yigin':(20.5,5,4,(770,250,980,455),5),
'koruyucu':(20.5,5,4,(120,70,225,180),6),
'kapak':(20.5,5,4,(385,610,880,720),3),
'fc':(493,3.5,6,(410,150,870,620),3),
'esc':(1107,2.5,6,(480,40,1130,580),2),
'eski':(638,3,6,(0,110,840,590),2),
'xt':(1557,8,4,(215,215,400,430),5),
'uclar':(20.5,5,4,(990,60,1060,320),5),
'pense':(20.5,5,4,(1085,130,1280,700),2),
}
sec=sys.argv[1:] or list(P)
for a in sec:
    s,d,f,k,z=P[a];D=f'par/_{a}';shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
    subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(d),'-i',V,'-vf',f'fps={f}',D+'/%03d.png'])
    print(a,end=' ');sr_cok.KES=.7
    try:sr_cok.sr(sorted(glob.glob(D+'/*.png'))[:30],k,z,f'sr/{a}.png')
    except Exception as e:print('HATA',e)
    shutil.rmtree(D)
