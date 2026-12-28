import sys;sys.argv=['x','c'];exec(open('/tmp/py/m.py').read().replace('+80,900)','+80,990)').split('def src(t)')[0])
import render,warp as w,glob
SR=48000;z1=np.load('/tmp/fm/aud.npz');z2=np.load('/tmp/fm/aud2.npz')
def ln(i,mx,sp,cut=False):
    x=w.pol(i)
    if cut: x=np.concatenate([x[:int(2.47*SR)],x[int(3.90*SR):]])
    x=w.squeeze(w.trim(x),mx);return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'rubberband=tempo={sp}:formant=preserved','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,np.float32).astype(float)
l3,l5=ln(3,.12,1.12,True),ln(5,.1,1.05);nf=lambda k:len(glob.glob(f'/tmp/fm/{k}_*.png'));P6=lambda k,i:f'/tmp/fm/{k}_{i:04d}.png';take=lambda i:f'/tmp/fm/package/f/{i+1:04d}.jpg'
sig=w.pol('sigh')[int(2.07*SR):int(2.33*SR)].copy();sig[:400]*=np.linspace(0,1,400);sig[-2500:]*=np.linspace(1,0,2500);lau=w.G[int(.35*SR):int(2.12*SR)].copy();lau[-1500:]*=np.linspace(1,0,1500)
pad=lambda x,a,b:np.concatenate([np.zeros(int(a*SR)),x,np.zeros(int(b*SR))]);n3,n5=round((len(l3)/SR+.22)*F),round((len(l5)/SR+.15)*F);J0=52                     # เฟรมที่ปาก "พลาสติก" เริ่ม
no0,no1=nf('o0'),nf('o1')
S=[('take',[take(i) for i in range(8,52)],lau*.9,1),('face',[P6('p',i) for i in range(nf('p'))],z2['p'],1),('sigh',[take(i) for i in range(171,208)],pad(sig,.35,.5),1),('face2',[P6('q',i) for i in range(nf('q'))],z2['q'],1.07),('build',n3,pad(l3,.06,.2),0),('face3',[P6('r',i) for i in range(nf('r'))],z2['r'],1),('bars',n5,pad(l5,.06,.1),0),('warn',[P6('o0',i) for i in range(no0)],z1['a'],1.06),('end',[P6('o1',i) for i in range(no1)],z1['b'],1)]
C_={'face':[(0,.27,'เดินเข้าห้องทีไร',''),(.27,.60,'สะดุดรองเท้าตัวเองทุกที!','สะดุด'),(.60,1,'จะซื้อตู้ก็ไม่มีที่วางอีก','ไม่มีที่วาง')],'sigh':[(0,1,'เฮ้อ...','')],'face2':[(0,1,'งั้นวางขึ้นข้างบนสิคะ','ขึ้นข้างบน')],'build':[(0,.42,'ชั้นละสามคู่','สามคู่'),(.42,1,'ซ้อนไปเลยหกชั้น!','หกชั้น')],'face3':[(0,1,'แล้วลึกแค่ 28 เซนเองนะ','28 เซน')],'bars':[(0,1,'สั้นกว่ากระดาษ A4 อีก','A4')],'warn':[(0,.60,'แต่บอกก่อนนะ ข้อต่อเป็นพลาสติก','พลาสติก'),(.60,1,'ของหนักๆ อย่าเพิ่งวาง','ของหนักๆ')],'end':[(0,.42,'วัดที่ก่อนนะคะ','วัดที่ก่อน'),(.42,1,'ถ้าพอดี ค่อยกดดูในลิงก์ค่ะ','กดดู')]}
srt=[];CC={k:[(a,b,cap(l,q),l) for a,b,l,q in v] for k,v in C_.items()}
import real;cta=real.pill('กดดูราคาล่าสุด',W,H,W/2,1360,80,'#ee4d2d','#ffffff')
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','f.mp4'],stdin=subprocess.PIPE)
au=[];fx=[];N0=0;I=[];cov=None
for k,fs,x,zm in S:
    n=fs if isinstance(fs,int) else len(fs);d=n/F;t0=N0/F;y=np.zeros(n*2000);m=min(len(y),len(x));y[:m]=x[:m];au.append(y);X=None;n9=None
    if k=='build': q=dict(P[2]);q['build']={**q['build'],'t':[.12,d-.75]};X=M.Scene(q,False,d,2);fx+=[{'name':'pop','at':t0+.12+(d-.87)*i/5} for i in range(6)]
    if k=='bars': X=M.Scene({**P[3],'n':3},False,d,3);fx+=[{'name':'pop','at':t0+.15},{'name':'ding','at':t0+.95}]
    if k=='warn': jt=M.Scene({**P[4],'n':4,'circle':True},False,(n*.72-n*.27)/F,4);fx.append({'name':'swish','at':t0+n*.27/F})
    if k=='take': fx.append({'name':'bonk','at':.45})
    if k=='end': fx.append({'name':'ding','at':t0+n*.42/F})
    for i in range(n):
        h=i/n
        if X is not None: g=X.frame(i/F).copy()
        elif k=='warn' and .27<=h<.72: g=jt.frame((i-n*.27)/F).copy()
        else:
            q=cv2.imread(fs[i]);s=1.5*zm*(1+.02*h);A_=np.array([[s,0,W/2-360*s],[0,s,1540-1026.7*s]]);g=cv2.warpAffine(q,A_,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if k=='take': M.put(g,stk,M.T(900,1790,0,0,3*np.sin(i/F*20)*np.exp(-i/F*2),1.15-.15*min(1,i/F/.15)))
        if k=='face' and i==20: cov=g.copy()
        for a,b,sp,_ in CC.get(k,[]):
            if a<=h<b: M.put(g,sp,M.T(540,1540,0,0,0,.93+.07*M.ease((h-a)*d/.1)))
        if k=='end' and h>.42: M.put(g,cta,M.T(W/2,1360,0,0,0,.6+.4*M.ease((h-.42)*d/.25)+.03*np.sin(i/F*7)))
        M.put(g,ai);p.stdin.write(cv2.cvtColor(g,cv2.COLOR_BGR2RGB).tobytes())
        if i==int(n*.6): I.append(cv2.resize(g,(225,400)))
    srt+=[(t0+a*d,t0+b*d,l) for a,b,_,l in CC.get(k,[])];N0+=n
# ปก
cv=cov;[M.put(cv,sp) for sp,_ in ad.words(['สะดุดรองเท้า','ทุกวัน!'],W,H,W/2,1150,190,['#ffffff','#ffe11a'])];M.put(cv,cap('ลองวางขึ้นข้างบน','ขึ้นข้างบน'));cv2.imwrite('cov.jpg',cv,[1,92])
for _ in range(15): p.stdin.write(cv2.cvtColor(cv,cv2.COLOR_BGR2RGB).tobytes())
p.stdin.close();p.wait();au=np.concatenate(au);au=au/np.abs(au).max()*.8
mx=render.loud(sfx.mix(au.astype(np.float32),[(0,N0/F,{'shot':'r_ad','amb':'beat','sfx':fx})]));mx=np.pad(mx,(0,15*2000))
with wave.open('f.wav','wb') as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(mx,-1,1)*32000).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','f.mp4','-i','f.wav','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','full.mp4'],check=True)
open('full.srt','w').write(''.join(f'{i}\n{render.srt_t(a)} --> {render.srt_t(b)}\n{l}\n\n' for i,(a,b,l) in enumerate(srt,1)));wd=np.zeros((1080,1920,3),np.uint8);bg=cv2.GaussianBlur(cv2.resize(cv,(1920,3413))[1100:2180],(0,0),30);wd[:]=bg;m_=cv2.resize(cv,(608,1080));wd[:,656:1264]=m_;cv2.imwrite('covw.jpg',wd,[1,90])
cv2.imwrite('ff.jpg',np.hstack(I+[cv2.resize(cv,(225,400))]));print(N0/F,[round(a,2) for a,_,_ in srt])
