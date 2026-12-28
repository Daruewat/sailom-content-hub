import sys;ARGS=sys.argv[1:];sys.argv=['x','c']
src_=open('m.py').read().split('def src(t)')[0].replace("['build'],'t':[.15,2.6]","['build'],'t':[.15,2.6]")
exec(src_)
import warp as w,render,subprocess
SR=w.SR
def line(i,mx,sp=1.): 
    x=w.pol(i)
    if i==3: x=np.concatenate([x[:int(2.47*SR)],x[int(3.90*SR):]])
    x=w.squeeze(w.trim(x),mx)
    if sp!=1:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'rubberband=tempo={sp}:formant=preserved','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,np.float32).astype(float)
    return x
l3,l5,l6,l7=line(3,.12,1.12),line(5,.1,1.05),line(6,.2,1.1),line(7,.2,1.06);D=lambda x:len(x)/SR
S=[('face',.35,9.05),('face',10.9,12.70),('build',0,D(l3)+.22),('face',16.0,17.95),('bars',0,D(l5)+.15),('joint',0,D(l6)+.22),('end',0,D(l7)+.6)]
S=[(k,a,a+round((b-a)*F)/F) for k,a,b in S];T0=[];t=0
for k,a,b in S: T0.append(t);t+=b-a
TT=t;N=round(TT*F);print([(k,round(q,2)) for (k,_,_),q in zip(S,T0)],round(TT,2))
sc={}
for j,(k,a,b) in enumerate(S):
    d=b-a
    if k=='build': q=dict(P[2]);q['build']={**q['build'],'t':[.12,d-.75]};sc[j]=M.Scene(q,False,d,2)
    if k=='bars': sc[j]=M.Scene({**P[3],'n':3},False,d,3)
    if k=='joint': sc[j]=M.Scene({**P[4],'n':4},False,d,4)
    if k=='end': sc[j]=M.Scene(P[6],False,d,6)
FC=[(2.05,3.55,'เดินเข้าห้องทีไร',''),(3.55,5.05,'สะดุดรองเท้าตัวเองทุกที!','สะดุด'),(5.15,7.2,'จะซื้อตู้ก็ไม่มีที่วางอีก','ไม่มีที่วาง'),(7.2,9.05,'เฮ้อ...',''),(10.9,12.72,'งั้นวางขึ้นข้างบนสิคะ','ขึ้นข้างบน'),(16.0,17.96,'แล้วลึกแค่ 28 เซนเองนะ','28 เซน')]
FC=[(a,b,cap(l,k)) for a,b,l,k in FC]
BC={'build':[(0,.42,'ชั้นละสามคู่','สามคู่'),(.42,1,'ซ้อนไปเลยหกชั้น!','หกชั้น')],'bars':[(0,1,'สั้นกว่ากระดาษ A4 อีก','A4')],'joint':[(0,.60,'แต่บอกก่อนนะ ข้อต่อเป็นพลาสติก','พลาสติก'),(.60,1,'ของหนักๆ อย่าเพิ่งวาง','ของหนักๆ')],'end':[(0,.42,'วัดที่ก่อนนะคะ','วัดที่ก่อน'),(.42,1,'ถ้าพอดี ค่อยกดดูในลิงก์ค่ะ','กดดู')]}
BC={k:[(a,b,cap(l,q)) for a,b,l,q in v] for k,v in BC.items()}
v=cv2.VideoCapture('t.mp4');fr=[]
while 1:
    r,f=v.read()
    if not r:break
    fr.append(f)
def make(n):
    t=n/F;j=max(i for i in range(len(S)) if T0[i]<=t+1e-6);k,a,b=S[j];u=t-T0[j]
    if k=='face':
        s=a+u;q=fr[min(len(fr)-1,round(s*F))];z=1.5*(1+.012*max(0,s-10.9) if s>10 else 1);z*=1+.05*max(0,1-abs(s-11.4)/.25)
        f=cv2.warpAffine(q,np.array([[z,0,W/2-360*z],[0,z,1540-1026.7*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if s<2.05: M.put(f,stk,M.T(900,1790,0,0,3*np.sin(s*20)*np.exp(-s*2),1.15-.15*min(1,max(0,(s-.35)/.15))))
        for x,y,p in FC:
            if x<=s<y: M.put(f,p,M.T(540,1540,0,0,0,.93+.07*M.ease((s-x)/.1)))
    else:
        f=sc[j].frame(u).copy();h=u/(b-a)
        for x,y,p in BC[k]:
            if x<=h<y or y==1 and h>=1: M.put(f,p,M.T(540,1540,0,0,0,.93+.07*M.ease((h-x)*(b-a)/.1)))
    M.put(f,ai);return f
o=np.zeros(N*SR//F+SR);
def add(x,at,g=1.): i=int(at*SR);o[i:i+len(x)]+=x*g
G=w.G;f0=lambda s:s-.35
amb=G[int(.35*SR):int(2.12*SR)].copy();amb[-1500:]*=np.linspace(1,0,1500);add(amb,0,.9)
for i in(0,1,2,4):
    a,b=w.seg[i];y,m_,r,c=w.fit(w.squeeze(w.trim(w.pol(i)),.05),G[int(a*SR):int(b*SR)],.45,2.2);j=0 if i<2 else 1 if i==2 else 3;add(y,T0[j]+a-S[j][1])
s_=w.pol('sigh');s_=s_[int(2.07*SR):int(2.33*SR)];s_[:400]*=np.linspace(0,1,400);s_[-2500:]*=np.linspace(1,0,2500);add(s_,7.83-.35,1.0)
for j,x in((2,l3),(4,l5),(5,l6),(6,l7)): add(x,T0[j]+.06)
o=o[:N*SR//F].astype(np.float32)
fx=[{'name':'bonk','at':.45}]+[{'name':'pop','at':T0[2]+.12+(S[2][2]-.87)*i/5} for i in range(6)]+[{'name':'pop','at':T0[4]+.15},{'name':'ding','at':T0[4]+.95},{'name':'swish','at':T0[5]},{'name':'ding','at':T0[6]+.1}]
mx=render.loud(sfx.mix(o,[(0,N/F,{'shot':'r_ad','amb':'beat','sfx':fx})]))
with wave.open('m2.wav','wb') as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(mx,-1,1)*32000).astype('<i2').tobytes())
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i','m2.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest','o2.mp4'],stdin=subprocess.PIPE)
for n in range(N): p.stdin.write(cv2.cvtColor(make(n),cv2.COLOR_BGR2RGB).tobytes())
p.stdin.close();p.wait()
v=cv2.VideoCapture('o2.mp4');I=[]
for x in np.linspace(.3,N/F-.3,16): v.set(0,x*1000);I.append(cv2.resize(v.read()[1],(225,400)))
cv2.imwrite('c2.jpg',np.vstack([np.hstack(I[:8]),np.hstack(I[8:])]))
