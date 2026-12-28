import sys;sys.path.insert(0,'/home/claude/sailom-content-hub/studio')
import numpy as np,parselmouth,subprocess
from parselmouth.praat import call
import render
SR=48000
def rd(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-']),np.float32).astype(float)
G=rd('t.wav')
def env(x,h=480): n=len(x)//h;return np.sqrt((x[:n*h].reshape(-1,h)**2).mean(1)+1e-12)
def trim(x,th=.03,pad=.02):
    e=env(x);k=np.where(e>e.max()*th)[0];return x[max(0,int(k[0]*480-pad*SR)):int((k[-1]+1)*480+pad*SR)]
def squeeze(x,mx=.14):                      # หดช่วงเงียบยาว
    e=env(x);q=e<e.max()*.07;o=[];c=0
    for i,z in enumerate(q):
        c=c+1 if z else 0
        if c<=mx*100: o.append(x[i*480:(i+1)*480])
    return np.concatenate(o)
def mf(x):
    m=parselmouth.Sound(x,SR).to_mfcc(number_of_coefficients=12,window_length=.025,time_step=.01).to_array();e=np.log(env(x)+1e-4)
    c=m[1:];c=(c-c.mean(1,keepdims=True))/(c.std(1,keepdims=True)+1e-6);n=min(c.shape[1],len(e));e=(e-e.mean())/e.std();return np.vstack([c[:,:n],3.2*e[None,:n]]).T
def dtw(a,b):                               # a=จูน b=ปาก -> เวลาใน a สำหรับทุก b
    n,m=len(a),len(b);D=np.linalg.norm(a[:,None]-b[None],axis=2);C=np.full((n+1,m+1),1e9);C[0,0]=0;B=np.zeros((n+1,m+1),int);w=max(18,abs(n-m)*.5+n*.17)
    for i in range(1,n+1):
        for j in range(1,m+1):
            if abs(i-j*n/m)>w: continue
            q=(C[i-1,j-1],C[i-1,j]+.6,C[i,j-1]+.6);k=int(np.argmin(q));C[i,j]=q[k]+D[i-1,j-1];B[i,j]=k
    i,j=n,m;P=[]
    while i and j: P.append((i-1,j-1));k=B[i,j];i-=k!=2;j-=k!=1
    return P[::-1]
def fit(x,tg,lo=.55,hi=1.8,use=True):
    a,b=mf(x),mf(tg);P=dtw(a,b) if use else [(0,0),(len(a)-1,len(b)-1)];J=np.array(P,float);st=14
    bs=np.arange(0,len(b),st,float);bs=np.append(bs[:-1] if len(b)-bs[-1]<st*.6 else bs,len(b));as_=np.array([np.mean(J[np.abs(J[:,1]-t)<=1.5,0]) if use and np.any(np.abs(J[:,1]-t)<=1.5) else t*len(a)/len(b) for t in bs]);as_[0],as_[-1]=0,len(a)
    for k in range(1,len(as_)): as_[k]=max(as_[k],as_[k-1]+.5)
    # จำกัดการยืดหดไม่ให้เสียงเพี้ยน
    lin=bs*len(a)/len(b)
    for mix in np.linspace(0,1,21):
        q=as_*(1-mix)+lin*mix;r=np.diff(bs)/np.diff(q);base=len(b)/len(a)
        if r.min()>=lo*base and r.max()<=hi*base: break
    s=parselmouth.Sound(x,SR);M=call(s,'To Manipulation',.01,120,500);T=call('Create DurationTier','d',0,s.duration)
    for k in range(len(r)):
        t0,t1=q[k]*.01,min(s.duration,q[k+1]*.01);e=min(.004,(t1-t0)/4);call(T,'Add point',t0+e,r[k]);call(T,'Add point',t1-e,r[k])
    call([M,T],'Replace duration tier');y=call(M,'Get resynthesis (overlap-add)').values[0].copy();n=len(tg)
    y=np.pad(y,(0,max(0,n-len(y))))[:n];f=int(.012*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    c=lambda u:np.corrcoef(np.convolve(env(u),np.ones(5)/5,'same'),np.convolve(env(tg),np.ones(5)/5,'same'))[0,1]
    return y,mix,(r.min(),r.max()),c(y)
def pol(i):
    p=render.polish(f'v/{i}.wav',1.0).astype(float);return p
seg={0:(2.17,4.89),1:(5.22,7.10),2:(11.25,12.59),3:(12.78,15.64),4:(16.09,17.82),5:(18.11,19.98)}
def build():
    o=np.zeros(int(20.2*SR))
    for i,(a,b) in seg.items():
        x=trim(pol(i));x=squeeze(x,.22 if i==3 else .14);tg=G[int(a*SR):int(b*SR)];y,mix,r,c=fit(x,tg,use=i!=3);print(i,'%.2f->%.2f mix %.2f ratio %.2f-%.2f corr %.2f'%(len(x)/SR,b-a,mix,*r,c));o[int(a*SR):int(a*SR)+len(y)]+=y
    return o
if __name__=='__main__': np.save('june.npy',build())
