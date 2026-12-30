"""เสียงชุดนุ่ม: ไม่ดัดเสียง ไม่เร่ง ไม่ตัดลมหายใจ ตัดแค่หัวท้าย -> v6_*.npy dur6.json และไฟล์ฟัง"""
import sys,os,json,subprocess;sys.path[:0]=['/tmp/g3','/tmp/py','/home/claude/sailom-content-hub/studio'];os.chdir('/tmp/py')
import numpy as np,warp as w,clone_cpu as c,sfx,render
R='/mnt/user-data/uploads/Downloads/SailomClip/cache/';SR=48000;F=24;C=json.load(open(f'/tmp/g3/{sys.argv[2]}.json'));v=json.load(open(C['voice']));T=sys.argv[2];B=json.load(open(R+'voice/best.json'));ID={}
for q,r in(('a','ref_93769870ef'),('b','ref_249f474745')): ID.update(zip(v['k'+q],c.ids(v[q]['scenes'],R+r+'.wav')))
ID.update(C.get('ids',{}))
O=C['order'];PAD=C['pad']
def ff(x,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',af,'-f','f32le','-ac','1','-ar',str(SR),'-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,np.float32).astype(float)
D={};au=[]
for k in O:
    if k in C.get('mute',{}): n=C['mute'][k];y=np.zeros(n*2000);D[k]=[n,[0]*n,0,n/F]
    else:
        f=R+f'voice/{ID[k]}.r{B[ID[k]][2]}.wav';x=w.trim(w.rd(f),.012,.05);n_=int(.012*SR);x[:n_]*=np.linspace(0,1,n_);x[-n_:]*=np.linspace(1,0,n_)
        e=w.env(x);q=np.where(e<e.max()*.03)[0];gap=max((len(g) for g in np.split(q,np.where(np.diff(q)>1)[0]+1)),default=0)/100
        af='highpass=f=70,equalizer=f=260:t=q:w=1:g=-1,acompressor=threshold=.18:ratio=1.8:attack=18:release=220'
        af+=',highpass=f=200,lowpass=f=6500,aecho=.92:.45:90:.09' if k in C['mega'] else ',aecho=.96:.35:19|37:.05|.03'
        x=ff(x,af);a=np.sqrt((x[np.abs(x)>.02]**2).mean());x*=C.get('vol',{}).get(k,.12)/a;p0,p1=PAD[k];y=np.concatenate([np.zeros(int(p0*SR)),x,np.zeros(int(p1*SR))]);n=int(np.ceil(len(y)/2000));y=np.pad(y,(0,n*2000-len(y)))
        e=np.sqrt((y.reshape(n,-1)**2).mean(1));e=np.convolve(e,[.25,.5,.25],'same');e=np.clip(e/np.percentile(e[e>.01],88),0,1);D[k]=[n,[round(float(z),2) if z>.12 else 0 for z in e],p0,len(y)/SR-p1];print(k,'พูด %.2f'%(len(x)/SR),'เงียบยาวสุด %.2f'%gap,'รวม %.2f'%(n/F))
    np.save(f'/tmp/g3/{T}_{k}.npy',y);au.append(y)
json.dump(D,open(f'/tmp/g3/{T}_dur.json','w'));vo=np.concatenate(au);vo+=ff(np.random.default_rng(1).normal(0,1,len(vo)),'highpass=f=120,lowpass=f=1800')[:len(vo)]*.0009;print('รวม',len(vo)/SR)
vo=render.loud(vo.astype(np.float32));vo.astype('<f4').tofile('/tmp/g3/v6.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','/tmp/g3/v6.f32','-b:a','192k',sys.argv[1]],check=True)
