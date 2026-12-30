import sys,os,json;sys.path[:0]=['/tmp/py','/home/claude/sailom-content-hub/studio'];os.chdir('/tmp/py')
import warp as w,render,numpy as np,subprocess,clone_cpu as cc
R='/mnt/user-data/uploads/Downloads/SailomClip/cache/';S=R+'voice/';SR=48000;F=24
A=cc.ids(json.load(open('/tmp/t3/im-v5a.json'))['scenes'],R+'ref_93769870ef.wav');B=cc.ids(json.load(open('/tmp/t3/im-v5b.json'))['scenes'],R+'ref_249f474745.wav')
N=dict(a1=A[0],q2=A[1],r1=A[2],r2=A[3],a2=A[4],c5=A[5],a3=A[6],z1=A[7],q1=B[0])
O=dict(c1='20429f18e9f215ca:0',c2='52c3def6992da988:0',c3='6af1110c94953a4f:1',n2='c8aa9fa297ed49c9:2',n3='d4f2a872e59622fd:0',n4='01971171a836b7e1:2')
# tempo, pitch, pad ก่อน, pad หลัง, เสียงลำโพง
P=dict(a1=(1.0,-3.4,.55,.75,1),c1=(1.08,0,.3,.15,0),q1=(1.1,0,.12,.25,0),q2=(1.06,0,.12,.55,0),c2=(1.02,0,.15,.25,0),c3=(1.08,0,.1,.7,0),n2=(1.04,-3.2,.2,.45,0),r1=(1.06,-1.6,.35,.35,0),r2=(1.08,0,.1,1.25,0),n3=(1.03,3.6,.2,.5,0),a2=(1.05,-3.4,.3,.35,1),c5=(1.12,0,.08,.25,0),a3=(1.04,-3.4,.15,.6,1),n4=(1.05,0,.2,.45,0),z1=(1.05,0,.35,2.1,0))
if __name__=='__main__':
    if sys.argv[1:]==['ids']: print(json.dumps(N));raise SystemExit
    best=json.load(open(S+'best.json'));D={}
    for k,(sp,pt,p0,p1,mega) in P.items():
        h,r=O[k].split(':') if k in O else (N[k],best[N[k]][2])
        subprocess.run(['ffmpeg','-v','error','-y','-i',S+f'{h}.r{r}.wav','/tmp/g3/x.wav'],check=True);x=w.squeeze(w.trim(render.polish('/tmp/g3/x.wav',1.0).astype(float)),.35 if k in('a1','a2') else .14)
        af=f'rubberband=tempo={sp}:pitch={2**(pt/12):.4f}:formant={"shifted" if pt else "preserved"}'+(',highpass=f=380,lowpass=f=3600,acompressor=threshold=.08:ratio=6:makeup=2,aecho=.8:.55:70|140:.22|.10' if mega else '')
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',af,'-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,np.float32).astype(float)
        x=np.concatenate([np.zeros(int(p0*SR)),x/np.abs(x).max()*(.72 if mega else .5 if k=='z1' else .8),np.zeros(int(p1*SR))]);n=int(np.ceil(len(x)/SR*F));x=np.pad(x,(0,n*2000-len(x)));np.save(f'/tmp/g3/v_{k}.npy',x)
        e=np.sqrt((x.reshape(n,-1)**2).mean(1));e=np.convolve(e,[.25,.5,.25],'same');e=np.clip(e/np.percentile(e[e>.01],88),0,1);D[k]=[n,[round(float(v),2) if v>.12 else 0 for v in e],p0,len(x)/SR-p1];print(k,h,r,round(n/F,2))
    n=48;np.save('/tmp/g3/v_r3.npy',np.zeros(n*2000));D['r3']=[n,[0]*n,0,2]
    json.dump(D,open('/tmp/g3/dur.json','w'));print('รวม',sum(v[0] for v in D.values())/F)
