"""ละลายคนให้หายไปในหมอก: ภาพมีคน + ภาพเปล่า + หมอกบังด้านหน้า"""
import cv2,numpy as np
S='/mnt/user-data/uploads/Downloads/SailomClip/gpu3d/out/';
def rd(p):
    v=cv2.VideoCapture(p);o=[]
    while 1:
        k,f=v.read()
        if not k: return o
        o.append(f)
A,B=rd(S+'kot-lr1c/f07.mp4'),rd(S+'kot-lr1c/f07b.mp4');n=min(len(A),len(B));h,w=A[0].shape[:2];print(len(A),len(B))
r=np.random.default_rng(3);N=sum(cv2.resize(r.random((a,b)).astype(np.float32),(w*2,h),interpolation=cv2.INTER_CUBIC)*g for a,b,g in((3,7,.5),(6,15,.3),(12,30,.2)))
Y=np.arange(h)[:,None]/h;band=np.clip((Y-.30)/.22,0,1)*np.clip((1.0-Y)/.25,0,1)
# บังเฉพาะหลังป้ายและโคม: ใช้ความต่างของคนเป็นแกน
v=cv2.VideoWriter('/tmp/f07.avi',cv2.VideoWriter_fourcc(*'MJPG'),12,(w,h));v.set(cv2.VIDEOWRITER_PROP_QUALITY,98);O=[]
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
X=np.arange(w)[None]/w;side=np.exp(-((X-.47)/.20)**2)
for i in range(n):
    k=i/(n-1);q=sm((k-.42)/.42);o=int(i*4);f=np.clip((N[:,o:o+w]-.28)*2.2,0,1)*band*side*sm((k-.12)/.45)*(1-.55*sm((k-.80)/.2))*.72
    m=A[i]*(1-q)+B[i]*q;m=m*(1-f[...,None])+np.array([150,138,112.])*f[...,None];m=m.clip(0,255).astype(np.uint8);v.write(m);O.append(m)
v.release();import subprocess;subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/f07.avi','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',S+'kot-lr1/f07.mp4'],check=True)
cv2.imwrite('/tmp/c.jpg',np.vstack([np.hstack([cv2.resize(O[int(a*(n-1))],(800,450)) for a in z]) for z in((.1,.35),(.55,.68),(.8,1))]))
