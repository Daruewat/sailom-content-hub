import sys;sys.path[:0]=['/tmp/g3','/home/claude/sailom-content-hub/studio']
import cv2,numpy as np,fish,motion as M
from mon import grade
from cover import tw
A='/home/claude/sailom-content-hub/assets/';O='/mnt/user-data/outputs/'
a=grade(cv2.imread('/tmp/g3/av.jpg'));b=grade(cv2.imread('/tmp/g3/bn.jpg'));H,W=b.shape[:2]
def tx(t,x,y,z,f): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Kanit" font-weight="800" font-size="{z}" fill="#1a1010" stroke="#1a1010" stroke-width="{z*.2:.0f}" stroke-linejoin="round">{t}</text><text x="{x}" y="{y}" text-anchor="middle" font-family="Kanit" font-weight="800" font-size="{z}" fill="{f}">{t}</text>'
z=int(425/tw('ร้านป้าแจ๋ว',1));z2=int(410/tw('มีแต่หมาที่จ่ายสด',1));X=W//2-773+232
s=fish.S_(tx('ร้านป้าแจ๋ว',X,H//2-20,z,'#ffd94a')+tx('ทั้งซอยเซ็นไว้ก่อน',X,H//2+70,z2,'#fff')+tx('มีแต่หมาที่จ่ายสด',X,H//2+70+int(z2*1.5),z2,'#fff'),W,H);c=b.copy();M.put(c,s,M.T(0,0,0,0))
cv2.imwrite(O+'รูปโปรไฟล์ ร้านป้าแจ๋ว.jpg',a,[1,94]);cv2.imwrite(O+'แบนเนอร์ YouTube ร้านป้าแจ๋ว.jpg',c,[1,92])
h=int(W*624/1640);f=cv2.resize(c[(H-h)//2:(H-h)//2+h],(1640,624),interpolation=cv2.INTER_AREA);cv2.imwrite(O+'ปกเพจ Facebook ร้านป้าแจ๋ว.jpg',f,[1,94])
cv2.imwrite(A+'ch-pj.jpg',cv2.resize(a,(240,240),interpolation=cv2.INTER_AREA),[1,86]);r=cv2.imread(A+'ch-fish-b.jpg').shape;print(r,cv2.imread(A+'ch-fish.jpg').shape)
hh=int(W*r[0]/r[1]);y0=max(0,(H-hh)//2);cv2.imwrite(A+'ch-pj-b.jpg',cv2.resize(c[y0:y0+hh],(r[1],r[0]),interpolation=cv2.INTER_AREA),[1,84])
p=cv2.resize(c,(1280,720));cv2.rectangle(p,(253,254),(1027,466),(0,0,255),1);cv2.imwrite('/tmp/g3/m.jpg',np.vstack([p,cv2.resize(f,(1280,487))]))
