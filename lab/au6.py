"""เสียงชุดนุ่ม: ไม่ดัดเสียง ไม่เร่ง ไม่ตัดลมหายใจ ตัดแค่หัวท้าย -> v6_*.npy dur6.json และไฟล์ฟัง"""
import sys,os,json,subprocess;sys.path[:0]=['/tmp/g3','/tmp/py','/home/claude/sailom-content-hub/studio'];os.chdir('/tmp/py')
import numpy as np,warp as w,clone_cpu as c,sfx,render
R='/mnt/user-data/uploads/Downloads/SailomClip/cache/';SR=48000;F=24;v=json.load(open('/tmp/g3/v6.json'));B=json.load(open(R+'voice/best.json'));ID={}
for q,r in(('a','ref_93769870ef'),('b','ref_249f474745')): ID.update(zip(v['k'+q],c.ids(v[q]['scenes'],R+r+'.wav')))
O=['a1','c1','q1','q2','c2','c3','n2','r1','r2','r3','n3','a2','c5','a3','n4','z1']
PAD=dict(a1=(.55,.75),c1=(.3,.2),q1=(.15,.3),q2=(.2,.6),c2=(.2,.35),c3=(.15,.7),n2=(.25,.5),r1=(.35,.4),r2=(.15,1.25),n3=(.25,.55),a2=(.3,.4),c5=(.1,.3),a3=(.2,.6),n4=(.2,.5),z1=(.35,2.1))
def ff(x,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',af,'-f','f32le','-ac','1','-ar',str(SR),'-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,np.float32).astype(float)
D={};au=[]
for k in O:
    if k=='r3': n=48;y=np.zeros(n*2000);D[k]=[n,[0]*n,0,2]
    else:
        f=R+f'voice/{ID[k]}.r{B[ID[k]][2]}.wav';x=w.trim(w.rd(f),.012,.05);n_=int(.012*SR);x[:n_]*=np.linspace(0,1,n_);x[-n_:]*=np.linspace(1,0,n_)
        e=w.env(x);q=np.where(e<e.max()*.03)[0];gap=max((len(g) for g in np.split(q,np.where(np.diff(q)>1)[0]+1)),default=0)/100
        af='highpass=f=70,equalizer=f=260:t=q:w=1:g=-1,acompressor=threshold=.18:ratio=1.8:attack=18:release=220'
        af+=',highpass=f=200,lowpass=f=6500,aecho=.92:.45:90:.09' if k in('a1','a2') else ',aecho=.96:.35:19|37:.05|.03'
        x=ff(x,af);a=np.sqrt((x[np.abs(x)>.02]**2).mean());x*=(.085 if k=='z1' else .12)/a;p0,p1=PAD[k];y=np.concatenate([np.zeros(int(p0*SR)),x,np.zeros(int(p1*SR))]);n=int(np.ceil(len(y)/2000));y=np.pad(y,(0,n*2000-len(y)))
        e=np.sqrt((y.reshape(n,-1)**2).mean(1));e=np.convolve(e,[.25,.5,.25],'same');e=np.clip(e/np.percentile(e[e>.01],88),0,1);D[k]=[n,[round(float(z),2) if z>.12 else 0 for z in e],p0,len(y)/SR-p1];print(k,'พูด %.2f'%(len(x)/SR),'เงียบยาวสุด %.2f'%gap,'รวม %.2f'%(n/F))
    np.save(f'/tmp/g3/v6_{k}.npy',y);au.append(y)
json.dump(D,open('/tmp/g3/dur6.json','w'));vo=np.concatenate(au);vo+=ff(np.random.default_rng(1).normal(0,1,len(vo)),'highpass=f=120,lowpass=f=1800')[:len(vo)]*.0009;print('รวม',len(vo)/SR)
vo=render.loud(vo.astype(np.float32));vo.astype('<f4').tofile('/tmp/g3/v6.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','/tmp/g3/v6.f32','-b:a','192k',sys.argv[1]],check=True)
