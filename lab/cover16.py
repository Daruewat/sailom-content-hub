"""ปกช่องกฎข้อสุดท้าย: cover16.py <ภาพแนวนอน.jpg> <ออก ไม่มีนามสกุล> บรรทัด1 บรรทัด2 [x กลางของตัวเด่น 0-1]"""
import sys;sys.path[:0]=['/tmp/g3','/home/claude/sailom-content-hub/studio']
import cv2,fish,motion as M;from cover import tw;from mon import grade
f,o,a,b=sys.argv[1:5];cx=float(sys.argv[5]) if len(sys.argv)>5 else .5;g=grade(cv2.imread(f));h,w=g.shape[:2]
tx=lambda s,x,y,z,c:''.join(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Kanit" font-weight="800" font-size="{z:.0f}" fill="{q}" {e}>{s}</text>' for q,e in(('#07121a',f'stroke="#07121a" stroke-width="{z*.22:.0f}" stroke-linejoin="round"'),(c,'')))
L=cv2.resize(g,(1280,720),interpolation=3);M.put(L,fish.S_(tx(a,640,140,min(128,1180/tw(a,1)),'#ffcf6b')+tx(b,640,675,min(104,1180/tw(b,1)),'#fff6e0'),1280,720),M.T(0,0,0,0));cv2.imwrite(o+' ปกแนวนอน.jpg',L,[1,92])
c=int(h*9/16);x=int(max(0,min(w-c,w*cx-c/2)));V=cv2.resize(g[:,x:x+c],(1080,1920),interpolation=3);M.put(V,fish.S_(tx(a,540,300,min(170,980/tw(a,1)),'#ffcf6b')+tx(b,540,1560,min(140,980/tw(b,1)),'#fff6e0'),1080,1920),M.T(0,0,0,0));cv2.imwrite(o+' ปกแนวตั้ง.jpg',V,[1,90])
