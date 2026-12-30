B=/home/claude/arac/bu/bin/basisu; N=$(python3 -c "import numpy as np;print(int(np.load('uv.npz')['SY'].max())+1)"); rm -rf kt; mkdir -p kt
python3 - <<'P'
import cv2,glob
for f in glob.glob('atlas*.png'):cv2.imwrite('kt/k'+f[5:],cv2.resize(cv2.imread(f),(2048,2048),interpolation=cv2.INTER_AREA))
P
for i in $(seq 0 $((N-1)));do for t in b k;do s=atlas$i.png; [ $t = k ] && s=kt/k$i.png; $B -ktx2 -basis -etc1s -q 170 -comp_level 1 -mipmap -srgb $s -output_file yayin/$t$i.ktx2 >/dev/null 2>kt/h.txt || $B -ktx2 -q 170 -comp_level 1 -mipmap $s -output_file yayin/$t$i.ktx2 >kt/h2.txt 2>&1; done;done; echo TAMAM
