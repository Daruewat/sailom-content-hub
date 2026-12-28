import sys;sys.path.insert(0,'/tmp/py');import os;os.chdir('/tmp/py')
import warp as w,numpy as np,cv2,json,parselmouth,subprocess
from scipy.interpolate import LinearNDInterpolator
from scipy.spatial import Delaunay
SR=w.SR;F=24;W0,H0=720,1280
LM=json.load(open('/tmp/fm/lm.json'));OK=np.array([x is not None for x in LM]);L=np.array([x if x else [[0,0,0]]*478 for x in LM],float)[:,:468,:2]*[W0,H0]
# ลดสั่นของจุดทีละนิด เฉพาะช่วงที่ต่อเนื่อง
S_=L.copy()
for i in range(1,479):
    if OK[i-1:i+2].all() and np.abs(L[i+1]-L[i-1]).max()<30: S_[i]=.25*L[i-1]+.5*L[i]+.25*L[i+1]
L=S_
fr=[cv2.imread(f'/tmp/fm/package/f/{i+1:04d}.jpg') for i in range(480)]
RIG=[1,4,5,6,8,9,10,33,263,133,362,151,168,195,197,46,276,107,336,127,356,234,454,2,98,327]      # จุดที่ไม่ขยับตามปาก
UP,LO=13,14
def sim(a,b):                                       # แปลง a ไปทับ b (หมุน ย่อ เลื่อน)
    ma,mb=a.mean(0),b.mean(0);A,B=a-ma,b-mb;U,S,V=np.linalg.svd(A.T@B);R=(U@V).T;s=S.sum()/(A**2).sum();return lambda p:(p-ma)@R.T*s+mb
ref=L[330][RIG];ref=(ref-ref.mean(0));sc=np.linalg.norm(ref);NL=np.array([sim(L[i][RIG],ref/sc)(L[i]) if OK[i] else np.zeros((468,2)) for i in range(480)])   # หน้าปกติทุกเฟรม
MOUTH=[61,146,91,181,84,17,314,405,321,375,291,185,40,39,37,0,267,269,270,409,78,95,88,178,87,14,317,402,318,324,308,191,80,81,82,13,312,311,310,415]
JAW=[152,148,176,149,150,136,172,377,400,378,379,365,397,18,200,199,175,83,313,201,421,194,418,204,424,211,431,32,262,140,369,208,428,171,396,170,395]
opn=np.linalg.norm(NL[:,LO]-NL[:,UP],axis=1);yaw=(NL[:,1,0]-NL[:,234,0])/(NL[:,454,0]-NL[:,234,0]+1e-9)
def feat(x,n):                                      # เสียงต่อเฟรม ปรับให้เทียบกันได้ข้ามคน
    s=parselmouth.Sound(x,SR);m=s.to_mfcc(12,.03,.01).to_array()[1:];e=np.log(w.env(x)+1e-4);k=min(m.shape[1],len(e));m,e=m[:,:k],e[:k];v=e>np.percentile(e,96)-3.6
    m=(m-m[:,v].mean(1,keepdims=True))/(m[:,v].std(1,keepdims=True)+1e-6);e=np.clip((e-(np.percentile(e,96)-4.2))/4.2,0,1.1);t=np.clip(((np.arange(n)+.5)/F*100-1.5).astype(int),0,k-1)
    ms=np.stack([np.convolve(q,np.ones(4)/4,'same') for q in m]);es=np.convolve(e,np.ones(4)/4,'same');A=(ms*np.clip(es*1.6,0,1))[:,t].T;return np.hstack([A*np.array([1.2,1.2,1.1,1,.9,.8,.7,.6,.5,.5,.4,.4]),es[t][:,None]*6.5]),es[t]
g,ge=feat(w.G,480)
lib=np.array([i for i in range(480) if OK[i] and (52<=i<=228 or 262<=i<=476)])
def ctx(f,r=2): p=np.pad(f,((r,r),(0,0)),'edge');return np.hstack([p[j:j+len(f)]*k for j,k in zip(range(2*r+1),(.4,.7,1,.7,.4))])
def pick(x,base):
    n=len(base);a,ae=feat(x,n);A,Bk=ctx(a),ctx(g)[lib];D=np.linalg.norm(A[:,None]-Bk[None],axis=2)+34*np.abs(yaw[base][:,None]-yaw[lib][None])
    sh=NL[lib][:,MOUTH].reshape(len(lib),-1);T=np.linalg.norm(sh[:,None]-sh[None],axis=2)*30+1.1;idx={v:k for k,v in enumerate(lib)}
    for k,v in enumerate(lib):
        for d,c in((1,0),(2,.25),(0,.45)):
            if v+d in idx: T[k,idx[v+d]]=c
    C=D[0].copy();P=[]
    for t in range(1,n): q=C[:,None]+T;b=q.argmin(0);P.append(b);C=q[b,np.arange(len(lib))]+D[t]
    k=int(C.argmin());o=[k]
    for b in P[::-1]: k=int(b[k]);o.append(k)
    o=lib[np.array(o[::-1])];return o,ae
gx,gy=np.meshgrid(np.arange(0,W0,6),np.arange(0,H0,6));BD=np.array([(x,y) for x in np.linspace(0,W0-1,7) for y in np.linspace(0,H0-1,11) if x in(0,W0-1) or y in(0,H0-1)])
def ring(l): c=l[RIG].mean(0);r=np.linalg.norm(l[454]-l[234]);a=np.linspace(0,2*np.pi,28,endpoint=False);return np.stack([c[0]+np.cos(a)*r*.92,c[1]+r*.12+np.sin(a)*r*1.12],1)
def field(dst,src,fixed):                           # แผนที่ remap: จุดปลายทาง -> ต้นทาง
    p=np.vstack([dst,fixed,BD]);d=np.vstack([src-dst,np.zeros((len(fixed)+len(BD),2))]);f=LinearNDInterpolator(Delaunay(p),d,0)(gx,gy).astype(np.float32);f=cv2.GaussianBlur(f,(0,0),1.1);return cv2.resize(f,(W0,H0),interpolation=cv2.INTER_LINEAR)
XX,YY=np.meshgrid(np.arange(W0,dtype=np.float32),np.arange(H0,dtype=np.float32))
def remap(im,f): return cv2.remap(im,XX+f[...,0],YY+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
WT=np.zeros(468)                                     # น้ำหนัก: ปาก/คางตามปากใหม่ ส่วนบนตามฐาน
c0=NL[330];mc=c0[MOUTH].mean(0)
for i in range(468):
    p=c0[i];d=np.array([(p[0]-mc[0])/.20,(p[1]-mc[1])/(.17 if p[1]<mc[1] else .30)]);WT[i]=np.clip(1.55-np.linalg.norm(d)*1.05,0,1) if p[1]>c0[2][1]-.005 or np.linalg.norm(d)<.9 else 0
WT[JAW]=np.maximum(WT[JAW],.85);WT[MOUTH]=1
def render(x,base,frames=None):
    import cv as V;n=len(base);A_=V.raw(x,n);sel=V.run(A_,(1.,3,3,5),None,.8,20,base);ae=A_[:,14];SH=NL[sel].copy();q=SH.copy();q[1:-1]=.25*SH[:-2]+.5*SH[1:-1]+.25*SH[2:];SH=q;out=[]
    for t in(range(n) if frames is None else frames):
        b=base[t];lb=L[b];inv=sim(NL[b][RIG],lb[RIG]);tg=lb*(1-WT[:,None])+inv(SH[t])*WT[:,None];rg=ring(lb)
        A=remap(fr[b],field(tg,lb,rg)).astype(np.float32);acc=0;tw=0
        us={}                                         # ผสมภาพปากข้างเคียงตรงรอยต่อ กันกระตุก
        for d,k in((-1,.25),(0,.5),(1,.25)):
            j=min(n-1,max(0,t+d));us[sel[j]]=us.get(sel[j],0)+k
        if max(us)-min(us)<=3: us={sel[t]:1.}
        for s,k in us.items(): acc=acc+k*remap(fr[s],field(tg,L[s],ring(tg))).astype(np.float32)
        hull=cv2.convexHull(np.vstack([tg[MOUTH],tg[[18,200,83,313,201,421,164,167,393,92,322,57,287,43,273,106,335]]]).astype(np.float32)).astype(np.int32)
        m=np.zeros((H0,W0),np.uint8);cv2.fillConvexPoly(m,hull,255);sz=np.linalg.norm(tg[454]-tg[234]);m=cv2.GaussianBlur(cv2.erode(m,None,iterations=int(sz*.012)),(0,0),sz*.028).astype(np.float32)/255
        e=((m>.05)&(m<.6));dc=np.median((A-acc)[e],axis=0) if e.sum()>50 else 0
        lo=cv2.GaussianBlur(A-acc,(0,0),sz*.09);acc=acc+.6*np.clip(lo,-22,22)+.4*dc;f=A*(1-m[...,None])+acc*m[...,None];out.append(np.clip(f,0,255).astype(np.uint8))
    return out,sel,ae,np.linalg.norm(SH[:,LO]-SH[:,UP],axis=1)
if __name__=='__main__':
    exec(open('/tmp/py/m2.py').read().split('def line')[1].join(['def line','']).split('l3,l5')[0]) if 0 else None
    def ln(i,mx,sp):
        x=w.squeeze(w.trim(w.pol(i)),mx);return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'rubberband=tempo={sp}:formant=preserved','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,np.float32).astype(float)
    l6,l7=ln(6,.2,1.1),ln(7,.2,1.06);z=lambda s:np.zeros(int(s*SR));X=[np.concatenate([z(.12),l6,z(.15)]),np.concatenate([z(.08),l7,z(.55)])];B=[]
    n0,n1=[int(len(x)/SR*F) for x in X];print('frames',n0,n1)
    B=[np.arange(100,100+n0),np.arange(476-n1,476)]
    np.savez('/tmp/fm/aud.npz',a=X[0],b=X[1])
    if len(sys.argv)>1:
        I=[]
        for x,b in zip(X,B):
            fs=list(range(4,len(b),9))[:9];o,sel,ae,op=render(x,b,fs);print(sel[::4],'corr',np.corrcoef(op,ae)[0,1]);I.append(np.hstack([cv2.resize(cv2.resize(f,None,fx=1,fy=1)[250:1010,60:660],(180,228)) for f in o]))
        cv2.imwrite('/tmp/fm/s.jpg',np.vstack(I),[1,93]);cv2.imwrite('/tmp/fm/big.jpg',o[3][200:1050])
    else:
        for k,(x,b) in enumerate(zip(X,B)):
            o,sel,ae,op=render(x,b);[cv2.imwrite(f'/tmp/fm/o{k}_{i:04d}.png',f) for i,f in enumerate(o)];print(k,len(o),'corr',np.corrcoef(op,ae)[0,1])
