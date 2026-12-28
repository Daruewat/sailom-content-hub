import sys;sys.path.insert(0,'/tmp/fm');
rw=sys.modules.get('rw') or sys.modules['__main__'];import numpy as np,parselmouth,itertools
w=rw.w;SR=w.SR;F=24
def raw(x,n):
    s=parselmouth.Sound(x,SR);m=s.to_mfcc(12,.03,.01).to_array()[1:];e=np.log(w.env(x)+1e-4);fo=s.to_formant_burg(.01,5,5500,.03)
    k=min(m.shape[1],len(e));T=np.arange(k)*.01+.015;f1=np.array([fo.get_value_at_time(1,t) for t in T]);f2=np.array([fo.get_value_at_time(2,t) for t in T]);pk=np.percentile(e,96);v=e[:k]>pk-3.2
    def nz(u): u=np.log(np.where(np.isfinite(u),u,np.nanmedian(u)));return np.clip((u-np.median(u[v]))/(u[v].std()+1e-6),-2.5,2.5)
    m=m[:,:k];m=(m-m[:,v].mean(1,keepdims=True))/(m[:,v].std(1,keepdims=True)+1e-6);e=np.clip((e[:k]-(pk-4.2))/4.2,0,1.1);A=np.vstack([m,nz(f1),nz(f2),e]);A=np.stack([np.convolve(q,np.ones(4)/4,'same') for q in A]);t=np.clip(((np.arange(n)+.5)/F*100-1.5).astype(int),0,k-1);return A[:,t].T
def ft(A,p): gate=np.clip(A[:,14:15]*1.6,0,1);return np.hstack([A[:,:12]*gate*p[0]*np.linspace(1.2,.4,12),A[:,12:13]*gate*p[1],A[:,13:14]*gate*p[2],A[:,14:15]*p[3]])
G=raw(w.G,480);lib=rw.lib;NL=rw.NL
sig=np.stack([rw.opn,np.linalg.norm(NL[:,291]-NL[:,61],axis=1),np.linalg.norm(NL[:,17]-NL[:,0],axis=1)],1)
LAM=[25,12]
def run(A,p,ex=None,sm=1.1,tr=30,base=None):
    a,b=rw.ctx(ft(A,p)),rw.ctx(ft(G,p))[lib];D=np.linalg.norm(a[:,None]-b[None],axis=2)
    if ex is not None: D=D+1e3*(np.abs(ex[:,None]-lib[None])<14)
    if base is not None: D=D+34*np.abs(rw.yaw[base][:,None]-rw.yaw[lib][None])
    on=np.clip(rw.opn[lib]/np.percentile(rw.opn[lib],92),0,1.2);wd=np.linalg.norm(NL[lib][:,291]-NL[lib][:,61],axis=1);wd=(wd-wd.mean())/wd.std();e=A[:,14];q=np.clip(1-e/.32,0,1);q=np.minimum(q,np.convolve(np.pad(q,1,'edge'),np.ones(3)/3,'valid')*1.5)
    D=D+LAM[0]*q[:,None]*on[None]+LAM[1]*np.clip((e-.45)/.3,0,1)[:,None]*np.clip(.42-on[None],0,1)
    if not hasattr(run,'S'): sh=NL[lib][:,rw.MOUTH].reshape(len(lib),-1);run.S=np.linalg.norm(sh[:,None]-sh[None],axis=2)
    T=run.S*tr+sm;ix={v:k for k,v in enumerate(lib)}
    for k,v in enumerate(lib):
        for d,c in((1,0),(2,.25),(0,1.3)):
            if v+d in ix: T[k,ix[v+d]]=c*sm
    C=D[0].copy();P=[]
    for t in range(1,len(a)): q=C[:,None]+T;b_=q.argmin(0);P.append(b_);C=q[b_,np.arange(len(lib))]+D[t]
    k=int(C.argmin());o=[k]
    for b_ in P[::-1]: k=int(b_[k]);o.append(k)
    return lib[np.array(o[::-1])]
# จูนที่ยืดให้ตรงกับปากจริง = เฉลย
J=np.load('/tmp/py/june.npy');JA=raw(J,480)
def ev(p,sm,tr):
    r=[];
    for A in(G,JA):
        o=np.zeros(480,int);cc=[]
        for a,b in((52,171),(270,303),(386,428)):
            f=np.arange(a,b);s=run(A[a:b],p,f,sm,tr);cc.append((sig[s],sig[f]))
        P=np.vstack([c[0] for c in cc]);Q=np.vstack([c[1] for c in cc]);cv=lambda u:np.convolve(u,[.25,.5,.25],'same');r.append([np.corrcoef(cv(P[:,j]),cv(Q[:,j]))[0,1] for j in range(3)])
    return np.array(r)
if sys.argv[-1]=='ev':
    for l in((25,0),(25,12),(25,25),(25,45)):
      for st in((1.5,40),(.8,20)): LAM[:]=l;e=ev((1.,3,3,5),*st);print(l,st,round(e.mean(),3),np.round(e,2).tolist())
