import sys,os,json;sys.path.insert(0,'/tmp/py');os.chdir('/tmp/py')
import warp as w,render,numpy as np,subprocess
S='/mnt/user-data/uploads/Downloads/SailomClip/cache/voice/';SR=48000
PT={'n1':-1.6,'n2':-3.2,'n3':3.6}
def g(i,k=0,mx=.22,sp=1.,pt=0):
    r=subprocess.run(['ffmpeg','-v','error','-y','-i',S+f'{i}.r{k}.wav','/tmp/t3/x.wav']);x=render.polish('/tmp/t3/x.wav',1.0).astype(float);x=w.squeeze(w.trim(x),mx)
    if sp!=1 or pt: x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'rubberband=tempo={sp}:pitch={2**(pt/12):.4f}:formant={"shifted" if pt else "preserved"}','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,np.float32).astype(float)
    return x
L=dict(c1=('20429f18e9f215ca',0,.12,1.08,.35,.15),c4=('afaab29dc62a1a2e',0,.12,1.06,.10,.35),s1=('294e2447c787b336',0,.30,1.,.5,.35),s2=('b3639d92cafedd34',0,.35,1.,.35,1.0),h1=('9c66de51986bf525',0,.2,1.,.25,.25),h2=('e9374d517727ad26',0,.25,1.,.55,.35))
for a in sys.argv[1:]:
    k,h,r,sp,p0,p1=a.split(':');L[k]=(h,int(r),.12,float(sp),float(p0),float(p1))
D={}
for k,(h,r,mx,sp,p0,p1) in L.items():
    if not os.path.exists(S+f'{h}.r{r}.wav'): continue
    x=g(h,r,mx,sp,PT.get(k,0));x=np.concatenate([np.zeros(int(p0*SR)),x/np.abs(x).max()*.8,np.zeros(int(p1*SR))]);n=round(len(x)/SR*12);x=np.pad(x,(0,max(0,n*4000-len(x))))[:n*4000];np.save(f'/tmp/t3/v_{k}.npy',x);e=np.sqrt((x.reshape(n,-1)**2).mean(1));e=np.clip(e/np.percentile(e,92),0,1);D[k]=[n,[round(float(v),2) if v>.12 else 0 for v in e]];print(k,round(n/12,2),r)
D['h3']=[42,[0]*42]
json.dump(D,open('/tmp/t3/dur.json','w'))
