"""ปก: cover.py <mp4> <วินาที> <ออก ไม่มีนามสกุล> บรรทัด1 บรรทัด2 [สี่เหลี่ยมนอน: y กลาง]"""
import sys;sys.path[:0]=['/tmp/g3','/home/claude/sailom-content-hub/studio']
import cv2,numpy as np,fish,motion as M
from cover import tw
f,t,o,a,b=sys.argv[1:6];cy=float(sys.argv[6]) if len(sys.argv)>6 else .42
v=cv2.VideoCapture(f);v.set(cv2.CAP_PROP_POS_MSEC,float(t)*1000);F=v.read()[1]
def tx(s,x,y,z,c): return ''.join(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Kanit" font-weight="800" font-size="{z:.0f}" fill="{q}" {e}>{s}</text>' for q,e in(('#1a1010',f'stroke="#1a1010" stroke-width="{z*.24:.0f}" stroke-linejoin="round"'),(c,'')))
H,W=F.shape[:2];z=min(190,960/tw(a,1));y=min(150,960/tw(b,1));g=F.copy();M.put(g,fish.S_(tx(a,W/2,300,z,'#ffd94a')+tx(b,W/2,300+y*1.35,y,'#fff'),W,H),M.T(0,0,0,0));cv2.imwrite(o+' ปกแนวตั้ง.jpg',g,[1,92])
h=int(W*9/16);y0=int(max(0,min(H-h,H*cy-h/2)));L=cv2.resize(F[y0:y0+h],(1280,720));bg=cv2.GaussianBlur(cv2.resize(F[y0:y0+h],(1280,720)),(0,0),1);z=min(150,1180/tw(a,1));y=min(120,1180/tw(b,1));M.put(L,fish.S_(tx(a,640,150,z,'#ffd94a')+tx(b,640,680,y,'#fff'),1280,720),M.T(0,0,0,0));cv2.imwrite(o+' ปกแนวนอน.jpg',L,[1,92])
