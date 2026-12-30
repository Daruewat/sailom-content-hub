"""เสียงใหม่แบบแต่งน้อย: ใช้ไฟล์ดิบ ไม่เร่งย่านแหลม ปรับเสียงรอบเดียว ต่อรอยตัดเนียน มีเสียงห้องรองพื้น เวลาเท่าเดิม ปากยังตรง"""
import sys,os,json,subprocess,wave,re;sys.path[:0]=['/tmp/g3','/tmp/py','/home/claude/sailom-content-hub/studio'];os.chdir('/tmp/py')
import numpy as np,warp as w,render,sfx,au2
SR=48000;F=24;D=json.load(open('/tmp/g3/dur.json'));best=json.load(open(au2.S+'best.json'))
O=['a1','c1','q1','q2','c2','c3','n2','r1','r2','r3','n3','a2','c5','a3','n4','z1'];PT=dict(a1=-2,a2=-2,a3=-2,n2=-2,r1=-1.1,n3=2.6)
def ff(x,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',af,'-f','f32le','-ac','1','-ar',str(SR),'-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,np.float32).astype(float)
def keep(x,mx):
    e=w.env(x);k=np.where(e>e.max()*.03)[0];a=max(0,int(k[0]*480-.02*SR));b=int((k[-1]+1)*480+.02*SR);y=x[a:b];e=w.env(y);q=e<e.max()*.07;R=[];c=0
    for i,z in enumerate(q):
        c=c+1 if z else 0
        if c<=mx*100:
            if R and R[-1][1]==a+i*480: R[-1][1]+=480
            else: R.append([a+i*480,a+(i+1)*480])
    return R
def join(x,R,f=384):
    o=np.zeros(sum(b-a for a,b in R)+f);p=0
    for i,(a,b) in enumerate(R):
        s=x[a:min(len(x),b+f)].copy();s=np.pad(s,(0,b+f-a-len(s)));u=np.sin(np.linspace(0,np.pi/2,f));s[-f:]*=u[::-1]
        if i: s[:f]*=u
        o[p:p+len(s)]+=s;p+=b-a
    return o[:p]
au=[]
for k in O:
    n=D[k][0]*2000
    if k=='r3': au.append(np.zeros(n));continue
    sp,_,p0,p1,mega=au2.P[k];h,r=au2.O[k].split(':') if k in au2.O else (au2.N[k],best[au2.N[k]][2]);f=au2.S+f'{h}.r{r}.wav'
    raw=w.rd(f);pol=render.polish(f,1.0).astype(float);m=min(len(raw),len(pol));x=join(raw[:m],keep(pol[:m],.35 if k in('a1','a2') else .14));pt=PT.get(k,0)
    af='highpass=f=75'
    if abs(sp-1)>.001 or pt: af+=f',rubberband=tempo={sp}:pitch={2**(pt/12):.4f}:pitchq=quality:transients=smooth:formant={"shifted" if pt else "preserved"}'
    af+=',equalizer=f=280:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1:g=1.5,acompressor=threshold=.12:ratio=2.2:attack=12:release=160'
    if mega: af+=',highpass=f=240,lowpass=f=5200,equalizer=f=1700:t=q:w=1:g=3,aecho=.9:.5:95:.12'
    else: af+=',aecho=.95:.4:23|41:.06|.04'
    x=ff(x,af);a=np.sqrt((x[np.abs(x)>.02]**2).mean());x*=(.075 if k=='z1' else .12)/a;y=np.zeros(n);i=int(p0*SR);x=x[:n-i];y[i:i+len(x)]=x;au.append(y)
vo=np.concatenate(au);r=np.random.default_rng(1).normal(0,1,len(vo));vo=vo+ff(r,'highpass=f=120,lowpass=f=1800')*.0011;vo=vo/max(1,np.abs(vo).max()/.95)
s=open('/tmp/g3/edit3.py').read();FX=eval(re.search(r'^FX=(.*)$',s,re.M).group(1));t=0;fx=[]
for k in O: fx+=[{'name':a,'at':t+b} for a,b in FX.get(k,[])];t+=D[k][0]/F
mx=render.loud(sfx.mix(vo.astype(np.float32),[(0,len(vo)/SR,{'shot':'r_ad','amb':'beat','sfx':fx})]).astype(np.float32))
with wave.open('/tmp/g3/g2.wav','wb') as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(mx,-1,1)*32000).astype('<i2').tobytes())
np.save('/tmp/g3/vo2.npy',vo);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/g3/g.mp4','-i','/tmp/g3/g2.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],check=True)
old=np.concatenate([np.load(f'/tmp/g3/v_{k}.npy')[:D[k][0]*2000] for k in O]);p=0
for k in O:
    n=D[k][0]*2000
    if k!='r3': a,b=w.env(old[p:p+n],2000),w.env(vo[p:p+n],2000);print(k,'ตรงปาก %.2f'%np.corrcoef(a,b)[0,1],end=' | ')
    p+=n
